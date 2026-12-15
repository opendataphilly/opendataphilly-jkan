#!/usr/bin/env python3
import argparse, collections, concurrent.futures, json, os, re, ssl, subprocess, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0 (compatible; opendataphilly-link-check/1.0)", "Accept": "*/*"}
URL_RE = re.compile(r"https?://[^\s\"'<>\\]+")
ATTR_RE = re.compile(r"(?:href|src)\s*=\s*[\"']([^\"']+)[\"']", re.I)
SKIP_DIRS = {".git", "node_modules", ".bundle", "vendor"}

BOT_PROTECTION_FILE = "scripts/python/bot_protection_domains.txt"
BOT_PROTECTION_CODES = {403, 429, 503}

def clean(url):
    url = url.strip().strip("\"'")
    while url and url[-1] in "),;:!?":
        url = url[:-1]
    return url

def extract(text):
    return [clean(m) for m in URL_RE.findall(text)
            if "{{" not in m and "{%" not in m and "${" not in m]

def syntax_error(url):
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

def walk_json(obj, out):
    if isinstance(obj, str) and obj.startswith(("http://", "https://")):
        out.append(clean(obj))
    elif isinstance(obj, dict):
        for v in obj.values(): walk_json(v, out)
    elif isinstance(obj, list):
        for v in obj: walk_json(v, out)

def add(sources, urls, source):
    for u in urls:
        if u: sources.setdefault(u, set()).add(source)

def whole_repo_sources(root):
    sources = {}
    for rel in ["_site/data.json"]:
        p = root / rel
        if p.is_file():
            try:
                found = []
                walk_json(json.loads(p.read_text(errors="ignore")), found)
                add(sources, found, rel)
            except Exception as e:
                print(f"warning: could not parse {p}: {e}", file=sys.stderr)
    for pat in ("*.html", "*.htm"):
        for p in sorted((root / "_site").rglob(pat)):
            if SKIP_DIRS & set(p.relative_to(root).parts):
                continue
            text = p.read_text(errors="ignore")
            urls = [clean(v) for v in ATTR_RE.findall(text)]
            urls += extract(text)
            urls = [u if u.startswith("http") else "https:" + u for u in urls if u.startswith("//")]
            urls = [u for u in urls if u.startswith("http")]
            add(sources, urls, str(p.relative_to(root)))
    return sources

def changed_files(root, base):
    for spec in (f"{base}...HEAD", f"{base}..HEAD"):
        r = subprocess.run(["git", "diff", "--name-only", spec], cwd=root, capture_output=True, text=True)
        if r.returncode == 0:
            return [l for l in r.stdout.splitlines() if l.strip()]
    return []

def ci_sources(root):
    base = (os.environ.get("CHECK_BASE_SHA")
            or (f"origin/{os.environ['GITHUB_BASE_REF']}" if os.environ.get("GITHUB_BASE_REF") else None)
            or "HEAD~1")
    files = changed_files(root, base)
    sources = {}
    exts = {".md", ".html", ".htm", ".yml", ".yaml", ".json"}
    for rel in files:
        if rel.startswith("_site/"):
            continue
        p = root / rel
        if not p.is_file() or p.suffix.lower() not in exts:
            continue
        text = p.read_text(errors="ignore")
        urls = [clean(v) for v in ATTR_RE.findall(text)]
        urls += extract(text)
        urls = [u if u.startswith("http") else "https:" + u for u in urls if u.startswith("//")]
        urls = [u for u in urls if u.startswith("http")]
        add(sources, urls, rel)
    return sources, base, files

def classify(status):
    if status is None: return "warn"
    if 200 <= status < 400: return "pass"
    if status in (404, 410): return "fail"
    return "warn"

def load_bot_protection_domains(root):
    p = Path(root) / BOT_PROTECTION_FILE
    if p.is_file():
        return {l.strip() for l in p.read_text(errors="ignore").splitlines() if l.strip()}
    return set()

def save_bot_protection_domains(root, domains):
    p = Path(root) / BOT_PROTECTION_FILE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(sorted(domains)) + "\n")

import urllib.robotparser

BOT_NAME = "opendataphilly-link-check"

def fetch_robotparser(netloc, timeout):
    """Fetch robots.txt once for a domain. Returns RobotFileParser, or None if no robots.txt (allow)."""
    for scheme in ("https", "http"):
        rp = urllib.robotparser.RobotFileParser(f"{scheme}://{netloc}/robots.txt")
        try:
            req = urllib.request.Request(rp.url, headers=UA, method="GET")
            with urllib.request.urlopen(req, timeout=timeout) as r:
                rp.parse(r.read(50000).decode("utf-8", errors="ignore").splitlines())
            return rp
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):  # RFC 9309: assume complete disallow, be conservative
                rp.disallow_all = True
                return rp
            if e.code == 404:
                return None
            continue
        except Exception:
            continue
    return None

def robots_filtered_urls(urls, timeout, workers):
    """Whole-repo mode only: check each domain's robots.txt once.
    Returns (kept_urls, skipped_urls, fully_blocked_domains)."""
    netlocs = sorted({urllib.parse.urlparse(u).netloc for u in urls})
    parsers = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(fetch_robotparser, n, timeout): n for n in netlocs}
        for fut in concurrent.futures.as_completed(futs):
            parsers[futs[fut]] = fut.result()
    kept, skipped, blocked = [], [], set()
    for u in urls:
        n = urllib.parse.urlparse(u).netloc
        rp = parsers.get(n)
        if rp is not None and not rp.can_fetch(BOT_NAME, u):
            skipped.append(u)
            if not rp.can_fetch(BOT_NAME, f"https://{n}/robots.txt".replace("/robots.txt", "/")):
                blocked.add(n)
        else:
            kept.append(u)
    return kept, skipped, blocked

def get_status(url, timeout):
    req = urllib.request.Request(url, headers={**UA, "Range": "bytes=0-0"}, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        r.read(1)
        return r.status

def check_one(url, timeout, retries):
    err = syntax_error(url)
    if err: return ("fail", None, err, 0)
    reason, attempts = "", 0
    for attempt in range(retries + 1):
        attempts = attempt + 1
        try:
            req = urllib.request.Request(url, headers=UA, method="HEAD")
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return (classify(r.status), r.status, "", attempts)
        except urllib.error.HTTPError as e:
            if e.code in (403, 405) and attempt == 0:
                try:
                    st = get_status(url, timeout)
                    return (classify(st), st, "HEAD rejected, verified via GET", attempts)
                except urllib.error.HTTPError as e2:
                    return (classify(e2.code), e2.code, "HEAD+GET", attempts)
                except Exception as e2:
                    return ("warn", e.code, f"HEAD {e.code}; GET failed: {e2}", attempts)
            return (classify(e.code), e.code, "", attempts)
        except (urllib.error.URLError, TimeoutError, ssl.SSLError, OSError) as e:
            reason = str(getattr(e, "reason", e))
    return ("warn", None, reason or "request failed", attempts)

def main(argv=None):
    ap = argparse.ArgumentParser(description="Check external URLs return 2xx/3xx.")
    ap.add_argument("--ci", action="store_true", help="PR gate: only URLs in files changed vs base SHA")
    ap.add_argument("--root", default=".", help="repo root (default: cwd)")
    ap.add_argument("--timeout", type=float, default=10.0, help="per-request timeout seconds (default 10)")
    ap.add_argument("--retries", type=int, default=1, help="retries on network errors (default 1)")
    ap.add_argument("--workers", type=int, default=10, help="concurrency (default 10)")
    ap.add_argument("--max-urls", type=int, default=0, help="limit number of URLs to check (0=all)")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    if args.ci:
        sources, base, files = ci_sources(root)
        print(f"CI mode: base={base}, changed files={len(files)}, unique URLs={len(sources)}")
    else:
        sources = whole_repo_sources(root)
        print(f"Whole-repo mode: unique URLs={len(sources)} (_site/data.json + html files in _site)")
    if not sources:
        print("No URLs found to check.")
        return 0
    urls = list(sources.keys())

    if not args.ci:
        # Respect robots.txt for every domain before checking any URL
        kept, skipped, blocked = robots_filtered_urls(urls, args.timeout, args.workers)
        print(f"Robots.txt policy: {len(skipped)} URLs disallowed across {len(blocked)} fully-blocked domains")
        for n in sorted(blocked):
            print(f"  DO NOT CHECK: https://{n}/ — robots.txt disallows crawling this site")
        urls = kept

        bot_domains = load_bot_protection_domains(root)
        if bot_domains:
            filtered = []
            skipped = 0
            for u in urls:
                if urllib.parse.urlparse(u).netloc in bot_domains:
                    skipped += 1
                else:
                    filtered.append(u)
            if skipped:
                print(f"Skipping {skipped} URLs from {len(bot_domains)} known bot-protection domains")
            urls = filtered

    if args.max_urls:
        urls = urls[:args.max_urls]
        print(f"Limiting to first {len(urls)} URLs (--max-urls={args.max_urls})")
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(check_one, u, args.timeout, args.retries): u for u in urls}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            results[futs[fut]] = fut.result()
            done += 1
            if done % 100 == 0 or done == len(futs):
                print(f"  checked {done}/{len(futs)}", flush=True)
    cats = collections.Counter(v[0] for v in results.values())
    codes = collections.Counter(str(v[1]) for v in results.values())
    for label in ("fail", "warn"):
        items = [(u, r) for u, r in results.items() if r[0] == label]
        print(f"\n== {label.upper()} ({len(items)}) ==")
        for u, (cat, status, reason, att) in sorted(items):
            src = ", ".join(sorted(sources[u])[:3])
            print(f"[{status or '-'}] {u}  ({reason or 'see status'})  attempts={att}  source: {src}")
    print(f"\nSummary: pass={cats['pass']} fail={cats['fail']} warn={cats['warn']} total={len(results)}")
    print("Status codes: " + ", ".join(f"{k}:{v}" for k, v in sorted(codes.items())))

    if not args.ci:
        existing = load_bot_protection_domains(root)
        new_domains = set()
        for u, (cat, status, reason, att) in results.items():
            if cat == "warn" and status in BOT_PROTECTION_CODES:
                new_domains.add(urllib.parse.urlparse(u).netloc)
        # robots.txt fully-blocked domains are also do-not-check
        new_domains |= blocked
        all_domains = existing | new_domains
        save_bot_protection_domains(root, all_domains)

        bot_items = [(u, r) for u, r in results.items() if r[0] == "warn" and r[1] in BOT_PROTECTION_CODES]
        print(f"\nBot-protection warnings ({len(bot_items)} URLs):")
        print(f"  Domains saved to {BOT_PROTECTION_FILE}: {len(all_domains)} total ({len(new_domains)} new this run)")
        for u, (cat, status, reason, att) in sorted(bot_items):
            print(f"[{status}] {u} — likely bot protection; recommend manual verification")
        if bot_items:
            print("\nRecommendation: manually check the above URLs in a browser — these domains block automated requests.")
    else:
        bot_items = [(u, r) for u, r in results.items() if r[0] == "warn" and r[1] in BOT_PROTECTION_CODES]
        if bot_items:
            print(f"\nBot-protection warnings ({len(bot_items)} URLs):")
            for u, (cat, status, reason, att) in sorted(bot_items):
                print(f"[{status}] {u} — likely bot protection; recommend manual verification")

    return 1 if cats["fail"] else 0

if __name__ == "__main__":
    sys.exit(main())
