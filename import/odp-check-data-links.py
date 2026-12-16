"""
odp-check-data-links.py

Checks every resource URL and maintainer_link in _datasets/, every website in
_organizations/ and every http(s) link in docs/, faq.md and about.md, then writes import/logs/link-report.md (broken links, server errors,
manual checks and redirects, grouped by organization) and link-report.csv.

    python import/odp-check-data-links.py                   # full run
    python import/odp-check-data-links.py --limit 20        # first 20 datasets only
    python import/odp-check-data-links.py --skip-metadata   # no headless browser

metadata.phila.gov pages need a headless browser (pip install playwright &&
playwright install chromium) because the site always returns a page, even when
the record behind it is gone.
"""

import argparse
import asyncio
import csv
import os
import re
import threading
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from functools import lru_cache
from datetime import date
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import frontmatter
import requests
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
IGNORE_FILE = Path(__file__).resolve().parent / "odp-check-data-links-ignore.yml"
REPO = os.environ.get("GITHUB_REPOSITORY", "opendataphilly/opendataphilly-jkan")
RUN_URL = (
    f"{os.environ['GITHUB_SERVER_URL']}/{REPO}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
    if os.environ.get("GITHUB_RUN_ID") else None
)

TIMEOUT = 15
WORKERS = 8
PER_HOST = 2           # parallel requests allowed per host
METADATA_PAGES = 4     # parallel headless-browser pages
# Some sites (e.g. SEPTA behind Cloudflare) block non-browser user agents
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                         "(KHTML, like Gecko) Chrome/130.0 Safari/537.36 odp-link-checker"}

OK, REDIRECT, BROKEN, SERVER_ERROR, CHECK, SKIPPED = (
    "ok", "redirect", "broken", "server error", "needs check", "skipped")

HUB_ID_RE = re.compile(r"(?:hub|opendata)\.arcgis\.com/(?:.*/)?datasets/([0-9a-f]{32}(?:_\d+)?)")
METADATA_RE = re.compile(r"metadata\.phila\.gov/#")
CARTO_RE = re.compile(r"^https?://[\w.-]+\.carto\.com/api/v2/sql\?")
# Stops at Markdown/HTML delimiters, so "(https://x).__" yields https://x
PAGE_URL_RE = re.compile(r"https?://[^\s<>\"'`()\[\]{}]+")
PAGE_FILES = ["about.md", "faq.md", "docs/*.md"]


# ---------------------------------------------------------------------------
# Collect links
# ---------------------------------------------------------------------------

def collect_links(limit=None):
    """Return a list of dicts: file, title, name, url."""
    links = []
    dataset_files = sorted((REPO_ROOT / "_datasets").glob("*.md"))[:limit]
    for path in dataset_files:
        post = frontmatter.load(path)
        title = post.get("title") or path.stem
        org = post.get("organization") or "No organization"
        for res in post.get("resources") or []:
            if (res.get("url") or "").strip():
                links.append(link(path, org, title, res.get("name") or "unnamed resource", res["url"]))
        if (post.get("maintainer_link") or "").strip():
            links.append(link(path, org, title, "maintainer_link", post["maintainer_link"]))
    if limit is None:
        for path in sorted((REPO_ROOT / "_organizations").glob("*.md")):
            post = frontmatter.load(path)
            if (post.get("website") or "").strip():
                title = post.get("title") or path.stem
                links.append(link(path, title, title, "website", post["website"]))
        for path in sorted(p for pattern in PAGE_FILES for p in REPO_ROOT.glob(pattern)):
            post = frontmatter.load(path)
            title = post.get("title") or path.stem
            for url in page_urls(post.content):
                links.append(link(path, "Site pages", title, "page link", url))
    return links


def page_urls(text):
    """Absolute links in a Markdown page, skipping fenced code blocks; unique, in order."""
    urls, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            urls += [u.rstrip(".,;:!?*_") for u in PAGE_URL_RE.findall(line)]
    return list(dict.fromkeys(urls))


def link(path, org, title, name, url):
    return {"file": path.relative_to(REPO_ROOT).as_posix(), "organization": str(org).strip(),
            "title": str(title), "name": str(name), "url": str(url).strip()}


def load_ignore():
    if not IGNORE_FILE.exists():
        return []
    return [re.compile(p) for p in (yaml.safe_load(IGNORE_FILE.read_text()) or {}).get("ignore") or []]


# ---------------------------------------------------------------------------
# Checks. Each returns (status, detail, final_url)
# ---------------------------------------------------------------------------

def classify(code, redirected, final_url=None):
    """Map an HTTP status code to a report status."""
    if 200 <= code < 300:
        return (REDIRECT, str(code), final_url) if redirected else (OK, str(code), None)
    if code in (404, 410):
        return BROKEN, str(code), final_url
    if code >= 500:
        return SERVER_ERROR, str(code), final_url
    # 401/403/429 are usually auth or bot blocking, not a dead link
    return CHECK, str(code), final_url


_host_locks = defaultdict(lambda: threading.Semaphore(PER_HOST))


def check_http(url):
    if not url.startswith(("http://", "https://")):
        return BROKEN, "not an http(s) URL", None
    with _host_locks[urlparse(url).netloc]:
        for attempt in range(2):
            try:
                resp = requests.head(url, timeout=TIMEOUT, allow_redirects=True, headers=HEADERS)
                if not 200 <= resp.status_code < 300:
                    # Many servers reject HEAD; stream=True fetches headers only
                    resp = requests.get(url, timeout=TIMEOUT, allow_redirects=True,
                                        headers=HEADERS, stream=True)
                    resp.close()
                result = classify(resp.status_code, bool(resp.history), resp.url)
                if result[0] != SERVER_ERROR or attempt:
                    return result
            except requests.exceptions.Timeout:
                if attempt:
                    return CHECK, "timed out", None
            except requests.exceptions.SSLError:
                return CHECK, "SSL certificate error", None
            except requests.exceptions.ConnectionError as exc:
                if "NameResolution" in str(exc) or "Name or service not known" in str(exc):
                    return BROKEN, "domain does not resolve", None
                if attempt:
                    return CHECK, "connection failed", None
            except requests.exceptions.RequestException as exc:
                return CHECK, type(exc).__name__, None
            time.sleep(2)
    return CHECK, "unknown", None  # unreachable


@lru_cache(maxsize=None)  # many resources (CSV, SHP, GeoJSON) share one Hub item
def check_hub(dataset_id):
    """ArcGIS Hub downloads: check the item exists instead of triggering an export."""
    status, detail, _ = check_http(f"https://hub.arcgis.com/api/v3/datasets/{dataset_id}")
    if status == BROKEN:
        return BROKEN, "ArcGIS Hub item not found", None
    return (OK, "Hub item exists", None) if status in (OK, REDIRECT) else (status, detail, None)


def check_carto(url):
    """
    Carto SQL exports can take minutes to generate. Run the same query wrapped in
    LIMIT 0 instead: it still fails if the table is gone, but returns instantly.
    """
    query = parse_qs(urlparse(url).query).get("q", [""])[0].strip().rstrip(";")
    if not query:
        return check_http(url)
    try:
        with _host_locks[urlparse(url).netloc]:
            for attempt in range(2):
                resp = requests.get(url.split("?")[0], params={"q": f"SELECT * FROM ({query}) t LIMIT 0"},
                                    timeout=TIMEOUT, headers=HEADERS)
                if resp.status_code != 429:
                    break
                time.sleep(10)  # Carto rate limit
    except requests.exceptions.RequestException as exc:
        return CHECK, type(exc).__name__, None
    if resp.ok:
        return OK, "query runs", None
    try:
        error = "; ".join(resp.json().get("error", []))[:120]
    except ValueError:
        error = ""
    # A database error (missing table, bad SQL, private table) fails for users too
    if error and resp.status_code != 429:
        return BROKEN, f"Carto: {error}", None
    return classify(resp.status_code, False)[0], f"{resp.status_code} {error}".strip(), None


async def check_metadata_pages(urls):
    """
    Render metadata.phila.gov pages. The site always returns a page; when the
    record is gone the title (#view_589) and details (#view_284) views are empty.
    """
    from playwright.async_api import async_playwright

    results = {}
    sem = asyncio.Semaphore(METADATA_PAGES)
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        async def one(url):
            async with sem:
                page = await browser.new_page()
                try:
                    await page.goto(url, timeout=60000)
                    # The Fields table renders (possibly with "no fields") once the record has loaded
                    await page.wait_for_selector("#view_287 table", timeout=30000)
                    await page.wait_for_timeout(1000)
                    title = (await page.inner_text("#view_589")).strip()
                    details = (await page.inner_text("#view_284")).strip()
                    results[url] = ((OK, title[:80], None) if title or details
                                    else (BROKEN, "metadata record is empty", None))
                except Exception as exc:
                    results[url] = (CHECK, f"page did not render ({type(exc).__name__})", None)
                finally:
                    await page.close()

        await asyncio.gather(*(one(u) for u in urls))
        await browser.close()
    return results


def check_all(urls, skip_metadata=False):
    ignore = load_ignore()
    results, http_urls, meta_urls = {}, [], []
    for url in urls:
        if any(p.search(url) for p in ignore):
            results[url] = (SKIPPED, "in odp-check-data-links-ignore.yml", None)
        elif METADATA_RE.search(url):
            meta_urls.append(url)
        else:
            http_urls.append(url)

    def run(url):
        m = HUB_ID_RE.search(url)
        if m:
            return url, check_hub(m.group(1))
        return url, (check_carto(url) if CARTO_RE.search(url) else check_http(url))

    done = 0
    with ThreadPoolExecutor(WORKERS) as pool:
        for future in as_completed([pool.submit(run, u) for u in http_urls]):
            url, result = future.result()
            results[url] = result
            done += 1
            if done % 100 == 0:
                print(f"  {done}/{len(http_urls)} URLs checked", flush=True)

    if skip_metadata:
        results.update({u: (SKIPPED, "metadata check skipped", None) for u in meta_urls})
    elif meta_urls:
        print(f"Rendering {len(meta_urls)} metadata.phila.gov pages...", flush=True)
        results.update(asyncio.run(check_metadata_pages(meta_urls)))
    return results


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------

SECTIONS = [
    (BROKEN, "❌ Broken", "404/410, item gone from ArcGIS Hub, empty metadata record, or domain gone."),
    (SERVER_ERROR, "🔥 Server errors", "5xx twice in a row. Often temporary; fix if it shows up again next month."),
    (CHECK, "⚠️ Needs a manual check", "403/429, timeouts and certificate errors are often bot blocking or slow "
                                     "servers. Open each in a browser before changing anything."),
    (REDIRECT, "↪️ Redirects", "Link works, but could be updated to the final address."),
]


def render_sections(rows, sections=SECTIONS):
    """Markdown blocks, one per section: H2 status, H3 organization, bold dataset, checkbox per link."""
    blocks = []
    for status, heading, blurb in sections:
        section_rows = [r for r in rows if r["status"] == status]
        if not section_rows:
            continue
        lines = [f"## {heading}: {len(section_rows)}", "", f"_{blurb}_", ""]
        by_org = defaultdict(lambda: defaultdict(list))
        for r in section_rows:
            by_org[r["organization"]][(r["file"], r["title"])].append(r)
        for org in sorted(by_org, key=str.casefold):
            lines += [f"### {org}", ""]
            for (file, title), items in by_org[org].items():
                lines.append(f"**[{title}](https://github.com/{REPO}/blob/main/{file})**")
                for r in items:
                    extra = f" → `{r['final_url']}`" if status == REDIRECT else ""
                    lines.append(f"- [ ] {r['name']}: {r['detail']}: `{r['url']}`{extra}")
                lines.append("")
        blocks.append(lines)
    return blocks


def write_report(links, results, out_prefix):
    rows = [{**l, "status": results[l["url"]][0], "detail": results[l["url"]][1],
             "final_url": results[l["url"]][2] or ""} for l in links]

    with open(f"{out_prefix}.csv", "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    counts = defaultdict(int)
    for r in rows:
        counts[r["status"]] += 1
    n_files = len({r["file"] for r in rows})
    head = [
        f"# Data link report — {date.today():%B %Y}",
        "",
        f"Checked {len(rows):,} links ({len(results):,} unique) across {n_files} dataset, organization "
        f"and site pages on {date.today().isoformat()}.",
        f"❌ {counts[BROKEN]} broken · 🔥 {counts[SERVER_ERROR]} server errors · "
        f"⚠️ {counts[CHECK]} need a manual check · ↪️ {counts[REDIRECT]} redirects · ✅ {counts[OK]} OK",
        "",
        "Copy a section (e.g. one organization's broken links) into a GitHub issue to track fixes.",
    ]
    if RUN_URL:
        head.append(f"Full results (CSV) are attached to the [workflow run]({RUN_URL}).")

    body = [line for lines in render_sections(rows) for line in lines]
    Path(f"{out_prefix}.md").write_text("\n".join(head + [""] + body) + "\n", encoding="utf-8")
    return counts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--limit", type=int, help="only check the first N dataset files (skips organizations)")
    ap.add_argument("--skip-metadata", action="store_true", help="don't render metadata.phila.gov pages")
    ap.add_argument("--output", default=str(REPO_ROOT / "import" / "logs" / "link-report"),
                    help="output path prefix for .md and .csv (default: import/logs/link-report)")
    args = ap.parse_args()

    links = collect_links(args.limit)
    urls = list(dict.fromkeys(l["url"] for l in links))
    print(f"Checking {len(links)} links ({len(urls)} unique)...", flush=True)
    results = check_all(urls, args.skip_metadata)
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    counts = write_report(links, results, args.output)
    print(f"Done: {dict(counts)}. Wrote {args.output}.md and {args.output}.csv")


if __name__ == "__main__":
    main()
