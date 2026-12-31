"""
county_import_common.py

Helpers shared by the county importers (import-chester-county.py,
import-montgomery-county.py): logging, HTTP with retry, ArcGIS JSON, dataset notes
and names, and reading and writing JKAN dataset files.
"""

import html
import logging
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import frontmatter
import requests

# Repo root and log directory (import/ lives in the repo root)
REPO_PATH = str(Path(__file__).resolve().parent.parent)
LOG_DIR = str(Path(__file__).resolve().parent / "logs")


def setup_logging(log_dir: str, log_base_name: str) -> tuple[logging.Logger, str]:
    """Create a new timestamped log file and return the configured logger and filename."""
    log_dir_path = Path(log_dir)
    log_dir_path.mkdir(parents=True, exist_ok=True)

    now_utc = datetime.now(tz=timezone.utc)
    log_filename = f"{log_base_name}-{now_utc.strftime('%Y-%m-%d-%H%M%S')}.log"
    log_path = log_dir_path / log_filename

    logger = logging.getLogger(log_base_name)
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


def fetch_json(url: str, logger: logging.Logger) -> dict:
    """Fetch JSON, treating an ArcGIS {"error": ...} body (sent with HTTP 200) as a failure."""
    body = fetch_with_retry(url, logger).json()
    if isinstance(body, dict) and "error" in body:
        raise requests.RequestException(f"ArcGIS error {body['error']}: {url}")
    return body


def epoch_ms_to_date(epoch_ms) -> str | None:
    """Convert Unix epoch milliseconds (int) to a YYYY-MM-DD string, or None."""
    if epoch_ms is None:
        return None
    try:
        return datetime.fromtimestamp(int(epoch_ms) / 1000, tz=timezone.utc).strftime("%Y-%m-%d")
    except (TypeError, ValueError, OSError):
        return None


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


def clean_notes(text: str | None) -> str | None:
    """Drop the inline styles and spans that descriptions pasted from Word carry."""
    if not text:
        return text
    text = re.sub(r"</?span[^>]*>", "", text, flags=re.I)
    text = re.sub(r"""\s+style=("[^"]*"|'[^']*')""", "", text, flags=re.I)
    # Leading and trailing breaks, non-breaking spaces and empty paragraphs show as blank lines
    blank = r"(?:\s|&nbsp;|<br\s*/?>|<p>(?:\s|&nbsp;|<br\s*/?>)*</p>)+"
    return re.sub(rf"^{blank}|{blank}$", "", text, flags=re.I)


def display_name(name: str) -> str:
    """Split run-together names like "ZipCodes" or "BuildingFootprints2015" into words."""
    name = name.replace("_", " ")
    if " " in name:
        return name
    name = re.sub(r"(?<=[a-z])(?=[A-Z0-9])|(?<=[0-9])(?=[A-Za-z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name)
    return name


def diff_frontmatter(existing: dict, new: dict) -> list[str]:
    """Return a list of field names that differ between existing and new dicts."""
    all_keys = set(existing.keys()) | set(new.keys())
    changed = []
    for key in sorted(all_keys):
        if existing.get(key) != new.get(key):
            changed.append(key)
    return changed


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
