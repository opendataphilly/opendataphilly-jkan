"""
import-montgomery-county.py

Synchronizes Montgomery County, PA open data into the OpenDataPhilly JKAN repository
by creating, updating, or removing dataset markdown files in _datasets.

- Datasets come from the Hub DCAT-US feed behind the county's data portal
  (https://gis.montcopa.org/opendata/datasets.html). Like that page, it makes one
  dataset per ArcGIS item; an item with several data layers gets one resource group
  per layer.
- Applications come from the portal's Apps & Tools page plus its Community Profile
  and Community Atlas pages; each becomes a dataset with one Application resource.

Usage:
    python import/import-montgomery-county.py

Prerequisites:
    pip install requests python-frontmatter python-slugify
"""

import html
import re
import sys
from datetime import date
from pathlib import Path

import requests
from slugify import slugify

from county_import_common import (
    REPO_PATH, LOG_DIR, setup_logging, fetch_with_retry, fetch_json, epoch_ms_to_date,
    item_notes, clean_notes, display_name, diff_frontmatter, write_md_file, read_md_frontmatter,
)

# ---------------------------------------------------------------------------
# Configuration constants
# ---------------------------------------------------------------------------

LOG_BASE_NAME = "odp-montco-sync"

# Base file name prefix for Montgomery County datasets saved in OpenDataPhilly
MD_BASE_NAME = "montco-"

PORTAL_URL = "https://gis.montcopa.org/opendata/"
# The feed the portal's datasets page reads
DCAT_FEED_URL = "https://gis-montcopa.hub.arcgis.com/api/feed/dcat-us/1.1.json"
# The page whose APPS list holds the county's applications
APPS_PAGE_URL = PORTAL_URL + "apps.html"
# Portal pages that are applications themselves: page -> portal category
PORTAL_APP_PAGES = {"census.html": "census", "atlas.html": "planning"}
# ArcGIS item endpoint, used for summaries, categories and app metadata
ARCGIS_ITEM_URL = "https://www.arcgis.com/sharing/rest/content/items/"

ORGANIZATION = "Montgomery County Data and Mapping Services Division"
MAINTAINER_EMAIL = "david.long@montgomerycountypa.gov"
MAINTAINER_LINK = PORTAL_URL

# Must match a name in _data/licenses.yml
DATA_LICENSE = "Montgomery County Data Disclaimer"

# Items the county lists but other publishers own. ODP lists SEPTA, FEMA and DVRPC
# data from the source, and the Esri ACS layers are national. Empty this to import them.
THIRD_PARTY_PUBLISHERS = {"Esri", "SEPTA", "FEMA", "DVRPC"}

# National or statewide services the county links to without filtering them to the county
THIRD_PARTY_SERVICES = (
    "https://services9.arcgis.com/RHVPKKiFTONKtxq3/",  # Esri Living Atlas: NOAA, NWS, DOE, drought, stream gauges
    "https://gis.penndot.gov/",                         # PennDOT statewide power outages
)

# Further items to skip: item id -> reason
EXCLUDED_ITEMS = {
    # County-hosted, but a copy of SEPTA's whole Regional Rail feed (ODP has septa-live-map)
    "6df8b8e0ff654257b8e66ad514636fe1": "SEPTA Live Train View",
}

# Category mapping: portal category (lower case) -> ODP categories. The datasets page
# assigns categories from item keywords and ArcGIS categories; the apps page gives one.
CATEGORY_MAP = {
    "boundaries": ["Boundaries"],
    "census": ["Economy", "Planning / Zoning"],
    "community": ["Health / Human Services"],
    "elections": ["Elections / Politics"],
    "election results": ["Elections / Politics"],
    "environment": ["Environment"],
    "facilities-assets": ["Planning / Zoning"],
    "facilites-assets": ["Planning / Zoning"],  # spelling used in the ArcGIS categories
    "health": ["Health / Human Services"],
    "human services": ["Health / Human Services"],
    "imagery": ["Environment", "Planning / Zoning", "Real Estate / Land Records"],
    "legislative-courts": ["Boundaries", "Elections / Politics"],
    # Road conditions, outages, weather warnings and incidents
    "live feeds": ["Public Safety"],
    "parcels": ["Real Estate / Land Records"],
    "planning": ["Planning / Zoning"],
    "property": ["Real Estate / Land Records"],
    "public safety": ["Public Safety"],
    "recreation": ["Parks / Recreation"],
    "transportation": ["Transportation"],
    "utility": ["Planning / Zoning"],
}

# Category exceptions: item id (or app URL) -> ODP categories, used instead of the mapping
CATEGORY_OVERRIDES = {
    "c71aca0d359e4cc291459612cd144686": ["Food"],  # Farmers Markets: no portal category
}

# Datasets to combine: combined title -> pattern matched against the generated titles.
# A captured year becomes each member's resource group (newest first), so a new year
# joins automatically; a pattern without a group just adds the members' resources.
DATASET_OVERRIDES = {
    "Montgomery County Election Results": r"^Montgomery County GE (\d{4}) Election Results$",
    "Montgomery County Election Precincts": r"^Montgomery County GE (\d{4}) Precincts$",
    "Montgomery County Future Land Use": r"^Montgomery County Future Land Use (\d{4})$",
    "Montgomery County Growth and Preservation": r"^Montgomery County Growth and Preservation (\d{4})$",
    "Montgomery County Land Use": r"^Montgomery County Land Use (\d{4})$",
    "Montgomery County Imagery - DVRPC": r"^Montgomery County Imagery (\d{4}) - DVRPC$",
    "Montgomery County Imagery - PAMAP": r"^Montgomery County Imagery (\d{4}) - PAMAP$",
    "Montgomery County Imagery - PEMA": r"^Montgomery County Imagery (\d{4}) - PEMA$",
    "Montgomery County Imagery - Pictometry": r"^Montgomery County Imagery (\d{4}) - Pictometry$",
    # The zoning app's link goes in the zoning dataset
    "Montgomery County Municipal Zoning": r"^Montgomery County Municipal Zoning$",
}
COMBINED = "combined:"  # key prefix for combined records

# Download formats taken from the feed: DCAT distribution title -> ODP format
DOWNLOAD_FORMATS = {"CSV": "CSV", "GeoJSON": "GeoJSON", "Shapefile": "SHP"}

# Dataset slugs to skip, without the MD_BASE_NAME prefix (e.g. "parcels")
EXCLUDED_SLUGS: list[str] = []

# Prefix for titles that do not already mention Montgomery. Set to None to disable.
TITLE_PREFIX = "Montgomery County"

TEST_MODE = False  # only the first 10 datasets
DRY_RUN = False    # log changes without writing or deleting files

# ---------------------------------------------------------------------------
# Datasets: feed parsing
# ---------------------------------------------------------------------------

def item_id(entry: dict) -> str | None:
    """The 32-character ArcGIS item id in a feed entry's identifier or landing page."""
    m = re.search(r"[0-9a-f]{32}", f"{entry.get('identifier', '')} {entry.get('landingPage', '')}", re.I)
    return m.group(0).lower() if m else None


def sublayer(entry: dict) -> str | None:
    """The layer number of a per-layer feed entry; None for the item's own entry."""
    m = re.search(r"[?&]sublayer=(\d+)", entry.get("identifier", ""))
    return m.group(1) if m else None


def distribution(entry: dict, title: str) -> str | None:
    return next((d.get("accessURL") for d in entry.get("distribution", []) if d.get("title") == title), None)


def api_url(entry: dict) -> str | None:
    """The entry's GeoService URL, narrowed to its layer when the entry is one layer."""
    url = distribution(entry, "ArcGIS GeoService")
    if url and sublayer(entry) and re.search(r"/(Feature|Map|Image)Server/?$", url):
        url = f"{url.rstrip('/')}/{sublayer(entry)}"
    return url


def build_resources(title: str, entries: list[dict], imagery: bool = False) -> list[dict]:
    """Metadata first; then CSV, GeoJSON, SHP and API per data layer, grouped when there are several."""
    main = next((e for e in entries if not sublayer(e)), entries[0])
    resources = [{"name": f"{title} (Metadata)", "url": main["landingPage"], "format": "HTML"}]
    # Imagery sublayers are tile indexes and footprints, so like the portal list just the service
    layers = [] if imagery else [e for e in entries if any(distribution(e, t) for t in DOWNLOAD_FORMATS)]
    for e in layers:
        name = display_name(e["title"]) if len(layers) > 1 else title
        group = {"group": name} if len(layers) > 1 else {}
        for dcat_title, fmt in DOWNLOAD_FORMATS.items():
            if distribution(e, dcat_title):
                resources.append({"name": f"{name} ({fmt})", "url": distribution(e, dcat_title), "format": fmt, **group})
        if api_url(e):
            resources.append({"name": f"{name} (API)", "url": api_url(e), "format": "API", **group})
    if not layers and api_url(main):
        # Imagery and live services have no downloads; Experience "GeoService" links are apps
        url = api_url(main)
        if re.search(r"/(Feature|Map|Image)Server", url):
            resources.append({"name": f"{title} (API)", "url": url, "format": "API"})
        else:
            resources.append({"name": f"{title} (Application)", "url": url, "format": "HTML"})
    return resources


def portal_categories(entries: list[dict], item: dict) -> set[str]:
    """Keywords and ArcGIS categories that name a portal category, lower-cased."""
    words = {k.lower() for e in entries for k in e.get("keyword", [])}
    words |= {c.rsplit("/", 1)[-1].lower() for c in item.get("categories") or []}
    return words & CATEGORY_MAP.keys()


def skip_reason(entries: list[dict]) -> str | None:
    """Why an item is left out, or None to import it."""
    publisher = (entries[0].get("publisher") or {}).get("name")
    if publisher in THIRD_PARTY_PUBLISHERS:
        return f"published by {publisher}"
    if item_id(entries[0]) in EXCLUDED_ITEMS:
        return "in EXCLUDED_ITEMS"
    if any((api_url(e) or "").startswith(THIRD_PARTY_SERVICES) for e in entries):
        return "national or statewide service"
    if not any(api_url(e) or any(distribution(e, t) for t in DOWNLOAD_FORMATS) for e in entries):
        return "no data downloads or service"  # the portal hides these too
    return None


def fetch_datasets(logger) -> tuple[dict[str, dict], bool]:
    """
    Return (item id -> frontmatter, complete) for the county's data items.
    complete is False if any item could not be read. Aborts if the feed is unreachable.
    """
    try:
        feed = fetch_json(DCAT_FEED_URL, logger)
    except (requests.RequestException, ValueError) as exc:
        logger.error(f"DCAT feed failed: {exc}. Aborting run.")
        sys.exit(1)
    entries_by_item: dict[str, list[dict]] = {}
    for entry in feed.get("dataset", []):
        if item_id(entry):
            entries_by_item.setdefault(item_id(entry), []).append(entry)
    if not entries_by_item:
        logger.error("DCAT feed listed no datasets. Aborting run.")
        sys.exit(1)
    logger.info(f"Feed lists {len(entries_by_item)} items")

    records: dict[str, dict] = {}
    complete = True
    for iid, entries in entries_by_item.items():
        reason = skip_reason(entries)
        if reason:
            logger.info(f"SKIP {entries[0].get('title')}: {reason}")
            continue
        try:
            item = fetch_json(f"{ARCGIS_ITEM_URL}{iid}?f=json", logger)
        except (requests.RequestException, ValueError) as exc:
            logger.error(f"Could not read item {entries[0].get('title')} ({iid}): {exc}")
            complete = False
            continue
        main = next((e for e in entries if not sublayer(e)), entries[0])
        title = full_title(item.get("title") or main["title"])
        categories = portal_categories(entries, item)
        snippet = item.get("snippet") or ""
        if snippet.strip().lower() == (item.get("title") or "").strip().lower():
            snippet = ""  # most summaries just repeat the title
        records[iid] = record(
            iid, title, item_notes({"snippet": snippet, "description": item.get("description")}),
            categories, build_resources(title, entries, imagery="imagery" in categories),
            created=(main.get("issued") or "")[:10] or None,
            modified=(main.get("modified") or "")[:10] or None,
            tags=item.get("tags") or main.get("keyword") or [], logger=logger,
        )
    return records, complete


# ---------------------------------------------------------------------------
# Applications
# ---------------------------------------------------------------------------

def page_text(url: str, logger) -> str:
    # The portal sends no charset, so requests would guess Latin-1 and garble dashes
    return fetch_with_retry(url, logger).content.decode("utf-8", "replace")


def parse_apps(page: str) -> list[dict]:
    """The entries of the `const APPS = [...]` list on the apps page, as dicts."""
    m = re.search(r"const APPS\s*=\s*\[(.*?)\n\];", page, re.S)
    if not m:
        return []
    body = re.sub(r"^\s*//.*$", "", m.group(1), flags=re.M)  # drops commented-out examples
    apps = []
    for obj in re.findall(r"\{[^{}]*\}", body):
        app = {}
        for key, value in re.findall(r"(\w+)\s*:\s*('(?:[^'\\]|\\.)*'|null|true|false|\[[^\]]*\])", obj):
            if value.startswith("'"):
                app[key] = value[1:-1].replace("\\'", "'")
            elif value.startswith("["):
                app[key] = [s[1:-1].replace("\\'", "'") for s in re.findall(r"'(?:[^'\\]|\\.)*'", value)]
            else:
                app[key] = {"null": None, "true": True, "false": False}[value]
        if app.get("url"):
            apps.append(app)
    return apps


def page_title_and_description(page: str) -> tuple[str | None, str | None]:
    """A portal page's title (without the site name) and meta description."""
    title = re.search(r"<title>(.*?)</title>", page, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', page)
    return (html.unescape(title.group(1)).split(" — ")[0].strip() if title else None,
            html.unescape(desc.group(1)).strip() if desc else None)


def app_resources(title: str, url: str) -> list[dict]:
    return [{"name": f"{title} (Application)", "url": url, "format": "HTML"}]


def fetch_apps(logger) -> tuple[dict[str, dict], bool]:
    """Return (item id or URL -> frontmatter, complete) for the portal's applications."""
    records: dict[str, dict] = {}
    complete = True
    try:
        apps = parse_apps(page_text(APPS_PAGE_URL, logger))
    except requests.RequestException as exc:
        logger.error(f"Apps page failed: {exc}")
        apps = []
    if not apps:
        logger.error("No applications read from the apps page; no files will be deleted this run.")
        complete = False
    for app in apps:
        item = {}
        if app.get("itemId"):
            # shortcut: assumes ArcGIS Online items; apps with portal: 'montco' would need its sharing URL
            try:
                item = fetch_json(f"{ARCGIS_ITEM_URL}{app['itemId']}?f=json", logger)
            except (requests.RequestException, ValueError) as exc:
                logger.error(f"Could not read app item {app['itemId']}: {exc}")
                complete = False
                continue
        title = full_title(app.get("title") or item.get("title") or "")
        if not title.strip():
            logger.error(f"App {app['url']} has no title; skipping it.")
            continue
        key = app.get("itemId") or app["url"]
        records[key] = record(
            key, title,
            app.get("desc") or item_notes({"snippet": item.get("snippet"), "description": item.get("description")}),
            {(app.get("cat") or "").lower()} & CATEGORY_MAP.keys(), app_resources(title, app["url"]),
            created=epoch_ms_to_date(item.get("created")), modified=epoch_ms_to_date(item.get("modified")),
            tags=app.get("tags") or item.get("tags") or [], logger=logger,
        )
    for page_name, category in PORTAL_APP_PAGES.items():
        url = PORTAL_URL + page_name
        try:
            name, desc = page_title_and_description(page_text(url, logger))
        except requests.RequestException as exc:
            logger.error(f"Could not read {url}: {exc}")
            complete = False
            continue
        title = full_title(name or page_name)
        records[url] = record(url, title, desc, {category}, app_resources(title, url), logger=logger)
    return records, complete


# ---------------------------------------------------------------------------
# Records and files
# ---------------------------------------------------------------------------

def full_title(name: str) -> str:
    name = display_name(name)
    return name if not TITLE_PREFIX or "montgomery" in name.lower() else f"{TITLE_PREFIX} {name}"


def file_stem(title: str) -> str:
    """montco-<slug>, without the "montgomery-county-" most titles start with."""
    return MD_BASE_NAME + re.sub(r"^montgomery-county-", "", slugify(title))


def record(key, title, notes, portal_cats, resources, created=None, modified=None, tags=(), logger=None) -> dict:
    categories = CATEGORY_OVERRIDES.get(key) or [c for name in sorted(portal_cats) for c in CATEGORY_MAP[name]]
    categories = list(dict.fromkeys(categories))
    if not categories:
        logger.warning(f"{title}: no ODP category; add it to CATEGORY_OVERRIDES")
    return {
        "title": title,
        "organization": ORGANIZATION,
        "notes": clean_notes(notes),
        "area_of_interest": "Montgomery County, PA",
        "created": created,
        "category": categories,
        "license": DATA_LICENSE,
        "maintainer": ORGANIZATION,
        "maintainer_email": MAINTAINER_EMAIL,
        "maintainer_link": MAINTAINER_LINK,
        "maintainer_phone": None,
        "metadata_modified": date.today(),
        "modified": modified,
        "resources": resources,
        "schema": "philadelphia",
        "source": ORGANIZATION,
        "tags": list(tags),
        "time_period": None,
        "usage": None,
    }


def combine(records: dict[str, dict]) -> dict[str, dict]:
    """Replace the records DATASET_OVERRIDES matches with one combined record per title."""
    members: dict[str, list[tuple[str, dict]]] = {}
    result: dict[str, dict] = {}
    for key, fm in records.items():
        title = next((t for t, pattern in DATASET_OVERRIDES.items() if re.search(pattern, fm["title"])), None)
        if title is None:
            result[key] = fm
        else:
            m = re.search(DATASET_OVERRIDES[title], fm["title"])
            members.setdefault(title, []).append((m.group(1) if m.groups() else "", fm))
    for title, group in members.items():
        group.sort(key=lambda m: m[0], reverse=True)  # newest first; stable for equal labels
        resources = [
            {**r, "group": f"{label} - {r['group']}" if r.get("group") else label} if label else dict(r)
            for label, fm in group for r in fm["resources"]
        ]
        resources.sort(key=lambda r: not r["name"].endswith("(Application)"))  # apps first; stable
        fms = [fm for _, fm in group]
        dates = lambda field: [fm[field] for fm in fms if fm[field]]
        result[COMBINED + title] = {
            **fms[0],  # notes and the rest from the newest member
            "title": title,
            "category": list(dict.fromkeys(c for fm in fms for c in fm["category"])),
            "created": min(dates("created"), default=None),
            "modified": max(dates("modified"), default=None),
            "resources": resources,
            "tags": list(dict.fromkeys(t for fm in fms for t in fm["tags"])),
        }
    return result


def record_key(url: str) -> str:
    """A file's key: the item id in its first resource URL, or the URL itself (self-hosted apps)."""
    m = re.search(r"[0-9a-f]{32}", url)
    return m.group(0) if m else url


def existing_files(logger) -> dict[str, Path]:
    """Key -> Path for the Montgomery County files in _datasets/, read from the first resource."""
    result: dict[str, Path] = {}
    for p in sorted((Path(REPO_PATH) / "_datasets").glob(f"{MD_BASE_NAME}*.md")):
        try:
            key = record_key(read_md_frontmatter(p)["resources"][0]["url"])
        except (KeyError, IndexError, TypeError):
            logger.warning(f"{p.name}: no resource URL, so it is left alone")
            continue
        if key in result:
            logger.warning(f"{p.name}: same item as {result[key].name}, so it is left alone")
        else:
            result[key] = p
    return result


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    logger, log_filename = setup_logging(LOG_DIR, LOG_BASE_NAME)
    logger.info(f"=== Run started === Log file: {log_filename}")
    if DRY_RUN:
        logger.warning("DRY RUN ENABLED — no files will be written, updated, or deleted.")

    existing = existing_files(logger)
    logger.info(f"Found {len(existing)} existing ODP files with prefix \"{MD_BASE_NAME}\"")
    records, complete = fetch_datasets(logger)
    apps, apps_complete = fetch_apps(logger)
    for key, app in apps.items():
        if key in records:
            logger.warning(f"{app['title']}: also a dataset item; keeping the dataset")
        else:
            records[key] = app  # after the datasets, so a dataset keeps the plain file name
    complete = complete and apps_complete
    records = combine(records)
    if not complete:
        logger.warning("Some items could not be read; no files will be deleted this run.")
    if TEST_MODE:
        records = dict(list(records.items())[:10])
        logger.warning("TEST MODE ENABLED — processing first 10 datasets only.")

    datasets_dir = Path(REPO_PATH) / "_datasets"
    taken = {p.stem for p in datasets_dir.glob("*.md")}
    counts = {"added": 0, "updated": 0, "deleted": 0}
    claimed: set[Path] = set()

    for key, new_fm in records.items():
        if file_stem(new_fm["title"])[len(MD_BASE_NAME):] in EXCLUDED_SLUGS:
            logger.info(f"SKIP {new_fm['title']} (in EXCLUDED_SLUGS)")
            continue
        if key.startswith(COMBINED):
            stem = file_stem(new_fm["title"])  # its title is ours, so it names the file
            old = datasets_dir / f"{stem}.md"
            if stem in taken and old not in existing.values():
                logger.error(f"No free filename for \"{new_fm['title']}\"; skipping it.")
                continue
        elif key in existing:
            stem = existing[key].stem  # a retitled item keeps its file
        else:
            stem = file_stem(new_fm["title"])
            if stem in taken:
                is_app = new_fm["resources"][0]["name"].endswith("(Application)")
                stem = f"{stem}-app" if is_app else f"{stem}-{record_key(key)[:6]}"
            if stem in taken:
                logger.error(f"No free filename for \"{new_fm['title']}\" ({key}); skipping it.")
                continue
        taken.add(stem)
        path = datasets_dir / f"{stem}.md"
        if path in claimed:
            logger.error(f"{path.name} is already written this run; skipping \"{new_fm['title']}\" ({key}).")
            continue
        claimed.add(path)

        if path.exists():
            try:
                old_fm = read_md_frontmatter(path)
            except OSError as exc:
                logger.error(f"Could not read {path.name}: {exc}")
                continue
            changed = [f for f in diff_frontmatter(old_fm, new_fm) if f != "metadata_modified"]
            if not changed:
                continue
            action, count = f"UPDATE {path.name} (fields: {', '.join(changed)})", "updated"
        else:
            action, count = f"ADD {path.name}", "added"
        if DRY_RUN:
            logger.warning(f"DRY RUN — would {action}")
        else:
            try:
                write_md_file(path, new_fm)
            except OSError as exc:
                logger.error(f"Could not write {path.name}: {exc}")
                continue
            logger.info(action)
        counts[count] += 1

    if complete and not TEST_MODE:  # a partial listing proves nothing about absent items
        for path in existing.values():
            if path in claimed:
                continue
            if DRY_RUN:
                logger.warning(f"DRY RUN — would DELETE {path.name}")
            else:
                try:
                    path.unlink()
                except OSError as exc:
                    logger.error(f"Could not delete {path.name}: {exc}")
                    continue
                logger.info(f"DELETE {path.name} (no longer produced from the catalog)")
            counts["deleted"] += 1

    prefix = "DRY RUN complete. Would have added" if DRY_RUN else "Run complete. Added"
    logger.info(f"{prefix} {counts['added']}, updated {counts['updated']}, deleted {counts['deleted']} file(s).")


if __name__ == "__main__":
    main()
