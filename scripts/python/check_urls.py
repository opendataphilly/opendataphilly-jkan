#!/usr/bin/env python3
"""Check external URLs return 2xx/3xx — whole-repo or PR-gate mode."""

import argparse
import collections
import concurrent.futures
import csv
import logging
import os
import re
import ssl
import subprocess
import sys
import threading
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import urllib.robotparser


LOGGER = logging.getLogger("urlcheck")
UA = {"User-Agent": "Mozilla/5.0 (compatible; opendataphilly-link-check/1.0)", "Accept": "*/*"}
URL_RE = re.compile(r"https?://[^\s\"'<>\\\\]+")
ATTR_RE = re.compile(r"(?:href|src)\s*=\s*[\"']([^\"']+)[\"']", re.I)
SKIP_DIRS = {".git", "node_modules", ".bundle", "vendor"}

BOT_NAME = "opendataphilly-link-check"
SCRIPT_DIR = Path(__file__).resolve().parent
BOT_PROTECTION_CODES = {403, 429, 503}
PER_HOST = 2

@dataclass
class CheckResult:
    category: str
    status: int | None
    reason: str
    attempts: int


def strip_url(url: str) -> str:
    """Strip quotes, whitespace, and trailing markdown/prose contamination."""
    url = url.strip()
    # Markdown artifacts: [text](url) leftovers, backticks, possessives.
    if "](" in url:
        url = url.split("](", 1)[0]
    url = url.strip("`\"'’”‘“ \t\r\n")
    for suffix in ("’s", "'s", "’", "'"):
        if url.endswith(suffix):
            url = url[: -len(suffix)]
            break
    while url and url[-1] in ".,;:!?])`'\"”’":
        url = url[:-1]
    return url


def extract_urls(text: str) -> list[str]:
    """Extract clean HTTP(S) URLs from HTML text, skipping template placeholders."""
    raw = URL_RE.findall(text)
    return [strip_url(m) for m in raw
            if "{{" not in m and "{%" not in m and "${" not in m]


def validate_url(url: str) -> str | None:
    """Return a specific error label if url is syntactically invalid, else None.

    Labels name the offending characters and what to do about them, e.g.
    ``"contains '|' (pipe) — percent-encode as %7C"``. Characters that the
    web tolerates in queries/paths (``|``, ``[``, ``]``, ``{``, ``}``, ``^``)
    are normalized by ``normalize_for_fetch()`` before the request, so they
    do not fail here; they are reported only when they appear in the host or
    when the percent-encoding would break template placeholders (``{{``).
    """
    if "{{" in url or "{%" in url or "${" in url:
        return "contains template placeholder ({{...}}); fill in the real value or remove"
    if any(c in url for c in " \t\r\n<>\"`"):
        return "contains whitespace/markup characters; URL was probably truncated in source text — fix the source"
    if any(ord(c) > 127 for c in url):
        return "contains non-ASCII characters (e.g. smart quotes); use plain ASCII or percent-encode"
    p = urllib.parse.urlparse(url)
    if p.scheme not in ("http", "https"):
        return f"not an http(s) URL (scheme is {p.scheme!r}); add https://"
    if not p.netloc:
        return "missing host; expected https://host[/path]"
    if any(c in p.netloc for c in "|[]{}^<>\"` "):
        return f"invalid characters in host {p.netloc!r}"
    try:
        _ = p.port
    except ValueError:
        return "invalid port (port must be a number)"
    return None


def normalize_for_fetch(url: str) -> str:
    """Percent-encode characters that servers tolerate but strict URLs forbid.

    ``|``, ``[``, ``]``, ``{``, ``}``, ``^`` in the path/query are encoded so
    the request is well-formed; the original URL is what gets reported.
    Template placeholders (``{{...}}``) are left alone — ``validate_url``
    already rejects those.
    """
    p = urllib.parse.urlparse(url)
    encode_path = "|[]{}^"
    path = "".join(
        f"%{ord(ch):02X}" if ch in encode_path + '"' else ch for ch in p.path
    )
    query = "".join(
        f"%{ord(ch):02X}" if ch in encode_path + '"' else ch for ch in p.query
    )
    fragment = "".join(
        f"%{ord(ch):02X}" if ch in encode_path + '"' else ch for ch in p.fragment
    )
    return urllib.parse.urlunparse(
        (p.scheme, p.netloc, path, p.params, query, fragment)
    )


def register_source(sources: dict[str, set[str]], urls: list[str], source: str) -> None:
    """Add each url to sources, associating it with the given source label."""
    for u in urls:
        if u:
            sources.setdefault(u, set()).add(source)


def extract_urls_from_text(text: str) -> list[str]:
    """Extract unique HTTP(S) URLs from attribute values and free text."""
    attribute_urls = [strip_url(v) for v in ATTR_RE.findall(text)]
    attribute_urls = ["https:" + u if u.startswith("//") else u for u in attribute_urls]
    free_text_urls = extract_urls(text)
    return [u for u in attribute_urls + free_text_urls if u.startswith("http")]


def collect_whole_repo_sources(root: Path) -> dict[str, set[str]]:
    """Collect all unique URLs from source files (.md, .html, .yml, .yaml, .json).

    Reads source files directly rather than the generated ``_site/`` output,
    which truncates URLs in meta tags (e.g. og:description).
    """
    sources: dict[str, set[str]] = {}
    source_exts = {".md", ".html", ".htm", ".yml", ".yaml", ".json"}
    excluded_dirs = SKIP_DIRS | {"_site"}
    # Root-level files first
    try:
        root_files = sorted(p for p in root.iterdir() if p.is_file())
    except OSError:
        root_files = []
    candidates: list[Path] = [
        p for p in root_files if p.suffix.lower() in source_exts
    ]
    # Directories to walk recursively
    walk_dirs = [
        "_datasets",
        "_organizations",
        "_categories",
        "_dataset_categories",
        "_licenses",
        "docs",
        "_data",
        "_includes",
        "_layouts",
    ]
    for walk_dir in walk_dirs:
        base = root / walk_dir
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in source_exts:
                continue
            candidates.append(path)
    for path in candidates:
        rel_path = path.relative_to(root)
        if excluded_dirs & set(rel_path.parts):
            continue
        try:
            text = path.read_text(errors="ignore")
        except OSError:
            continue
        rel = str(rel_path)
        for u in extract_urls_from_text(text):
            sources.setdefault(u, set()).add(rel)
    return sources


def changed_files(root: Path, base: str) -> list[str]:
    """Return list of changed file names between base and HEAD."""
    for spec in (f"{base}...HEAD", f"{base}..HEAD"):
        proc = subprocess.run(
            ["git", "diff", "--name-only", spec],
            cwd=root, capture_output=True, text=True,
        )
        if proc.returncode == 0:
            return [line for line in proc.stdout.splitlines() if line.strip()]
    return []


def resolve_base() -> str:
    """Determine the base SHA to compare changed files against."""
    return (os.environ.get("CHECK_BASE_SHA")
            or (f"origin/{os.environ['GITHUB_BASE_REF']}" if os.environ.get("GITHUB_BASE_REF") else None)
            or "HEAD~1")


def collect_ci_sources(root: Path) -> tuple[dict[str, set[str]], str, list[str]]:
    """Collect URLs from files changed vs base SHA."""
    base = resolve_base()
    files = changed_files(root, base)
    sources: dict[str, set[str]] = {}
    exts = {".md", ".html", ".htm", ".yml", ".yaml", ".json"}
    for rel in files:
        if rel.startswith("_site/") or Path(rel).suffix.lower() not in exts:
            continue
        path = root / rel
        if not path.is_file():
            continue
        try:
            text = path.read_text(errors="ignore")
        except OSError:
            continue
        for u in extract_urls_from_text(text):
            sources.setdefault(u, set()).add(rel)
    return sources, base, files


def classify_status(status: int | None) -> str:
    """Map HTTP status to pass/fail/warn category."""
    if status is None:
        return "warn"
    if 200 <= status < 400:
        return "pass"
    if status in (404, 410):
        return "fail"
    return "warn"


IGNORELIST_FILE = SCRIPT_DIR / "check_urls_ignorelist.csv"


def load_ignorelist() -> list[dict]:
    """Load skip rules from check_urls_ignorelist.csv, sorted by date_added (most recent first).

    Each rule dict has: pattern, skip_type, reason, needs_playwright, bypass_skip, date_added.
    ``bypass_skip`` defaults to False (i.e., the rule skips matching URLs
    unless explicitly set to True).
    ``needs_playwright`` defaults to False; when True and --skip-playwright is passed,
    this rule is kept as an active skip rule so its URL is excluded from checking.
    """
    rules: list[dict] = []
    if not IGNORELIST_FILE.is_file():
        return rules
    with IGNORELIST_FILE.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row or not (row.get("pattern") or "").strip():
                continue
            bypass_raw = (row.get("bypass_skip") or "false").strip().lower()
            bypass = bypass_raw in ("true", "1", "yes")
            np_raw = (row.get("needs_playwright") or "false").strip().lower()
            needs_playwright = np_raw in ("true", "1", "yes")
            rules.append({
                "pattern": row["pattern"].strip(),
                "skip_type": row["skip_type"].strip(),
                "reason": row["reason"].strip(),
                "needs_playwright": needs_playwright,
                "bypass_skip": bypass,
                "date_added": row["date_added"].strip(),
            })
    # Sort by date_added descending (most recent first)
    rules.sort(key=lambda r: r["date_added"], reverse=True)
    return rules


def match_ignorelist(url: str, rules: list[dict]) -> str | None:
    """Return the rule's reason if url matches a rule with bypass_skip=False, else None."""
    netloc = urllib.parse.urlparse(url).netloc
    for rule in rules:
        if rule["bypass_skip"]:
            continue
        pat = rule["pattern"]
        st = rule["skip_type"]
        matched = False
        if st == "domain":
            matched = (netloc == pat)
        elif st == "regex":
            matched = re.match(pat, url) is not None
        elif st == "exact":
            matched = (url == pat)
        if matched:
            return rule["reason"]
    return None


def fetch_robots_parser(netloc: str, timeout: float):
    """Fetch robots.txt once for a domain.
    Returns RobotFileParser, or None if no robots.txt (means allowed).
    """
    for scheme in ("https", "http"):
        robots_url = f"{scheme}://{netloc}/robots.txt"
        rp = urllib.robotparser.RobotFileParser(robots_url)
        try:
            req = urllib.request.Request(robots_url, headers=UA, method="GET")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                rp.parse(resp.read(50000).decode("utf-8", errors="ignore").splitlines())
            return rp
        except urllib.error.HTTPError as exc:
            if exc.code in (401, 403):
                # RFC 9309: assume complete disallow, be conservative
                setattr(rp, "disallow_all", True)
                return rp
            if exc.code == 404:
                return None
            continue
        except Exception:
            continue
    return None


def robots_filtered_urls(urls: list[str], timeout: float, workers: int) -> tuple[list[str], list[str], set[str]]:
    """Check each domain's robots.txt once; return kept, skipped, fully-blocked domains.
    Runs in both CI and whole-repo modes.
    """
    netlocs = sorted({urllib.parse.urlparse(u).netloc for u in urls})
    parsers: dict[str, urllib.robotparser.RobotFileParser | None] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(fetch_robots_parser, n, timeout): n for n in netlocs}
        for future in concurrent.futures.as_completed(futures):
            parsers[futures[future]] = future.result()
    kept: list[str] = []
    skipped: list[str] = []
    blocked: set[str] = set()
    for u in urls:
        n = urllib.parse.urlparse(u).netloc
        rp = parsers.get(n)
        if rp is not None and not rp.can_fetch(BOT_NAME, u):
            skipped.append(u)
            if not rp.can_fetch(BOT_NAME, f"https://{n}/"):
                blocked.add(n)
        else:
            kept.append(u)
    return kept, skipped, blocked


def probe_status(url: str, timeout: float) -> int:
    """Fetch the final status via a GET range request. Ignores content."""
    req = urllib.request.Request(normalize_for_fetch(url), headers={**UA, "Range": "bytes=0-0"}, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        resp.read(1)
        return resp.status


def check_url(url: str, timeout: float, retries: int) -> CheckResult:
    """Check a single URL and return a structured result."""
    error = validate_url(url)
    if error:
        return CheckResult("fail", None, error, 0)
    fetch_url = normalize_for_fetch(url)
    reason = ""
    attempts = 0
    for attempt in range(retries + 1):
        attempts = attempt + 1
        try:
            req = urllib.request.Request(fetch_url, headers=UA, method="HEAD")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                status = resp.status
                return CheckResult(classify_status(status), status, "", attempts)
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 405) and attempt == 0:
                try:
                    status = probe_status(url, timeout)
                    return CheckResult(classify_status(status), status, "HEAD rejected, verified via GET", attempts)
                except urllib.error.HTTPError as exc2:
                    return CheckResult(classify_status(exc2.code), exc2.code, "HEAD+GET", attempts)
                except Exception as exc2:
                    return CheckResult("warn", exc.code, f"HEAD {exc.code}; GET failed: {exc2}", attempts)
            return CheckResult(classify_status(exc.code), exc.code, "", attempts)
        except UnicodeError:
            # Host could not be IDNA-encoded (e.g. malformed hostname);
            # label it plainly instead of surfacing urllib's codec error text.
            return CheckResult(
                "warn", None,
                "host name is not a valid domain; fix the hostname",
                attempts)
        except (urllib.error.URLError, TimeoutError, ssl.SSLError, OSError) as exc:
            reason = str(getattr(exc, "reason", exc))
    return CheckResult("warn", None, reason or "request failed", attempts)


def setup_logging() -> None:
    """Configure logging once; output goes to stderr (GitHub Actions captures it)."""
    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        stream=sys.stderr,
    )


def report_results(results: dict[str, CheckResult]) -> collections.Counter:
    """Log a succinct pass/fail/warn summary from structured results."""
    cats = collections.Counter(r.category for r in results.values())
    return cats


def bot_protection_warnings(results: dict[str, CheckResult]) -> list[tuple[str, CheckResult]]:
    """Return (url, result) for URLs whose status indicates bot protection."""
    return [(u, r) for u, r in results.items() if r.category == "warn" and r.status in BOT_PROTECTION_CODES]




def format_source_files(sources: dict[str, set[str]] | None, url: str) -> str:
    """Return sorted source filenames containing url, or 'unknown source'."""
    files = sorted((sources or {}).get(url, ()))
    return ", ".join(files) if files else "unknown source"


def build_summary(results: dict[str, CheckResult], excluded: dict[str, str],
                  sources: dict[str, set[str]] | None = None) -> str:
    """
    Build a copy-pasteable summary grouped by category.

    Categories:
    - 'pass'  : 2xx/3xx
    - 'fail'  : 404/410 or invalid URL
    - 'warn'  : other statuses or network errors
    - 'skipped': URLs excluded before checking
    """
    cat_items: dict[str, list[str]] = collections.defaultdict(list)
    for u in sorted(results.keys()):
        r = results[u]
        status_part = f"status={r.status}" if r.status is not None else "status=None"
        reason_part = r.reason if r.reason else ""
        line = f"- {u} ({status_part}"
        if reason_part:
            line += f", reason='{reason_part}'"
        line += f", attempts={r.attempts}, files={format_source_files(sources, u)})"
        cat_items[r.category].append(line)
    for u in sorted(excluded.keys()):
        reason = excluded[u]
        line = f"- {u} (status=None, reason='{reason}', attempts=0, files={format_source_files(sources, u)})"
        cat_items["skipped"].append(line)

    total = sum(len(v) for v in cat_items.values())
    counts = {cat: len(cat_items.get(cat, [])) for cat in ("pass", "fail", "warn", "skipped")}
    # Summary header
    header_parts = [f"{cat}={counts[cat]}" for cat in ("pass", "fail", "warn", "skipped") if counts[cat] or cat in ("pass", "fail", "warn")]
    # Always show pass/fail/warn totals even if zero, for clarity
    header = "Summary: " + " ".join(header_parts) + f" total={total}"
    lines = [header]
    for cat in ("fail", "warn", "pass", "skipped"):
        if cat not in cat_items:
            continue
        lines.append(f"\n## {cat} ({len(cat_items[cat])})")
        lines.extend(cat_items[cat])
    return "\n".join(lines)


def main(argv=None) -> int:
    """Entry point: aggregate results and exit with a meaningful code."""
    ap = argparse.ArgumentParser(description="Check external URLs return 2xx/3xx.")
    ap.add_argument("--ci", action="store_true",
                    help="PR gate: only URLs in files changed vs base SHA")
    ap.add_argument("--skip-playwright", action="store_true",
                    help="Skip URLs that need a headless browser (e.g. metadata.phila.gov)")
    default_root = Path(__file__).resolve().parent.parent.parent
    ap.add_argument("--root", default=str(default_root),
                    help=f"repo root (default: {default_root})")
    ap.add_argument("--timeout", type=float, default=5.0,
                    help="per-request timeout seconds (default 5)")
    ap.add_argument("--retries", type=int, default=0,
                    help="retries on network errors (default 0)")
    ap.add_argument("--workers", type=int, default=8,
                    help="concurrency (default 8)")
    ap.add_argument("--max-urls", type=int, default=0,
                    help="limit number of URLs to check (0=all, default 0)")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    setup_logging()

    LOGGER.info("Step 1/5: Collecting URLs from sources")
    if args.ci:
        sources, base, files = collect_ci_sources(root)
        LOGGER.info("CI mode: base=%s, changed files=%s, unique URLs=%s", base, len(files), len(sources))
    else:
        sources = collect_whole_repo_sources(root)
        LOGGER.info("Whole-repo mode: unique URLs=%s (source .md, .html, .yml, .json files)", len(sources))

    if not sources:
        LOGGER.info("No URLs found to check.")
        return 0

    urls = list(sources.keys())

    # Step 2: apply unified ignore rules first (no network I/O).
    LOGGER.info("Step 2/5: Apply unified ignore rules (check_urls_ignorelist.csv)")
    ignored: dict[str, str] = {}
    ignorelist_rules = load_ignorelist()
    # When --skip-playwright is set, skip URLs that need a headless browser
    if args.skip_playwright:
        pw_rules = [r for r in ignorelist_rules if r.get("needs_playwright", False)]
        if pw_rules:
            pw_urls = {u for u in urls if match_ignorelist(u, pw_rules) is not None}
            for u in pw_urls:
                ignored[u] = "needs headless browser (skipped via --skip-playwright)"
            urls = [u for u in urls if u not in pw_urls]
            LOGGER.info("Skipping %d URLs that need a headless browser (--skip-playwright)", len(pw_urls))
    filtered: list[str] = []
    skipped_count = 0
    for u in urls:
        match_reason = match_ignorelist(u, ignorelist_rules)
        if match_reason is not None:
            ignored[u] = f"ignorelist: {match_reason}"
            skipped_count += 1
        else:
            filtered.append(u)
    if skipped_count:
        LOGGER.info("Skipping %s URLs via check_urls_ignorelist.csv", skipped_count)
    urls = filtered

    # Step 3: robots.txt filtering (network I/O only for remaining URLs).
    LOGGER.info("Step 3/5: Checking robots.txt policies")
    # Phase 1: robots.txt filtering (runs in both CI and whole-repo modes).
    kept, skipped, blocked = robots_filtered_urls(urls, args.timeout, args.workers)
    excluded: dict[str, str] = {}
    for u in skipped:
        excluded[u] = "robots.txt disallows"
    LOGGER.info("Robots.txt policy: %s URLs disallowed across %s fully-blocked domains", len(skipped), len(blocked))
    urls = kept
    # Merge ignorelist-skipped into excluded
    excluded.update(ignored)

    # Phase 3: optional cap on the number of URLs to check.
    if args.max_urls:
        urls = urls[: args.max_urls]
        LOGGER.info("Limiting to first %s URLs (--max-urls=%s)", len(urls), args.max_urls)

    LOGGER.info("Step 4/5: Checking %s URLs (workers=%s, timeout=%ss, retries=%s)", len(urls), args.workers, args.timeout, args.retries)
    # Phase 4: check every URL with per-host rate limiting (PER_HOST concurrent per host).
    results: dict[str, CheckResult] = {}

    # Build a dict of semaphores per netloc.
    host_sems: dict[str, threading.Semaphore] = {}
    def rate_limited_check(url: str) -> CheckResult:
        netloc = urllib.parse.urlparse(url).netloc
        if netloc not in host_sems:
            host_sems[netloc] = threading.Semaphore(PER_HOST)
        sem = host_sems[netloc]
        sem.acquire()
        try:
            return check_url(url, args.timeout, args.retries)
        finally:
            sem.release()

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {executor.submit(rate_limited_check, u): u for u in urls}
        done = 0
        for future in concurrent.futures.as_completed(futures):
            url = futures[future]
            try:
                res = future.result()
            except Exception as exc:
                res = CheckResult("warn", None, str(exc), 0)
            results[url] = res
            done += 1
            if done % 100 == 0 or done == len(futures):
                LOGGER.info("checked %s/%s", done, len(futures))

    # Phase 5: report and build summary.
    LOGGER.info("Step 5/5: Building summary results")
    cats = report_results(results)

    # Build and emit the final summary (copy-pasteable into a GitHub comment).
    summary = build_summary(results, excluded, sources)
    LOGGER.info("\\n%s", summary)

    report_dir = SCRIPT_DIR
    report_dir.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()

    if args.ci:
        # CI mode: write a minimal report with only failures and warnings
        # for the PR comment. Skip CSV and the full md report entirely.
        ci_path = report_dir / "check-urls-report-ci.md"
        ci_lines = [f"# URL Check Report — {today}", ""]
        fails = [(u, r) for u, r in results.items() if r.category == "fail"]
        warns = [(u, r) for u, r in results.items() if r.category == "warn"]

        if fails:
            ci_lines.append(f"## ❌ Failures ({len(fails)})")
            for u, r in sorted(fails):
                status = f"status={r.status}" if r.status is not None else "status=None"
                reason = f", reason='{r.reason}'" if r.reason else ""
                ci_lines.append(f"- {u} ({status}{reason}, attempts={r.attempts})")
            ci_lines.append("")

        if warns:
            ci_lines.append(f"## ⚠️ Warnings ({len(warns)})")
            for u, r in sorted(warns):
                status = f"status={r.status}" if r.status is not None else "status=None"
                reason = f", reason='{r.reason}'" if r.reason else ""
                ci_lines.append(f"- {u} ({status}{reason}, attempts={r.attempts})")
            ci_lines.append("")

        if not fails and not warns:
            ci_lines.append("✅ No URL check failures or warnings.")

        with open(ci_path, "w", encoding="utf-8") as f:
            f.write("\n".join(ci_lines))

        LOGGER.info("CI report written to %s", ci_path)
    else:
        # Local run: write the full markdown report and CSV.
        md_path = report_dir / "check-urls-report.md"
        csv_path = report_dir / "check-urls-report.csv"

        md_lines = [f"# URL Check Report — {today}", "", summary, "", "## Details"]
        for u in sorted(results.keys()):
            r = results[u]
            md_lines.append(f"- **{u}** — status {r.status} ({r.category})")
        md_lines.append("")
        for u, reason in excluded.items():
            md_lines.append(f"- ~~{u}~~ — skipped: {reason}")
        md_lines.append("")

        with open(md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(md_lines))

        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["url", "category", "status", "reason", "attempts", "files"])
            for u in sorted(results.keys()):
                r = results[u]
                writer.writerow([u, r.category, r.status, r.reason, r.attempts, format_source_files(sources, u)])
            for u, reason in excluded.items():
                writer.writerow([u, "skipped", None, reason, 0, format_source_files(sources, u)])

        LOGGER.info("Reports written to %s and %s", md_path, csv_path)

    return 1 if cats.get("fail", 0) else 0


if __name__ == "__main__":
    sys.exit(main())
