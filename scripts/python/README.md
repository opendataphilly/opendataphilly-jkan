# Python Scripts — OpenDataPhilly JKAN

This directory contains three utility scripts for maintaining the OpenDataPhilly JKAN site. All scripts run from the **repo root** and share a common virtual environment.

## Quick Start — Developer Environment

```bash
git clone git@github.com:opendataphilly/opendataphilly-jkan.git
cd opendataphilly-jkan

cd scripts/python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## `check_urls.py` — URL Health Check

Validates all external links in the built site against robots.txt, skips known bot-protection domains, retries failures, and reports dead links.

Skip rules come from `check_urls_ignorelist.csv` and are applied before any HTTP request:

| Column | Meaning |
|--------|---------|
| `date_added` | ISO date the rule was added |
| `pattern` | Domain, regex, or exact URL to match |
| `skip_type` | `domain`, `regex`, or `exact` |
| `reason` | Why the URL is skipped |
| `needs_playwright` | Default `false`. Set `true` for URLs that render empty without a headless browser. These are skipped when `--skip-playwright` is used, checked normally otherwise. |
| `bypass_skip` | Default `false` → rule **skips** the URL. Set `true` to ignore this rule. |

### Manual Usage

```bash
cd scripts/python

# Quick smoke test
python3 check_urls.py --max-urls 200

# Full run (CI mode uses --ci)
python3 check_urls.py

# Skip URLs that need a headless browser (e.g., metadata.phila.gov)
python3 check_urls.py --skip-playwright
```

### CI Integration
Runs automatically on every pull request via `.github/workflows/ci.yml` with `--ci`, fails on any 4xx/5xx result, and uploads the full log as an artifact on failure. Reports are written to `scripts/python/check-urls-report.md` and `check-urls-report.csv`.

## `check_urls_ignorelist.csv` — Unified Skip Configuration

Combines domain‑level bot‑protection skips and regex URL patterns into one CSV, sorted by `date_added` most recent first.

**Default behavior:** a row with `bypass_skip=false` (or omitted) skips matching URLs entirely. Set `bypass_skip=true` to *bypass* the skip so the URL is checked normally.

To add your own skip, append a line; `bypass_skip` is optional and defaults to `false`.

## `ckan2jkan.py` — CKAN → JKAN Frontmatter

Converts a CKAN dataset JSON dump into JKAN‑ready markdown files with YAML frontmatter. Input is a JSON array of CKAN `package_show` responses.

### Manual Usage

```bash
cd scripts/python
curl "https://www.opendataphilly.org/api/action/package_list?all_fields=False" | jq -r '.result[]' \
  | xargs -I{} curl -s "https://www.opendataphilly.org/api/action/package_show?id={}" \
  > working_files/odp_datasets.json

python3 ckan2jkan.py --input_file working_files/odp_datasets.json

mv working_files/_datasets/* _datasets/
mv working_files/_organizations/* _organizations/
mv working_files/img/organizations/* img/organizations/
```

> ⚠️ **Not in CI** — run manually when importing a full catalog from CKAN

## `import-chester-county.py` — Chester County ArcGIS Sync

Synchronizes Chester County, PA open datasets from ArcGIS Hub API into JKAN frontmatter. Creates, updates, or deletes markdown files in `_datasets/` based on the current ArcGIS catalog.

### Manual Usage

```bash
cd scripts/python
python3 import-chester-county.py --dry-run   # preview, no writes
python3 import-chester-county.py             # writes _datasets/
```

> ⚠️ **Not in CI** — run manually to import Chester County datasets

## CI Workflow — `.github/workflows/ci.yml`

CI runs `check_urls.py --ci` on every pull request.
