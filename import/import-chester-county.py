"""
import-chester-county.py

Synchronizes Chester County, PA open datasets from the ArcGIS Hub API into
the OpenDataPhilly JKAN repository by creating, updating, or removing dataset
markdown files in the _datasets directory.

Usage:
    python import/import-chester-county.py

Prerequisites:
    pip install requests python-frontmatter python-slugify
"""

import html
import os
import re
import sys
import time
import logging
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urlencode

import requests
import frontmatter
from slugify import slugify

# ---------------------------------------------------------------------------
# Configuration constants
# ---------------------------------------------------------------------------

# Repo root and log directory, relative to this script (import/ lives in the repo root)
REPO_PATH = str(Path(__file__).resolve().parent.parent)
LOG_DIR = str(Path(__file__).resolve().parent / "logs")

# Base name used to construct log filenames
LOG_BASE_NAME = "odp-chester-sync"

# Base file name prefix for Chester County datasets saved in OpenDataPhilly
MD_BASE_NAME = "chester-cty-"

# Hub v3 was retired in 2026 (issue #813). The site's own OGC Search API lists only
# the items in its open data catalog: https://hub.arcgis.com/api/search/definition/
ARCGIS_SEARCH_URL = (
    "https://chester-county-s-gis-hub-chesco.hub.arcgis.com/api/search/v1/collections/dataset/items"
)
# Hub Download API v1: https://hub.arcgis.com/api/download/v1/definition/
ARCGIS_DOWNLOAD_URL = "https://hub.arcgis.com/api/download/v1/items/"
# ArcGIS item endpoint, used for the item's groups (mapped to categories)
ARCGIS_ITEM_URL = "https://www.arcgis.com/sharing/rest/content/items/"

# ArcGIS Hub portal base URL (used for dataset "about" pages)
ARCGIS_HUB_BASE_URL = "https://chester-county-s-gis-hub-chesco.hub.arcgis.com/datasets/"

ARCGIS_ORG_ID = "G4S1dGvn7PIgYd6Y"
ARCGIS_SOURCE_PREFIX = "ChescoMaps"

# Resource URL domains that indicate an ArcGIS-hosted dataset
ARCGIS_SOURCE_DOMAINS = [
    "chester-county-s-gis-hub-chesco.hub.arcgis.com",
    "hub.arcgis.com",
    "opendata.arcgis.com",
]

# License value written to all ODP dataset files; must match a name in _data/licenses.yml
DATA_LICENSE = "Chester County GIS Data Usage Policy"

# Group ID mapping: Chester County ArcGIS group ID -> category name used in CATEGORY_MAP
GROUP_ID_MAP = {
    "805a2f3557a04848a36a0cac74853bee": "Boundaries & Basemaps = Boundaries",
    "ac492e2c70b44431a5b3ccf5c2721cf8": "Parcel Data",
    "eb0718839d134a468b2cacad83647d90": "Community Safety",
    "b9a32bde3113433e990268c09bcd8932": "Historic",
    "d65cd4a6ae114927a4ee9754b72e1e23": "Hydro",
    "22cdccc001bb4d5f98743a88ecd75b54": "Education",
    "dc2b0918c9a5493f89651e5d93c60eea": "Elections",
    "a57097ec7eb9406595bfe358e148889b": "Housing, Census & Economy",
    "58626590ac2548a9921dd6eb66820047": "Land Use",
    "4b440536b41742f4ad888b06d3435ff9": "Parks & Recreation",
    "fcad5c38b09e474faa253d7b28a36e82": "Transportation",
}

# Project/sharing groups that aren't subject categories; ignored without a warning
IGNORED_GROUP_IDS = {
    "3919fe45a2104c62808cd3ce2c2c35d0",  # Kennett Greenway
    "5ad25b16bbc94fb896c8bcfaf2e45547",  # Downingtown - Active Transportation Group
    "f415fb1ab05147659b97c354e008c1b5",  # ESRI Share
    "3584434135a442d4befad0bae84b837c",  # DES Public Maps
}

# Category mapping: Chester County category -> ODP categories (list)
CATEGORY_MAP = {
    "Boundaries & Basemaps = Boundaries": ["Boundaries"],
    "Parcel Data": ["Real Estate / Land Records"],
    "Community Safety": ["Public Safety", "Health / Human Services"],
    "Historic": ["Planning / Zoning"],
    "Hydro": ["Environment"],
    "Education": ["Education"],
    "Elections": ["Elections / Politics"],
    "Housing, Census & Economy": ["Planning / Zoning", "Real Estate / Land Records", "Economy"],
    "Land Use": ["Planning / Zoning", "Real Estate / Land Records"],
    "Parks & Recreation": ["Parks / Recreation"],
    "Transportation": ["Transportation"],
    "Safety & Health": ["Health / Human Services", "Public Safety"],
    "TIP": ["Transportation", "Planning / Zoning"],
    "Transit": ["Transportation"],
}

# Update frequency mapping: ArcGIS updateFrequency value -> ISO 8601 repeating interval.
# Reserved for future use when ArcGIS exposes an updateFrequency field.
FREQUENCY_MAP = {
    "daily": "R/P1D",
    "weekly": "R/P1W",
    "monthly": "R/P1M",
    "annually": "R/P1Y",
    "as_needed": None,
    "not_planned": None,
}

# Dataset slugs to skip entirely during processing.
# Add slugified dataset names (e.g. "parcel-boundaries") to exclude them.
# The MD_BASE_NAME prefix should NOT be included in these values.
EXCLUDED_SLUGS: list[str] = []

# Prefix prepended to the title of datasets whose title does not already
# contain the word "Chester" (case-insensitive). Set to None to disable.
TITLE_PREFIX = "Chester County"

# When True, only the first 10 datasets are processed (for testing)
TEST_MODE = False

# When True, log all changes that would be made but do not write, update,
# or delete any files on disk
DRY_RUN = False

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------

def setup_logging(log_dir: str, log_base_name: str) -> tuple[logging.Logger, str]:
    """Create a new timestamped log file and return the configured logger and filename."""
    log_dir_path = Path(log_dir)
    log_dir_path.mkdir(parents=True, exist_ok=True)

    now_utc = datetime.now(tz=timezone.utc)
    log_filename = f"{log_base_name}-{now_utc.strftime('%Y-%m-%d-%H%M%S')}.log"
    log_path = log_dir_path / log_filename

    logger = logging.getLogger("odp-chester-sync")
    logger.setLevel(logging.DEBUG)

    # File handler
    fh = logging.FileHandler(log_path, encoding="utf-8")
    fh.setLevel(logging.DEBUG)

    # Console handler
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.DEBUG)

    fmt = logging.Formatter("[%(asctime)s UTC] [%(levelname)s] %(message)s",
                            datefmt="%Y-%m-%d %H:%M:%S")
    fmt.converter = time.gmtime  # force UTC timestamps
    fh.setFormatter(fmt)
    ch.setFormatter(fmt)

    logger.addHandler(fh)
    logger.addHandler(ch)

    return logger, log_filename


# ---------------------------------------------------------------------------
# HTTP helpers
# ---------------------------------------------------------------------------

def fetch_with_retry(url: str, logger: logging.Logger, timeout: int = 30) -> requests.Response:
    """
    Fetch a URL, retrying once after 5 seconds on failure.
    Raises requests.RequestException on persistent failure.
    """
    try:
        resp = requests.get(url, timeout=timeout)
        resp.raise_for_status()
        return resp
    except (requests.RequestException, requests.HTTPError) as exc:
        logger.warning(f"Request failed ({exc}), retrying in 5 seconds: {url}")
        time.sleep(5)
        resp = requests.get(url, timeout=timeout)
        resp.raise_for_status()
        return resp


# ---------------------------------------------------------------------------
# Date conversion
# ---------------------------------------------------------------------------

def epoch_ms_to_date(epoch_ms) -> str | None:
    """Convert Unix epoch milliseconds (int) to a YYYY-MM-DD string, or None."""
    if epoch_ms is None:
        return None
    try:
        return datetime.fromtimestamp(int(epoch_ms) / 1000, tz=timezone.utc).strftime("%Y-%m-%d")
    except (TypeError, ValueError, OSError):
        return None


# ---------------------------------------------------------------------------
# Step 2a: Enumerate existing Chester County ODP files
# ---------------------------------------------------------------------------

def get_existing_odp_files(repo_path: str, md_base_name: str, logger: logging.Logger) -> dict[str, Path]:
    """
    Return a dict mapping ArcGIS dataset id ("<item>_<layer>") -> Path for the
    Chester County files in _datasets/. The id is read from the file's Metadata
    link, so a file stays matched to its dataset when the title changes upstream.
    """
    result: dict[str, Path] = {}
    for p in sorted((Path(repo_path) / "_datasets").glob(f"{md_base_name}*.md")):
        dataset_id = dataset_id_in(p.read_text(encoding="utf-8"))
        if not dataset_id:
            logger.warning(f"{p.name}: no Hub Metadata link, so it is left alone")
        elif dataset_id in result:
            logger.warning(f"{p.name}: same dataset as {result[dataset_id].name}, so it is left alone")
        else:
            result[dataset_id] = p
    return result


def dataset_id_in(text: str) -> str | None:
    """The "<item>_<layer>" id in a file's Hub Metadata link, if any."""
    m = re.search(re.escape(ARCGIS_HUB_BASE_URL) + r"([0-9a-f]{32}_\d+)/about", text)
    return m.group(1) if m else None


def choose_stem(dataset_id: str, name: str, existing: dict[str, Path], taken: set[str]) -> str | None:
    """
    The filename stem for a dataset: its existing file's, whatever the title is now;
    otherwise the slugged name, with the layer number added if another file has that
    name. None if both are taken.
    """
    if dataset_id in existing:
        return existing[dataset_id].stem
    base = f"{MD_BASE_NAME}{slugify(name)}"
    for stem in (base, f"{base}-{dataset_id.rsplit('_', 1)[1]}"):
        if stem not in taken:
            return stem
    return None


# ---------------------------------------------------------------------------
# Step 2b: Fetch Chester County datasets from ArcGIS Hub
# ---------------------------------------------------------------------------

def fetch_json(url: str, logger: logging.Logger) -> dict:
    """Fetch JSON, treating an ArcGIS {"error": ...} body (sent with HTTP 200) as a failure."""
    body = fetch_with_retry(url, logger).json()
    if isinstance(body, dict) and "error" in body:
        raise requests.RequestException(f"ArcGIS error {body['error']}: {url}")
    return body


def service_layers(service_url: str, logger: logging.Logger) -> list[dict]:
    """
    Return the layer JSON for each layer an item covers. A FeatureServer item covers
    all of its layers; an item whose URL ends in /<layer id> covers just that layer.
    """
    url = service_url.rstrip("/")
    if re.search(r"/\d+$", url):
        return [fetch_json(f"{url}?f=json", logger)]
    service = fetch_json(f"{url}?f=json", logger)
    if not service.get("layers"):
        # Counted as unreadable, so the run deletes nothing on a bad answer
        raise ValueError(f"service lists no layers: {url}")
    return [fetch_json(f"{url}/{layer['id']}?f=json", logger) for layer in service["layers"]]


def layer_url(service_url: str, layer_id: int) -> str:
    """The GeoService URL of one layer; an item URL ending in /<n> already is one."""
    url = service_url.rstrip("/")
    return url if re.search(r"/\d+$", url) else f"{url}/{layer_id}"


def item_group_ids(item_id: str, logger: logging.Logger) -> list[str]:
    """Return the IDs of the public groups an item is shared with."""
    groups = fetch_json(f"{ARCGIS_ITEM_URL}{item_id}/groups?f=json", logger)
    return [g["id"] for key in ("admin", "member", "other") for g in groups.get(key, [])]


def fetch_arcgis_datasets(logger: logging.Logger) -> tuple[dict[str, dict], bool]:
    """
    List the feature services in Chester County's Hub catalog and expand each into
    its layers. Returns (dataset id "<item>_<layer>" -> attributes, complete), where
    complete is False if any item could not be read.
    Aborts (raises SystemExit) if the search endpoint is unreachable.
    """
    datasets: dict[str, dict] = {}
    complete = True
    url = ARCGIS_SEARCH_URL + "?" + urlencode({"filter": "type='Feature Service'", "limit": 100})
    items = []
    matched = None
    while url:
        try:
            body = fetch_json(url, logger)
        except requests.RequestException as exc:
            logger.error(f"ArcGIS search endpoint failed: {exc}. Aborting run.")
            sys.exit(1)
        items += body.get("features", [])
        matched = body.get("numberMatched")
        logger.info(f"Fetched {len(items)} of {matched} catalog items")
        url = next((link["href"] for link in body.get("links", []) if link.get("rel") == "next"), None)
    if not isinstance(matched, int) or len(items) < matched:
        logger.error(f"Search returned {len(items)} of {matched} catalog items")
        complete = False

    for item in items:
        props = item["properties"]
        if not (props.get("source") or "").startswith(ARCGIS_SOURCE_PREFIX):
            logger.info(f"SKIP {props.get('title')}: source is not {ARCGIS_SOURCE_PREFIX}")
            continue
        try:
            layers = service_layers(props["url"], logger)
            group_ids = item_group_ids(item["id"], logger)
        except (requests.RequestException, ValueError, KeyError) as exc:
            logger.error(f"Could not read {props.get('title')} ({item['id']}): {exc}")
            complete = False
            continue
        for layer in layers:
            datasets[f"{item['id']}_{layer['id']}"] = {
                # Same naming as Hub v3, which our filenames come from: the item title
                # for a one-layer item, the layer name when an item has several.
                "name": props["title"] if len(layers) == 1 else layer["name"],
                "layer_url": layer_url(props["url"], layer["id"]),
                "snippet": props.get("snippet"),
                "description": props.get("description"),
                "tags": props.get("tags"),
                "categories": props.get("categories"),
                "groupIds": group_ids,
                "created": props.get("created"),
                "itemModified": props.get("modified"),
                # Data edit date; None when the service doesn't report one
                "modified": (layer.get("editingInfo") or {}).get("lastEditDate"),
            }
    return datasets, complete


# ---------------------------------------------------------------------------
# Step 3b/3c: Build JKAN frontmatter dict from ArcGIS attributes
# ---------------------------------------------------------------------------

def clean_description(text: str | None) -> str | None:
    """Replace HTML <div> and </div> tags with <br/> in a description string."""
    if not text:
        return text
    return re.sub(r"</?div[^>]*>", "<br/>", text, flags=re.IGNORECASE)


def item_notes(attrs: dict) -> str | None:
    """
    The item's summary (snippet) makes the dataset description. Full descriptions can
    run to pages of metadata, which the Metadata resource already links to, so use
    the description only when there is no summary.
    """
    snippet = (attrs.get("snippet") or "").strip()
    description = attrs.get("description")
    plain = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", description or ""))).strip()
    # Older summaries were cut off at 250 characters mid-sentence; the description has the full text
    cut_off = snippet and not re.search(r"[.!?)]$", snippet) and plain.startswith(re.sub(r"\s+", " ", snippet))
    if snippet and not cut_off:
        return snippet
    return clean_description(description) or snippet or None


def map_categories(
    arcgis_categories: list,
    arcgis_group_ids: list,
    filename: str,
    logger: logging.Logger,
) -> list[str]:
    """
    Map ArcGIS category strings and group IDs to ODP category values.
    Both sources are checked; results are deduplicated.
    """
    logger.info(f"{filename}: ArcGIS categories = {arcgis_categories or '(none)'}")
    logger.info(f"{filename}: ArcGIS groupIds = {arcgis_group_ids or '(none)'}")

    # Resolve group IDs to category name strings first
    resolved_cats: list[str] = list(arcgis_categories or [])
    for gid in (arcgis_group_ids or []):
        cat_name = GROUP_ID_MAP.get(gid)
        if cat_name:
            resolved_cats.append(cat_name)
        elif gid not in IGNORED_GROUP_IDS:
            logger.warning(f"{filename}: Unknown groupId \"{gid}\" — skipping.")

    odp_categories: list[str] = []
    seen: set[str] = set()

    for cat in resolved_cats:
        if cat in CATEGORY_MAP:
            for odp_cat in CATEGORY_MAP[cat]:
                if odp_cat not in seen:
                    odp_categories.append(odp_cat)
                    seen.add(odp_cat)
        else:
            logger.warning(
                f"{filename}: Unknown category \"{cat}\" — skipping."
            )

    return odp_categories


def build_resources(dataset_id: str, dataset_name: str, layer_url: str) -> list[dict]:
    """Build the standard resource entries for a dataset: Metadata first, then files, then API."""
    item_id, layer_id = dataset_id.rsplit("_", 1)
    # No spatialRefId: Hub serves only the projections it has prepared (issue #813)
    base_download = f"{ARCGIS_DOWNLOAD_URL}{item_id}/{{fmt}}?redirect=true&layers={layer_id}"
    return [
        {
            "name": f"{dataset_name} (Metadata)",
            "url": f"{ARCGIS_HUB_BASE_URL}{dataset_id}/about",
            "format": "HTML",
        },
        {
            "name": f"{dataset_name} (CSV)",
            "url": base_download.format(fmt="csv"),
            "format": "CSV",
        },
        {
            "name": f"{dataset_name} (GeoJSON)",
            # GeoJSON should be WGS 84; without this some layers come in State Plane feet
            "url": base_download.format(fmt="geojson") + "&spatialRefId=4326",
            "format": "GeoJSON",
        },
        {
            "name": f"{dataset_name} (SHP)",
            "url": base_download.format(fmt="shapefile"),
            "format": "SHP",
        },
        {
            # The layer's GeoService URL, as shown on the Hub page under "View API resources"
            "name": f"{dataset_name} (API)",
            "url": layer_url,
            "format": "API",
        },
    ]


def display_name(name: str) -> str:
    """Split run-together names like "ZipCodes" or "BuildingFootprints2015" into words."""
    name = name.replace("_", " ")
    if " " in name:
        return name
    name = re.sub(r"(?<=[a-z])(?=[A-Z0-9])|(?<=[0-9])(?=[A-Za-z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name)
    return name


def build_frontmatter(
    dataset_id: str,
    attrs: dict,
    filename: str,
    logger: logging.Logger,
) -> dict:
    """Construct the full JKAN frontmatter dict from ArcGIS attributes."""
    name = display_name(attrs.get("name", ""))
    if TITLE_PREFIX and "chester" not in name.lower():
        title = f"{TITLE_PREFIX} {name}"
    else:
        title = name

    odp_categories = map_categories(
        attrs.get("categories", []) or [],
        attrs.get("groupIds", []) or [],
        filename,
        logger,
    )

    tags = attrs.get("tags") or []

    return {
        "title": title,
        "organization": "Chester County GIS",
        "notes": item_notes(attrs),
        "area_of_interest": "Chester County, PA",
        "created": epoch_ms_to_date(attrs.get("created")),
        "category": odp_categories,
        "license": DATA_LICENSE,
        "maintainer": "Chester County GIS",
        "maintainer_email": "gis@chesco.org",
        "maintainer_link": "https://chester-county-s-gis-hub-chesco.hub.arcgis.com/",
        "maintainer_phone": None,
        # The date this ODP record changed; main() keeps the old date when nothing else did
        "metadata_modified": date.today(),
        "modified": epoch_ms_to_date(attrs.get("modified") or attrs.get("itemModified")),
        "resources": build_resources(dataset_id, name, attrs["layer_url"]),
        "schema": "philadelphia",
        "source": "Chester County GIS",
        "tags": tags,
        "time_period": None,
        "usage": None,
    }


# ---------------------------------------------------------------------------
# Frontmatter comparison
# ---------------------------------------------------------------------------

def diff_frontmatter(existing: dict, new: dict) -> list[str]:
    """Return a list of field names that differ between existing and new dicts."""
    all_keys = set(existing.keys()) | set(new.keys())
    changed = []
    for key in sorted(all_keys):
        if existing.get(key) != new.get(key):
            changed.append(key)
    return changed


# ---------------------------------------------------------------------------
# File I/O
# ---------------------------------------------------------------------------

def write_md_file(path: Path, fm_dict: dict) -> None:
    """Serialize frontmatter dict to a JKAN markdown file (empty body)."""
    post = frontmatter.Post("", **fm_dict)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(frontmatter.dumps(post))
        fh.write("\n")


def read_md_frontmatter(path: Path) -> dict:
    """Parse and return the frontmatter dict from an existing markdown file."""
    with open(path, "r", encoding="utf-8") as fh:
        post = frontmatter.load(fh)
    return dict(post.metadata)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    # ------------------------------------------------------------------
    # Step 1: Initialize logging
    # ------------------------------------------------------------------
    logger, log_filename = setup_logging(LOG_DIR, LOG_BASE_NAME)
    logger.info("=== Run started ===")
    logger.info(f"Log file: {log_filename}")

    if DRY_RUN:
        logger.warning("DRY RUN ENABLED — no files will be written, updated, or deleted.")

    # ------------------------------------------------------------------
    # Step 2a: Enumerate existing Chester County ODP files
    # ------------------------------------------------------------------
    existing_odp_files = get_existing_odp_files(REPO_PATH, MD_BASE_NAME, logger)
    logger.info(
        f"Found {len(existing_odp_files)} existing ODP files with prefix \"{MD_BASE_NAME}\""
    )

    # ------------------------------------------------------------------
    # Step 2b: Fetch ArcGIS Hub datasets
    # ------------------------------------------------------------------
    arcgis_datasets, complete = fetch_arcgis_datasets(logger)
    if not complete:
        logger.warning("Some catalog items could not be read; no files will be deleted this run.")

    # ------------------------------------------------------------------
    # Step 2c: Apply TEST_MODE truncation
    # ------------------------------------------------------------------
    if TEST_MODE:
        arcgis_datasets = dict(list(arcgis_datasets.items())[:10])
        logger.warning("TEST MODE ENABLED — processing first 10 datasets only.")

    # ------------------------------------------------------------------
    # Step 3: Loop 1 — Add and Update ODP files
    # ------------------------------------------------------------------
    counts = {"added": 0, "updated": 0, "deleted": 0}

    datasets_dir = Path(REPO_PATH) / "_datasets"
    # Every filename in _datasets/ (any publisher), plus those claimed during this run
    taken = {p.stem for p in datasets_dir.glob("*.md")}

    for dataset_id, attrs in arcgis_datasets.items():
        name = attrs.get("name", "")
        slug = slugify(name)

        # Exclusion list
        if slug in EXCLUDED_SLUGS:
            logger.info(f"SKIP {name} (in EXCLUDED_SLUGS)")
            continue

        stem = choose_stem(dataset_id, name, existing_odp_files, taken)
        if stem is None:
            logger.error(f"No free filename for \"{name}\" ({dataset_id}); skipping it.")
            continue
        taken.add(stem)
        filename = f"{stem}.md"

        new_fm = build_frontmatter(dataset_id, attrs, filename, logger)
        target_path = datasets_dir / filename

        if dataset_id not in existing_odp_files:
            # New dataset
            if DRY_RUN:
                logger.warning(f"DRY RUN — would ADD {filename} (no file written)")
            else:
                try:
                    write_md_file(target_path, new_fm)
                    logger.info(f"ADD {filename}")
                except OSError as exc:
                    logger.error(f"Could not write {filename}: {exc}")
                    continue
            counts["added"] += 1
        else:
            # Existing dataset — compare fields
            try:
                existing_fm = read_md_frontmatter(existing_odp_files[dataset_id])
            except OSError as exc:
                logger.error(f"Could not read {filename}: {exc}")
                continue

            if attrs.get("modified") is None and existing_fm.get("modified"):
                new_fm["modified"] = existing_fm["modified"]  # no edit date from the service
            changed_fields = [f for f in diff_frontmatter(existing_fm, new_fm) if f != "metadata_modified"]
            if changed_fields:
                fields_str = ", ".join(changed_fields)
                if DRY_RUN:
                    logger.warning(
                        f"DRY RUN — would UPDATE {filename} "
                        f"(fields: {fields_str}) (no file written)"
                    )
                else:
                    try:
                        write_md_file(target_path, new_fm)
                        logger.info(f"UPDATE {filename} (fields changed: {fields_str})")
                    except OSError as exc:
                        logger.error(f"Could not write {filename}: {exc}")
                        continue
                counts["updated"] += 1
            # else: no changes — silent skip

    # ------------------------------------------------------------------
    # Step 4: Loop 2 — Delete removed datasets
    # ------------------------------------------------------------------
    for dataset_id, path in existing_odp_files.items():
        if TEST_MODE or not complete:
            break  # only a subset was fetched, so absence proves nothing
        if dataset_id not in arcgis_datasets:
            filename = path.name
            if DRY_RUN:
                logger.warning(f"DRY RUN — would DELETE {filename} (no file deleted)")
            else:
                try:
                    path.unlink()
                    logger.info(f"DELETE {filename} (no longer in Chester County catalog)")
                except OSError as exc:
                    logger.error(f"Could not delete {filename}: {exc}")
                    continue
            counts["deleted"] += 1

    # ------------------------------------------------------------------
    # Step 5: Finalize and report
    # ------------------------------------------------------------------
    added = counts["added"]
    updated = counts["updated"]
    deleted = counts["deleted"]
    total_changes = added + updated + deleted

    if DRY_RUN:
        if total_changes:
            logger.info(
                f"DRY RUN complete. Would have added {added}, "
                f"updated {updated}, deleted {deleted} file(s)."
            )
        else:
            logger.info("DRY RUN complete. No changes found.")
    else:
        if total_changes:
            logger.info(
                f"Run complete. Added {added}, updated {updated}, deleted {deleted} file(s)."
            )
        else:
            logger.info("Run complete. No changes found.")


if __name__ == "__main__":
    main()
