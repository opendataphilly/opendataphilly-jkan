"""
odp-portolan-sync.py

Appends cloud-native resources (GeoParquet/Parquet and PMTiles) from the
OpenDataPhilly Portolan catalog on Source Cooperative to the matching
_datasets/<slug>.md files, and tags resources with a `group` when a dataset
has several collections (years or layers).

- A collection maps to a dataset through its `via` link
  (https://opendataphilly.org/datasets/<slug>/).
- Resources carrying a `portolan:` key are owned by this script and are
  replaced on every run. Other resources are never rewritten, except that a
  missing `group:` line is added when the resource name matches a group label.
- A collection that is no longer in the catalog is kept and reported, because
  Portolan copies can be the only archive of data the source has removed.
  Remove its resources with `--prune <slug>`.
- Files are edited as text so comments, blank-line separators and quoting in
  hand-maintained front matter survive.

Usage:
    python import/odp-portolan-sync.py [--dry-run] [--catalog URL] [--today YYYY-MM-DD]
                                       [--prune SLUG ...]

Requires PyYAML.
"""

import argparse
import datetime
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

CATALOG_URL = "https://data.source.coop/opendataphilly/odp-portolan/catalog.json"
REPO_ROOT = Path(__file__).resolve().parent.parent
ODP_DATASET_RE = re.compile(r"opendataphilly\.org/datasets/([^/?#]+)")
YEAR_RE = re.compile(r"_((?:18|19|20)\d{2})$")
TOP_LEVEL_KEY_RE = re.compile(r"^[A-Za-z_]+:")
SYNONYMS = {"area": "polygon"}  # Portolan says "areas", City resources say "Polygons"
DESCRIPTIONS = {
    "GeoParquet": "Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative",
    "Parquet": "Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative",
    "PMTiles": "Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative",
}


# --- catalog ---------------------------------------------------------------

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "odp-portolan-sync"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def walk_collections(url):
    """Yield (collection_url, collection) for every STAC collection under a catalog."""
    node = fetch_json(url)
    for link in node.get("links", []):
        if link.get("rel") != "child":
            continue
        child = urllib.parse.urljoin(url, link["href"])
        if child.endswith("collection.json"):
            yield child, fetch_json(child)
        else:
            yield from walk_collections(child)


def odp_slugs(collection):
    return [m.group(1) for l in collection.get("links", []) if l.get("rel") == "via"
            for m in [ODP_DATASET_RE.search(l.get("href", ""))] if m]


def collection_assets(collection_url, collection):
    """
    Return [(format, absolute_url, part)] for the current Parquet and PMTiles files.
    part is None, or the partition label ("2026", "No year") of a Hive-partitioned
    collection, whose Parquet assets are keyed "<id>-<value>". Newest part first;
    the tiles go with the newest part because Portolan tiles only the newest year.
    """
    cid = collection["id"]
    fmt = "GeoParquet" if collection.get("geoparquet:geometry_type") or \
        collection.get("table:primary_geometry") else "Parquet"
    parquet, parts, tiles = [], [], []
    for key, asset in collection.get("assets", {}).items():
        href = urllib.parse.urljoin(collection_url, asset.get("href", ""))
        if asset.get("type") == "application/vnd.apache.parquet":
            if key == cid:
                parquet.append((fmt, href, None))
            elif key.startswith(cid + "-"):
                value = key[len(cid) + 1:]
                parts.append((fmt, href, "No year" if value == "__HIVE_DEFAULT_PARTITION__" else value))
        elif asset.get("type") == "application/vnd.pmtiles":
            tiles.append(("PMTiles", href, None))
    parts.sort(key=lambda a: (a[2] != "No year", a[2]), reverse=True)  # newest first, "No year" last
    if parts:
        tiles = [(f, u, parts[0][2]) for f, u, _ in tiles]
        return parts[:1] + tiles + parts[1:]
    return parquet + tiles


# --- group labels ----------------------------------------------------------

def derive_label(dataset_title, collection_id, collection_title):
    """Year from the id, else the collection title minus what it shares with the dataset title."""
    m = YEAR_RE.search(collection_id)
    if m:
        return m.group(1)
    label = collection_title.strip()
    if label.lower().startswith(dataset_title.lower()):
        label = label[len(dataset_title):]
    else:  # drop shared leading words, e.g. "SEPTA"
        dw, lw = dataset_title.split(), label.split()
        i = 0
        while i < min(len(dw), len(lw)) - 1 and dw[i].lower().strip(",") == lw[i].lower():
            i += 1
        label = " ".join(lw[i:])
    label = re.sub(r"^[\s\-–—:]+", "", label).strip()
    label = re.sub(r"^\((.*)\)$", r"\1", label).strip()
    label = re.sub(r"^by\s+", "", label, flags=re.I)
    return label[:1].upper() + label[1:]


def tokens(text):
    words = re.findall(r"[a-z0-9]+", text.lower().replace("-", " "))
    out = set()
    for w in words:
        w = w[:-1] if len(w) > 3 and w.endswith("s") else w
        out.add(SYNONYMS.get(w, w))
    return out


def match_group(resource_name, labels):
    """Return the single label whose words all appear in the resource name, else None."""
    name_tokens = tokens(resource_name)
    hits = [l for l in labels if tokens(l) <= name_tokens]
    if len(hits) > 1:  # prefer the most specific label if it is strictly longest
        hits.sort(key=lambda l: len(tokens(l)), reverse=True)
        if len(tokens(hits[0])) == len(tokens(hits[1])):
            return None
        hits = hits[:1]
    return hits[0] if hits else None


# --- front matter text editing ---------------------------------------------

def yaml_str(s):
    return "'" + str(s).replace("'", "''") + "'"


def split_resources(lines):
    """Return (start, end) line indexes of the resources list body."""
    start = next(i for i, l in enumerate(lines) if l.rstrip("\r\n") == "resources:") + 1
    end = next(i for i in range(start, len(lines)) if TOP_LEVEL_KEY_RE.match(lines[i]))
    return start, end


def split_blocks(body):
    """Split resource lines into (lead_lines, [block_lines])."""
    lead, blocks = [], []
    for line in body:
        if line.startswith("- "):
            blocks.append([line])
        elif blocks:
            blocks[-1].append(line)
        else:
            lead.append(line)
    for prev, nxt in zip(blocks, blocks[1:]):  # blank separators lead the next block
        while len(prev) > 1 and not prev[-1].strip():
            nxt.insert(0, prev.pop())
    return lead, blocks


def parse_block(block):
    try:
        data = yaml.safe_load("".join(block))
        return data[0] if isinstance(data, list) and data and isinstance(data[0], dict) else {}
    except yaml.YAMLError:
        return {}


def build_block(nl, fmt, url, name, collection_url, group):
    lines = [f"- description: {DESCRIPTIONS[fmt]}", f"  format: {fmt}"]
    if group:
        lines.append(f"  group: {yaml_str(group)}")
    safe_name = yaml_str(name) if re.search(r":\s|^[\W]|#", name) else name
    lines += [f"  name: {safe_name}", f"  portolan: {collection_url}", f"  url: {url}"]
    return [l + nl for l in lines]


def sync_text(text, title, entries, today, prune=False):
    """
    entries: [(group_or_None, collection_url, [(fmt, url[, part])])] for one dataset.
    Resources of collections not in entries are kept in place unless prune is set.
    Returns (new_text, unmatched_resource_names, stale_collection_urls).
    """
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.splitlines(keepends=True)
    start, end = split_resources(lines)
    lead, blocks = split_blocks(lines[start:end])
    tail_blank = []
    while blocks and blocks[-1] and not blocks[-1][-1].strip():  # keep trailing blank lines last
        tail_blank.insert(0, blocks[-1].pop())

    current = {url for _, url, _ in entries}
    stale = list(dict.fromkeys(
        u for u in (parse_block(b).get("portolan") for b in blocks) if u and u not in current))
    kept = [b for b in blocks if parse_block(b).get("portolan") in (None, *([] if prune else stale))]
    labels = [g for g, _, _ in entries if g]
    unmatched = []
    groups = []
    for b in kept:
        data = parse_block(b)
        g = data.get("group")
        if g is None and labels and not data.get("portolan"):
            g = match_group(str(data.get("name", "")), labels)
            if g:
                i = next((i for i, l in enumerate(b) if l.startswith("  name:")), 1)
                b.insert(i, f"  group: {yaml_str(g)}{nl}")
            else:
                unmatched.append(str(data.get("name", "")).strip())
        groups.append(None if g is None else str(g))

    for group, collection_url, assets in entries:
        new = []
        for fmt, url, *part in assets:
            g = " - ".join(x for x in (group, *part) if x) or None
            name = f"{title} - {g} ({fmt})" if g else f"{title} ({fmt})"
            at = max((i for i, x in enumerate(groups) if g and x == g), default=len(kept) - 1) + 1
            kept[at:at] = [build_block(nl, fmt, url, name, collection_url, g)]
            groups[at:at] = [g]

    for b in kept:  # every block must end with a newline before the next starts
        if not b[-1].endswith(("\n", "\r")):
            b[-1] += nl
    body = lead + [l for b in kept for l in b] + tail_blank
    new_text = "".join(lines[:start] + body + lines[end:])
    if new_text != text:
        new_text = re.sub(r"(?m)^metadata_modified: .*$", f"metadata_modified: {today}", new_text, count=1)
    return new_text, unmatched, stale


# --- main ------------------------------------------------------------------

def collect(catalog_url):
    """Return {slug: [(collection_id, collection_title, collection_url, assets)]}."""
    by_slug = {}
    for url, col in walk_collections(catalog_url):
        assets = collection_assets(url, col)
        slugs = odp_slugs(col)
        if not slugs or not assets:
            print(f"SKIP {col.get('id')}: {'no ODP via link' if not slugs else 'no Parquet/PMTiles asset'}")
            continue
        for slug in slugs:
            by_slug.setdefault(slug, []).append((col["id"], col.get("title", col["id"]), url, assets))
    return by_slug


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--catalog", default=CATALOG_URL)
    ap.add_argument("--dry-run", action="store_true", help="report changes without writing files")
    ap.add_argument("--today", default=datetime.date.today().isoformat(),
                    help="metadata_modified date (YYYY-MM-DD); pass the local date when running in a UTC container")
    ap.add_argument("--prune", action="append", default=[], metavar="SLUG",
                    help="remove resources of collections no longer in the catalog from this dataset (repeatable)")
    args = ap.parse_args()
    today = args.today

    by_slug = collect(args.catalog)
    # Datasets whose collections have all left the catalog still need visiting, to report or prune them
    for path in (REPO_ROOT / "_datasets").glob("*.md"):
        if path.stem not in by_slug and re.search(r"(?m)^  portolan: ", path.read_text(encoding="utf-8")):
            by_slug[path.stem] = []
    changed = 0
    for slug, cols in sorted(by_slug.items()):
        path = REPO_ROOT / "_datasets" / f"{slug}.md"
        if not path.exists():
            print(f"MISSING _datasets/{slug}.md ({', '.join(c[0] for c in cols)})")
            continue
        text = path.read_text(encoding="utf-8")
        title = str(yaml.safe_load(text.split("---")[1]).get("title", slug)).strip()
        entries = [(derive_label(title, cid, ctitle) if len(cols) > 1 else None, url, assets)
                   for cid, ctitle, url, assets in cols]
        prune = slug in args.prune
        new_text, unmatched, stale = sync_text(text, title, entries, today, prune)
        status = "unchanged"
        if new_text != text:
            changed += 1
            status = "would update" if args.dry_run else "updated"
            if not args.dry_run:
                path.write_text(new_text, encoding="utf-8", newline="")
        groups = ", ".join(g for g, _, _ in entries if g)
        print(f"{status}: {slug} ({len(cols)} collection{'s' if len(cols) != 1 else ''}{': ' + groups if groups else ''})")
        for url in stale:
            print(f"    {'PRUNED' if prune else 'KEPT, no longer in catalog'}: {url}")
        if stale and not prune:
            print(f"    to remove these, rerun with --prune {slug}")
        for name in unmatched:
            print(f"    no group for resource: {name}")
    print(f"{len(by_slug)} datasets, {sum(len(c) for c in by_slug.values())} collections, {changed} files {'to change' if args.dry_run else 'changed'}")
    for slug in sorted(set(args.prune) - set(by_slug)):
        print(f"--prune {slug}: no such dataset with Portolan resources")


if __name__ == "__main__":
    sys.exit(main())
