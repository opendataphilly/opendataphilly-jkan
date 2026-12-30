import os
import re
import logging
import datetime
import frontmatter
import requests
import isodate

# ---------------------------------------------------------------------------
# Configuration constants — edit these to match your local environment
# ---------------------------------------------------------------------------

# Repo root and log directory, relative to this script (import/ lives in the repo root)
REPO_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")

# Base name used to construct log filenames
LOG_BASE_NAME = "odp-phl-modified"

# ArcGIS Hub API base URL for dataset metadata
ARCGIS_API_BASE_URL = "https://hub.arcgis.com/api/v3/datasets"

# Resource URL domains that indicate an ArcGIS-hosted dataset
ARCGIS_SOURCE_DOMAINS = [
    "data-phl.opendata.arcgis.com",
    "hub.arcgis.com",
    "opendata.arcgis.com",
]

# Only datasets published by these ArcGIS organizations (Hub "orgId") are updated
ALLOWED_ORG_IDS = {
    "fLeGjb7u4uXqeF9q": "City of Philadelphia",
    "9U43PSoL47wawX5S": "SEPTA Web Mapping Portal",
}

# When True, only the first 10 datasets are processed (for testing)
TEST_MODE = False

# When True, log the proposed change for each dataset but do not write any files
DRY_RUN = False

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------

# Custom log level for UPDATE messages (between INFO and WARNING)
UPDATE_LEVEL = 25
logging.addLevelName(UPDATE_LEVEL, "UPDATE")


def log_update(self, message, *args, **kwargs):
    if self.isEnabledFor(UPDATE_LEVEL):
        self._log(UPDATE_LEVEL, message, args, **kwargs)


logging.Logger.update = log_update

SKIP_LEVEL = 21
logging.addLevelName(SKIP_LEVEL, "SKIP")


def log_skip(self, message, *args, **kwargs):
    if self.isEnabledFor(SKIP_LEVEL):
        self._log(SKIP_LEVEL, message, args, **kwargs)


logging.Logger.skip = log_skip


def setup_logging():
    now = datetime.datetime.now(datetime.timezone.utc)
    timestamp = now.strftime("%Y-%m-%d-%H%M%S")
    log_filename = f"{LOG_BASE_NAME}-{timestamp}.log"
    log_path = os.path.join(LOG_DIR, log_filename)

    os.makedirs(LOG_DIR, exist_ok=True)

    formatter = logging.Formatter(
        fmt="[%(asctime)s UTC] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    formatter.converter = lambda *args: datetime.datetime.now(
        datetime.timezone.utc
    ).timetuple()

    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger = logging.getLogger("odp_modified")
    logger.setLevel(logging.DEBUG)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.info("=== Run started ===")
    logger.info(f"Log file: {log_filename}")

    return logger


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

_REPEATING_INTERVAL_RE = re.compile(r"^R\d*/P.*")


def is_repeating_interval(value):
    """Return True if the value looks like an ISO 8601 repeating interval."""
    s = str(value).strip()
    return bool(_REPEATING_INTERVAL_RE.match(s))


def find_arcgis_resource_url(resources):
    """Return the URL of the first resource whose URL contains an ArcGIS domain."""
    for resource in resources or []:
        url = resource.get("url", "") or ""
        for domain in ARCGIS_SOURCE_DOMAINS:
            if domain in url:
                return url
    return None


_DATASET_ID_RE = re.compile(r"/(?:datasets|maps)/([0-9a-fA-F]+(?:_\d+)?)")


def extract_dataset_id(url):
    """Extract and return the ArcGIS dataset ID (including layer suffix if present) from a URL."""
    match = _DATASET_ID_RE.search(url)
    if not match:
        return None
    return match.group(1)


def ms_to_date(ms_timestamp):
    return datetime.datetime.fromtimestamp(ms_timestamp / 1000, tz=datetime.timezone.utc).date()


def fetch_arcgis_modified(dataset_id):
    """
    Look up when the data behind a Hub dataset was last edited.
    Returns a dict with org_id, org_name, layer_url, date (datetime.date or None)
    and source (where the date came from). Raises on Hub API failure.

    Hub's own "modified" is sometimes a metadata revision date, not a data edit,
    so prefer the feature layer's editingInfo.dataLastEditDate and only fall back
    to Hub "modified" when Hub says it came from a layer edit.
    """
    response = requests.get(f"{ARCGIS_API_BASE_URL}/{dataset_id}", timeout=30)
    response.raise_for_status()
    attrs = response.json()["data"]["attributes"]
    result = {
        "org_id": attrs.get("orgId"),
        "org_name": attrs.get("orgName"),
        "layer_url": attrs.get("url"),
        "date": None,
        "source": None,
    }

    layer_url = result["layer_url"]
    if layer_url and re.search(r"/(Feature|Map)Server/\d+$", layer_url):
        try:
            layer = requests.get(layer_url, params={"f": "json"}, timeout=30).json()
            ms = (layer.get("editingInfo") or {}).get("dataLastEditDate")
            if ms:
                result["date"], result["source"] = ms_to_date(ms), "layer dataLastEditDate"
        except (requests.RequestException, ValueError):
            pass  # fall back to Hub below

    if result["date"] is None and attrs.get("modifiedProvenance") == "layer.editingInfo.lastEditDate":
        result["date"], result["source"] = ms_to_date(attrs["modified"]), "Hub modified (layer edit)"

    return result


def parse_existing_date(value):
    """
    Parse an existing modified date string as YYYY-MM-DD.
    Returns a datetime.date or raises ValueError.
    """
    s = str(value).strip()
    return datetime.date.fromisoformat(s)


# [ \t]* not \s*: \s would match the newline after a bare "modified:" and eat the next field
_MODIFIED_LINE_RE = re.compile(r"^modified:[ \t]*.*$", re.MULTILINE)


def write_modified_field(filepath, new_date_str):
    """
    Replace the value of the `modified:` line in the YAML front matter without
    re-serializing any other part of the file. Refuses to write if the result
    doesn't parse or any other field would change.
    """
    with open(filepath, "r", encoding="utf-8") as fh:
        raw = fh.read()

    # Locate the front matter block (between the first two "---" lines)
    if not raw.startswith("---"):
        raise ValueError("File does not start with YAML front matter delimiter")
    end_fm = raw.index("\n---", 3) + 1
    front_matter = raw[3:end_fm]
    rest = raw[end_fm:]

    if _MODIFIED_LINE_RE.search(front_matter):
        new_front_matter = _MODIFIED_LINE_RE.sub(f"modified: {new_date_str}", front_matter)
    else:
        # Field is absent — append it before the closing delimiter
        new_front_matter = front_matter.rstrip("\n") + f"\nmodified: {new_date_str}\n"

    new_raw = "---" + new_front_matter + rest
    before = frontmatter.loads(raw).metadata
    after = frontmatter.loads(new_raw).metadata
    before["modified"] = after.get("modified")
    if str(after.get("modified")) != new_date_str or after != before:
        raise ValueError("rewritten front matter failed validation; file left unchanged")

    with open(filepath, "w", encoding="utf-8") as fh:
        fh.write(new_raw)


# ---------------------------------------------------------------------------
# Core processing
# ---------------------------------------------------------------------------

def process_dataset(filepath, logger):
    """
    Process a single dataset markdown file.
    Returns one of: "updated", "skipped", "error", "unchanged"
    """
    filename = os.path.basename(filepath)

    # 3a. Parse front matter
    try:
        post = frontmatter.load(filepath)
    except Exception as exc:
        logger.error(f"{filename}: failed to parse front matter — {exc}")
        return "error"

    # 3b. Check modified field for repeating interval
    modified_value = post.get("modified", None)
    if modified_value is not None and is_repeating_interval(modified_value):
        logger.skip(f"{filename}: modified field is a repeating interval ({modified_value}), ignoring.")
        return "skipped"

    # 3c. Identify ArcGIS Online resources
    resources = post.get("resources", [])
    arcgis_url = find_arcgis_resource_url(resources)
    if arcgis_url is None:
        logger.skip(f"{filename}: no ArcGIS Online resources found.")
        return "skipped"

    # 3d. Extract dataset ID
    dataset_id = extract_dataset_id(arcgis_url)
    if dataset_id is None:
        logger.error(f"{filename}: could not extract ArcGIS dataset ID from URL {arcgis_url}.")
        return "error"

    # 3e. Fetch ArcGIS metadata
    try:
        info = fetch_arcgis_modified(dataset_id)
    except Exception as exc:
        logger.error(f"{filename}: ArcGIS API request failed for dataset {dataset_id} — {exc}")
        return "error"

    publisher = f"{info['org_name']} ({info['org_id']})"
    if info["org_id"] not in ALLOWED_ORG_IDS:
        logger.skip(f"{filename}: publisher {publisher} not in ALLOWED_ORG_IDS.")
        return "skipped"
    if info["date"] is None:
        logger.skip(f"{filename}: no data-edit date for {info['layer_url']}; Hub date may be metadata only.")
        return "skipped"
    arcgis_date = info["date"]

    # 3g. Compare and update
    if not modified_value:
        new_date = arcgis_date.isoformat()
        logger.log(UPDATE_LEVEL, f"{filename}: modified was empty, set to {new_date}.")
    else:
        try:
            existing_date = parse_existing_date(modified_value)
        except (ValueError, TypeError):
            logger.error(f"{filename}: could not parse modified value '{modified_value}' as a date.")
            return "error"

        if arcgis_date > existing_date:
            new_date = arcgis_date.isoformat()
            logger.log(UPDATE_LEVEL, f"{filename}: modified updated from {existing_date} to {new_date}.")
        elif existing_date.isoformat() != str(modified_value).strip():
            # Same or older date but non-normalized format — normalize
            new_date = existing_date.isoformat()
        else:
            return "unchanged"

    logger.info(
        f"{filename}: publisher={publisher} layer={info['layer_url']} "
        f"current={modified_value} proposed={new_date} source={info['source']}"
    )
    if DRY_RUN:
        return "updated"

    # Write only the modified: line in place, leaving all other content untouched
    try:
        write_modified_field(filepath, new_date)
    except Exception as exc:
        logger.error(f"{filename}: failed to write updated file — {exc}")
        return "error"

    return "updated"


def main():
    logger = setup_logging()
    if DRY_RUN:
        logger.warning("DRY RUN ENABLED — no files will be written.")

    datasets_dir = os.path.join(REPO_PATH, "_datasets")
    all_files = sorted(
        os.path.join(datasets_dir, f)
        for f in os.listdir(datasets_dir)
        if f.endswith(".md")
    )

    if TEST_MODE:
        logger.warning("TEST MODE ENABLED — processing first 10 datasets only.")
        all_files = all_files[:10]

    logger.info(f"{len(all_files)} dataset files found.")

    updated = 0
    skipped = 0
    errors = 0

    for filepath in all_files:
        result = process_dataset(filepath, logger)
        if result == "updated":
            updated += 1
        elif result == "skipped":
            skipped += 1
        elif result == "error":
            errors += 1
        # "unchanged" counts toward neither updated nor skipped

    verb = "would be updated (DRY RUN)" if DRY_RUN else "updated"
    logger.info(f"Run complete. {updated} dataset(s) {verb}, {skipped} skipped, {errors} errors.")


if __name__ == "__main__":
    main()
