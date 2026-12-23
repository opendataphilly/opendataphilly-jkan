"""
odp-portolan-sync.py

Appends cloud-native resources (GeoParquet/Parquet and PMTiles) from the
OpenDataPhilly Portolan catalog on Source Cooperative to the matching
_datasets/<slug>.md files, tagged with a `group` when a dataset has several
collections (years or layers) or a collection is split by year.

- A collection maps to a dataset through its `via` link
  (https://opendataphilly.org/datasets/<slug>/).
- Resources carrying a `portolan:` key are owned by this script and are
  replaced on every run. Other resources are never rewritten; a new resource
  is placed after the last resource already in its group, else at the end.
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
# A year partition starting further ahead than this is a typo in the source data (e.g. 2029 in 2026)
FUTURE_GRACE = datetime.timedelta(days=92)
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


def collection_assets(collection_url, collection, today=None):
    """
    Return [(format, absolute_url, part)] for the current Parquet and PMTiles files.
    part is None, or the partition label ("2026", "No year") of a Hive-partitioned
    collection, whose Parquet assets are keyed "<id>-<value>". Newest part first;
    the tiles go with the newest part because Portolan tiles only the newest year.
    """
    cid = collection["id"]
    today = today or datetime.date.today()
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
                if re.fullmatch(r"\d{4}", value) and datetime.date(int(value), 1, 1) > today + FUTURE_GRACE:
                    print(f"SKIP {cid} year={value}: more than a quarter ahead of {today}")
                    continue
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
    """
    The collection title minus what it shares with the dataset title. When the id carries a
    year, just that year, unless the title adds words to it ("100-year, 2007").
    """
    label = title_label(dataset_title, collection_title)
    m = YEAR_RE.search(collection_id)
    if not m:
        return label
    extra = re.findall(r"[A-Za-z]+", label.replace(m.group(1), ""))
    # shortcut: "a few words" stands in for "adds to the year rather than repeating the dataset name";
    # revisit if a collection title with a long qualifier gets cut back to its year
    return label if m.group(1) in label and 0 < len(extra) <= 3 else m.group(1)


def title_label(dataset_title, collection_title):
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


# Words that say nothing about which group a label belongs to
GROUP_STOPWORDS = {"l", "i", "finance", "of", "each", "the", "a", "an"}


def group_key(label):
    """(year test, words) for a group label. The test is None when the label names no year."""
    text = label.lower()
    if m := re.search(r"\b(\d{4})\s*(?:-|to)\s*(\d{4})\b", text):
        lo, hi = int(m.group(1)), int(m.group(2))
        test, text = (lambda y: lo <= y <= hi), text.replace(m.group(0), " ")
    elif m := re.search(r"\b(?:before|prior\s+to)\s+(\d{4})\b", text):
        y0 = int(m.group(1))
        test, text = (lambda y: y < y0), text.replace(m.group(0), " ")
    elif m := re.search(r"\b(\d{4})\s+and\s+before\b", text):
        y0 = int(m.group(1))
        test, text = (lambda y: y <= y0), text.replace(m.group(0), " ")
    elif m := re.search(r"\b(\d{4})\s+to\s+present\b", text):
        y0 = int(m.group(1))
        test, text = (lambda y: y >= y0), text.replace(m.group(0), " ")
    elif years := {int(y) for y in re.findall(r"\b(1[89]\d\d|20\d\d)\b", text)}:
        test, text = years.__contains__, re.sub(r"\b(1[89]\d\d|20\d\d)\b", " ", text)
    else:
        test = None
    words = {w[:-1] if len(w) > 3 and w.endswith("s") else w for w in re.findall(r"[a-z0-9]+", text)}
    return test, words - GROUP_STOPWORDS


def name_year(name):
    """The one year a resource name is for: "CF Contributions - 2024 (CSV)" -> 2024; ranges and none -> None."""
    text = re.sub(r"\b\d{4}\s*(?:-|to)\s*(?:\d{4}|present)\b", " ", str(name or ""), flags=re.I)
    years = set(re.findall(r"\b(?:1[89]|20)\d\d\b", text))
    return int(years.pop()) if len(years) == 1 else None


def city_name(label, group, fmt, city, title=""):
    """
    Name a yearly file after the City's files on the same topic, so "Finance: All transactions - 2018"
    becomes "CF All Transactions - 2018 (Parquet)". The topic is the file's own group or any group
    sharing the label's words; that year's City file is preferred. None when nothing fits.
    """
    year = name_year(label)
    if not year:
        return None
    lwords = group_key(label)[1]
    pool = [(n, y) for g, n, y in city if g == group or lwords and (gw := group_key(g)[1])
            and (gw <= lwords or lwords <= gw)]
    if not pool:
        return None
    n, y = next(((n, y) for n, y in pool if y == year), pool[0])
    if lwords - group_key(title)[1] - group_key(n)[1]:  # the City name would drop what the file is ("tile index")
        return None
    return re.sub(rf"\b{y}\b", str(year), base_name(n), count=1) + f" ({fmt})"


def base_name(name):
    """A resource name without its trailing "(format)"."""
    return name[:name.rfind("(")].rstrip() if name.endswith(")") and "(" in name else name


def is_data_name(d):
    """A City data file named "<topic> (<its format>)", so its name can lend its topic to a Portolan file."""
    fmt = str(d.get("format") or "")
    return fmt.lower() not in ("", "html", "metadata") and \
        str(d.get("name") or "").strip().lower().endswith(f"({fmt.lower()})")


def related(label, title, names):
    """
    Indexes of City resources on the same topic as a Portolan file that has no City group to join:
    "Findings" -> "CAP Findings (CSV)"; no label -> resources named after the dataset ("<title> (CSV)").
    names holds None for resources that are not the City's.
    """
    if not label:
        return [i for i, n in enumerate(names) if n and base_name(n).lower() == title.lower()]
    lwords = group_key(label)[1]
    return [i for i, n in enumerate(names) if n and lwords and lwords <= group_key(base_name(n))[1]]


def match_group(label, existing):
    found = match_candidates(label, existing)
    return found[0] if len(found) == 1 else None


def match_candidates(label, existing):
    """
    The existing (hand-named) groups a derived Portolan label could belong in; one means a match.
    "2007" -> "Permits 2007", "L&I Code Violations - 2007" -> "Violations 2007",
    "1985" -> "1999 and before", "Finance: Contributions - 2024" -> "Contributions".
    Ambiguous labels ("2011" with "2011 Leaf-On" and "2011 Leaf-Off") get several.
    """
    if label in existing:
        return [label]
    span = lambda t: re.sub(r"(\d{4})\s*(?:-|to)\s*(\d{4})", r"\1-\2", t).lower().strip()
    if same := [g for g in existing if span(g) == span(label)]:  # "2019 to 2023" -> "2019-2023"
        return same
    m = re.search(r"\b(1[89]\d\d|20\d\d)\b", label)
    year = int(m.group(1)) if m else None
    lwords = group_key(label)[1]
    dated, undated = [], []
    for g in existing:
        test, gwords = group_key(g)
        if not (gwords <= lwords or lwords <= gwords):
            continue
        if test is None:
            if lwords:  # a bare year must not land in a topic group such as "Permit Contractors"
                undated.append(g)
        elif year is None or test(year):
            dated.append(g)
    if year is not None and len(dated) > 1:  # overlapping ranges: prefer the one ending that year
        dated = [g for g in dated if re.search(rf"-\s*{year}\b", g)] or dated
    return dated if year is not None and dated else dated + undated


# --- front matter text editing ---------------------------------------------

def yaml_str(s):
    return "'" + str(s).replace("'", "''") + "'"


def split_resources(lines):
    """Return (start, end) line indexes of the resources list body."""
    start = next(i for i, l in enumerate(lines) if l.rstrip("\r\n") == "resources:") + 1
    end = next(i for i in range(start, len(lines)) if TOP_LEVEL_KEY_RE.match(lines[i]))
    return start, end


def split_blocks(body, indent=""):
    """Split resource lines into (lead_lines, [block_lines])."""
    lead, blocks = [], []
    for line in body:
        if line.startswith(indent + "- "):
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


def build_block(nl, fmt, url, name, collection_url, group, indent=""):
    lines = [f"- description: {DESCRIPTIONS[fmt]}", f"  format: {fmt}"]
    if group:
        lines.append(f"  group: {yaml_str(group)}")
    safe_name = yaml_str(name) if re.search(r":\s|^[\W]|#", name) else name
    lines += [f"  name: {safe_name}", f"  portolan: {collection_url}", f"  url: {url}"]
    return [indent + l + nl for l in lines]


def sync_text(text, title, entries, today, prune=False, unmatched=None):
    """
    entries: [(group_or_None, collection_url, [(fmt, url[, part])])] for one dataset.
    Resources of collections not in entries are kept in place unless prune is set.
    A derived group label is replaced by the matching hand-named group already in the file
    (see match_group); labels with no match keep their own group and are appended to unmatched.
    Returns (new_text, stale_collection_urls).
    """
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.splitlines(keepends=True)
    start, end = split_resources(lines)
    # some files indent their list items ("  - name: ..."); match whatever the file uses
    indent = next((m.group(1) for m in map(re.compile(r"^( *)- ").match, lines[start:end]) if m), "")
    lead, blocks = split_blocks(lines[start:end], indent)
    tail_blank = []
    while blocks and blocks[-1] and not blocks[-1][-1].strip():  # keep trailing blank lines last
        tail_blank.insert(0, blocks[-1].pop())

    current = {url for _, url, _ in entries}
    stale = list(dict.fromkeys(
        u for u in (parse_block(b).get("portolan") for b in blocks) if u and u not in current))
    kept = [b for b in blocks if parse_block(b).get("portolan") in (None, *([] if prune else stale))]
    groups = [None if g is None else str(g) for g in (parse_block(b).get("group") for b in kept)]
    existing = list(dict.fromkeys(g for g in groups if g))
    labels = {" - ".join(x for x in (group, *part) if x)
              for group, _, assets in entries for _, _, *part in assets} - {""}
    candidates = {g: match_candidates(g, existing) for g in labels} if existing else {}
    # "100-year" fits "2015 100-Year" and "2007 100-Year"; a sibling "100-year, 2007" settles it
    claimed = {c[0] for c in candidates.values() if len(c) == 1}
    resolved = {}
    for g, c in candidates.items():
        rest = c if len(c) == 1 else [x for x in c if x not in claimed]
        resolved[g] = rest[0] if len(rest) == 1 else None

    # City files named "<topic> - <year> (<format>)" that yearly Portolan files can borrow names from
    city = [(str(d.get("group")), str(d["name"]).strip(), name_year(d["name"])) for d in map(parse_block, kept)
            if not d.get("portolan") and is_data_name(d)]
    city = [c for c in city if c[2]]

    for group, collection_url, assets in entries:
        for fmt, url, *part in assets:
            g = " - ".join(x for x in (group, *part) if x) or None
            name = city_name(g, resolved.get(g), fmt, city, title) if g else None
            name = name or (f"{title} - {g} ({fmt})" if g else f"{title} ({fmt})")
            if g in resolved:
                if resolved[g] is None and unmatched is not None and g not in unmatched:
                    unmatched.append(g)
                g = resolved[g] or g
            at = max((i for i, x in enumerate(groups) if g and x == g), default=len(kept) - 1) + 1
            label = " - ".join(x for x in (group, *part) if x)
            if g not in existing and name_year(label) is None:  # no City group: sit with the City files on its topic
                parsed = [parse_block(b) for b in kept]
                rel = related(label, title, [None if d.get("portolan") else d.get("name") and str(d["name"]) for d in parsed])
                if rel:
                    at = max(rel + [i for i, d in enumerate(parsed) if d.get("portolan") == collection_url]) + 1
                    # borrow the name only from a data file named "<topic> (<its format>)"
                    src = [str(parsed[i]["name"]).strip() for i in rel if is_data_name(parsed[i])]
                    if label and src:
                        name = f"{base_name(src[0])} ({fmt})"
            year = name_year(name)
            if g and year and group_key(g)[0] is None:  # undated group: sit with that year's resources
                dated = [(i, name_year(parse_block(kept[i]).get("name"))) for i, x in enumerate(groups) if x == g]
                spot = [i for i, y in dated if y == year] or [i for i, y in dated if y and y > year]
                older = [i for i, y in dated if y and y < year]
                if spot:
                    at = spot[-1] + 1
                elif older:  # newer than every City year: lead the dated files
                    at = older[0]
            kept[at:at] = [build_block(nl, fmt, url, name, collection_url, g, indent)]
            groups[at:at] = [g]

    for b in kept:  # every block must end with a newline before the next starts
        if not b[-1].endswith(("\n", "\r")):
            b[-1] += nl
    body = lead + [l for b in kept for l in b] + tail_blank
    new_text = "".join(lines[:start] + body + lines[end:])
    if new_text != text:
        new_text = re.sub(r"(?m)^metadata_modified: .*$", f"metadata_modified: {today}", new_text, count=1)
    return new_text, stale


# --- main ------------------------------------------------------------------

def collect(catalog_url, today):
    """Return {slug: [(collection_id, collection_title, collection_url, assets)]}."""
    by_slug = {}
    for url, col in walk_collections(catalog_url):
        assets = collection_assets(url, col, today)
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

    by_slug = collect(args.catalog, datetime.date.fromisoformat(today))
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
        unmatched = []
        new_text, stale = sync_text(text, title, entries, today, prune, unmatched)
        status = "unchanged"
        if new_text != text:
            changed += 1
            status = "would update" if args.dry_run else "updated"
            if not args.dry_run:
                path.write_text(new_text, encoding="utf-8", newline="")
        groups = ", ".join(g for g, _, _ in entries if g)
        print(f"{status}: {slug} ({len(cols)} collection{'s' if len(cols) != 1 else ''}{': ' + groups if groups else ''})")
        if unmatched:
            print(f"    own group, no matching ODP group: {', '.join(unmatched)}")
        for url in stale:
            print(f"    {'PRUNED' if prune else 'KEPT, no longer in catalog'}: {url}")
        if stale and not prune:
            print(f"    to remove these, rerun with --prune {slug}")
    print(f"{len(by_slug)} datasets, {sum(len(c) for c in by_slug.values())} collections, {changed} files {'to change' if args.dry_run else 'changed'}")
    for slug in sorted(set(args.prune) - set(by_slug)):
        print(f"--prune {slug}: no such dataset with Portolan resources")


if __name__ == "__main__":
    sys.exit(main())
