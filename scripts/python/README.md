# Python Scripts — OpenDataPhilly JKAN

This directory contains three utility scripts for maintaining the OpenDataPhilly JKAN site. All scripts run from the **repo root** and share a common virtual environment.

---

## Quick Start — Developer Environment

```bash
git clone git@github.com:opendataphilly/opendataphilly-jkan.git
cd opendataphilly-jkan

cd scripts/python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
## Scripts Overview

| Script | Purpose | CI Integration |
|--------|---------|----------------|
| `check_urls.py` | Validate all external URLs in `_site/` (HTML + `data.json`) against robots.txt, with retries and bot-protection handling | Runs on every PR via `.github/workflows/ci.yml` (see below) |
| `ckan2jkan.py` | Convert CKAN dataset JSON → JKAN frontmatter markdown | Manual only; not in CI |
| `import-chester-county.py` | Sync Chester County ArcGIS Hub datasets → JKAN frontmatter | Manual only; not in CI |

## `check_urls.py` — URL Health Check

**Validates all external links in the built site.** Enforces `robots.txt`, skips known bot-protection domains, retries failures, and reports dead links.

### Manual Usage

```bash
cd scripts/python
python3 check_urls.py

# Limit for quick smoke test
python3 check_urls.py --max-urls 200

python3 check_urls.py
```

### CI Integration
Runs automatically on **every pull request** via `.github/workflows/ci.yml`: executes with `--ci`, fails the workflow if any URL returns 4xx/5xx, uploads full log as artifact on failure, posts summary to GitHub Step Summary

## `ckan2jkan.py` — CKAN → JKAN Frontmatter

**Converts a CKAN dataset JSON dump into JKAN-ready markdown files** with YAML frontmatter. Input is a JSON array of CKAN `package_show` responses.

### Manual Usage

```bash
cd scripts/python
curl "https://www.opendataphilly.org/api/action/package_list?all_fields=False" | jq -r '.result[]' \
  | xargs -I{} curl -s "https://www.opendataphilly.org/api/action/package_show?id={}" \
  > working_files/odp_datasets.json

python3 ckan2jkan.py \
  --input_file working_files/odp_datasets.json

# Promote to site (overwrites existing!)
mv working_files/_datasets/* _datasets/
mv working_files/_organizations/* _organizations/
mv working_files/img/organizations/* img/organizations/
```

**Outputs**: `working_files/_datasets/*.md` (datasets), `working_files/_organizations/*.md` (organizations), `working_files/img/organizations/*` (logos).

> ⚠️ **Not in CI** — run manually when importing a full catalog from CKAN

## `import-chester-county.py` — Chester County ArcGIS Sync

**Synchronizes Chester County, PA open datasets** from ArcGIS Hub API into JKAN frontmatter. Creates, updates, or deletes markdown files in `_datasets/` based on the current ArcGIS catalog.

### Manual Usage

```bash
cd scripts/python
# Dry run first (no writes)
python3 import-chester-county.py --dry-run

# Creates/updates/deletes files in _datasets/
python3 import-chester-county.py
```

> ⚠️ **Not in CI** — run manually to import Chester County datasets

## CI Workflow — `.github/workflows/ci.yml`

The current CI runs **only `check_urls.py`** on every PR.
