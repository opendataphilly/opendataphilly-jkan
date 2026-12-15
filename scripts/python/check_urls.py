#!/usr/bin/env python3
"""Check external URLs return 2xx/3xx — whole-repo or PR-gate mode."""

import argparse
import collections
import concurrent.futures
import json
import logging
import os
import re
import ssl
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

import urllib.robotparser


LOGGER = logging.getLogger("urlcheck")
UA = {"User-Agent": "Mozilla/5.0 (compatible; opendataphilly-link-check/1.0)", "Accept": "*/*"}
URL_RE = re.compile(r"https?://[^\s\"'<>\\\\]+")
ATTR_RE = re.compile(r"(?:href|src)\s*=\s*[\"']([^\"']+)[\"']", re.I)
SKIP_DIRS = {".git", "node_modules", ".bundle", "vendor"}

BOT_NAME = "opendataphilly-link-check"
BOT_PROTECTION_FILE = "scripts/python/bot_protection_domains.txt"
BOT_PROTECTION_CODES = {403, 429, 503}


@dataclass
class CheckResult:
    category: str
    status: int | None
    reason: str
    attempts: int


def strip_url(url: str) -> str:
    """Strip quotes, whitespace, and trailing punctuation from a URL."""
    url = url.strip().strip("\"'")
    while url and url[-1] in "),;:!?:":
        url = url[:-1]
    return url


def extract_urls(text: str) -> list[str]:
    """Extract clean HTTP(S) URLs from HTML text, skipping template placeholders."""
    raw = URL_RE.findall(text)
    return [strip_url(m) for m in raw
            if "{{" not in m and "{%" not in m and "${" not in m]


def validate_url(url: str) -> str | None:
    """Return error message if url is syntactically invalid, else None."""
    if any(c in url for c in " \t\r\n<>\"{}|^`"):
        return "invalid characters in URI"
    p = urllib.parse.urlparse(url)
    if p.scheme not in ("http", "https") or not p.netloc:
        return "not an absolute http(s) URI"
    try:
        _ = p.port
    except ValueError:
        return "invalid port"
    tail = p.path + (("?" + p.query) if p.query else "") + (("#" + p.fragment) if p.fragment else "")
    if "[" in tail or "]" in tail:
        return "unencoded brackets in URI (use %5B/%5D)"
    return None


def find_urls_in_json(value: object) -> list[str]:
    """Collect clean absolute http(s) URLs from a JSON-like structure."""
    urls: list[str] = []
    if isinstance(value, str) and value.startswith(("http://", "https://")):
        urls.append(strip_url(value))
    elif isinstance(value, dict):
        for v in value.values():
            urls.extend(find_urls_in_json(v))
    elif isinstance(value, list):
        for v in value:
            urls.extend(find_urls_in_json(v))
    return urls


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
    """Collect all unique URLs from _site/data.json and HTML files in _site."""
    sources: dict[str, set[str]] = {}
    data_path = root / "_site" / "data.json"
    if data_path.is_file():
        try:
            data = json.loads(data_path.read_text(errors="ignore"))
        except Exception as exc:
            LOGGER.warning("could not parse %s: %s", data_path, exc)
        else:
            urls = find_urls_in_json(data)
            register_source(sources, urls, "_site/data.json")
    for pattern in ("*.html", "*.htm"):
        for path in sorted((root / "_site").rglob(pattern)):
            if SKIP_DIRS & set(path.relative_to(root).parts):
                continue
            try:
                text = path.read_text(errors="ignore")
            except OSError:
                continue
            rel = str(path.relative_to(root))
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


def load_bot_protection_domains(root: Path) -> set[str]:
    """Load previously saved domains to skip entirely."""
    path = root / BOT_PROTECTION_FILE
    if path.is_file():
        return {line.strip() for line in path.read_text(errors="ignore").splitlines() if line.strip()}
    return set()


def save_bot_protection_domains(root: Path, domains: set[str]) -> None:
    """Persist bot-protection domains across runs."""
    path = root / BOT_PROTECTION_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(sorted(domains)) + "\n")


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
    req = urllib.request.Request(url, headers={**UA, "Range": "bytes=0-0"}, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        resp.read(1)
        return resp.status


def check_url(url: str, timeout: float, retries: int) -> CheckResult:
    """Check a single URL and return a structured result."""
    error = validate_url(url)
    if error:
        return CheckResult("fail", None, error, 0)
    reason = ""
    attempts = 0
    for attempt in range(retries + 1):
        attempts = attempt + 1
        try:
            req = urllib.request.Request(url, headers=UA, method="HEAD")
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


def report_results(results: dict[str, CheckResult], sources: dict[str, set[str]]) -> collections.Counter:
    """Print pass/fail/warn summaries from structured results."""
    cats = collections.Counter(r.category for r in results.values())
    codes = collections.Counter(str(r.status) for r in results.values() if r.status is not None)
    for label in ("fail", "warn"):
        items = [(u, r) for u, r in results.items() if r.category == label]
        if items:
            LOGGER.info("\n== %s (%s) ==", label.upper(), len(items))
            for u, r in sorted(items):
                src = ", ".join(sorted(sources[u])[:3])
                LOGGER.info("[%s] %s  (%s)  attempts=%s  source: %s", r.category or "-", u, r.reason or "see status", r.attempts, src)
    LOGGER.info("\nSummary: pass=%s fail=%s warn=%s total=%s", cats.get("pass", 0), cats.get("fail", 0), cats.get("warn", 0), len(results))
    if codes:
        LOGGER.info("Status codes: %s", ", ".join(f"{k}:{v}" for k, v in sorted(codes.items())))
    return cats


def bot_protection_warnings(results: dict[str, CheckResult]) -> list[tuple[str, CheckResult]]:
    """Return (url, result) for URLs whose status indicates bot protection."""
    return [(u, r) for u, r in results.items() if r.category == "warn" and r.status in BOT_PROTECTION_CODES]


def persist_bot_domains(root: Path, results: dict[str, CheckResult], blocked: set[str]) -> set[str]:
    """Save newly detected bot-protection domains (whole-repo mode only)."""
    existing = load_bot_protection_domains(root)
    new_domains: set[str] = set()
    for u, r in results.items():
        if r.category == "warn" and r.status in BOT_PROTECTION_CODES:
            new_domains.add(urllib.parse.urlparse(u).netloc)
    new_domains |= blocked
    all_domains = existing | new_domains
    save_bot_protection_domains(root, all_domains)
    return all_domains


def main(argv=None) -> int:
    """Entry point: aggregate results and exit with a meaningful code."""
    ap = argparse.ArgumentParser(description="Check external URLs return 2xx/3xx.")
    ap.add_argument("--ci", action="store_true",
                    help="PR gate: only URLs in files changed vs base SHA")
    default_root = Path(__file__).resolve().parent.parent.parent
    ap.add_argument("--root", default=str(default_root),
                    help=f"repo root (default: {default_root})")
    ap.add_argument("--timeout", type=float, default=5.0,
                    help="per-request timeout seconds (default 5)")
    ap.add_argument("--retries", type=int, default=1,
                    help="retries on network errors (default 1)")
    ap.add_argument("--workers", type=int, default=8,
                    help="concurrency (default 8)")
    ap.add_argument("--max-urls", type=int, default=0,
                    help="limit number of URLs to check (0=all)")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    setup_logging()

    if args.ci:
        sources, base, files = collect_ci_sources(root)
        LOGGER.info("CI mode: base=%s, changed files=%s, unique URLs=%s", base, len(files), len(sources))
    else:
        sources = collect_whole_repo_sources(root)
        LOGGER.info("Whole-repo mode: unique URLs=%s (_site/data.json + html files in _site)", len(sources))

    if not sources:
        LOGGER.info("No URLs found to check.")
        return 0

    urls = list(sources.keys())

    # Phase 1: robots.txt filtering (runs in both CI and whole-repo modes).
    kept, skipped, blocked = robots_filtered_urls(urls, args.timeout, args.workers)
    LOGGER.info("Robots.txt policy: %s URLs disallowed across %s fully-blocked domains", len(skipped), len(blocked))
    for n in sorted(blocked):
        LOGGER.info("DO NOT CHECK: https://%s/ — robots.txt disallows crawling this site", n)
    urls = kept

    # Phase 2: skip domains known to block bots (whole-repo mode only).
    if not args.ci:
        bot_domains = load_bot_protection_domains(root)
        if bot_domains:
            filtered: list[str] = []
            skipped_count = 0
            for u in urls:
                netloc = urllib.parse.urlparse(u).netloc
                if netloc in bot_domains:
                    skipped_count += 1
                else:
                    filtered.append(u)
            if skipped_count:
                LOGGER.info("Skipping %s URLs from %s known bot-protection domains", skipped_count, len(bot_domains))
            urls = filtered

    # Phase 3: optional cap on the number of URLs to check.
    if args.max_urls:
        urls = urls[: args.max_urls]
        LOGGER.info("Limiting to first %s URLs (--max-urls=%s)", len(urls), args.max_urls)

    # Phase 4: check every URL.
    results: dict[str, CheckResult] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {executor.submit(check_url, u, args.timeout, args.retries): u for u in urls}
        done = 0
        for future in concurrent.futures.as_completed(futures):
            results[futures[future]] = future.result()
            done += 1
            if done % 100 == 0 or done == len(futures):
                LOGGER.info("checked %s/%s", done, len(futures))

    # Phase 5: report and (whole-repo mode only) persist bot domains.
    cats = report_results(results, sources)
    if not args.ci:
        persist_bot_domains(root, results, blocked)
        bot_items = bot_protection_warnings(results)
        if bot_items:
            LOGGER.info("\nBot-protection warnings (%s URLs):", len(bot_items))
            for u, r in sorted(bot_items):
                LOGGER.info("[%s] %s — likely bot protection; recommend manual verification", r.status, u)
            LOGGER.info("\nRecommendation: manually check the above URLs in a browser — these domains block automated requests.")

    return 1 if cats.get("fail", 0) else 0


if __name__ == "__main__":
    sys.exit(main())
