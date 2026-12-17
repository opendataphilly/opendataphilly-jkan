# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml", "tomli-w"]
# ///
"""Keep the dataset schema in step with the files it depends on.

    uv run scripts/python/sync_dataset_schema.py          # rewrite both files
    uv run scripts/python/sync_dataset_schema.py --check  # CI: exit 1 if stale

1. Copies the allowed values for organization, category, license and
   area_of_interest into _data/schemas/dataset.schema.json from
   _organizations/*.md (title), _dataset_categories/*.md (name),
   _data/licenses.yml and _data/spatial_coverage.yml (items[].name).
   The resource `format` list has no source file: edit it in the JSON by hand.
2. Copies the whole schema into .gitsheets/datasets.toml, because gitsheets
   2.16 needs the schema inline in the sheet config (a `$ref` to a file does
   not resolve).
"""
import json
import pathlib
import sys

import tomli_w
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "_data/schemas/dataset.schema.json"
SHEET = ROOT / ".gitsheets/datasets.toml"
SHEET_HEADER = """\
# The dataset catalog as a gitsheets sheet. See docs/datasets.md.
# GENERATED from _data/schemas/dataset.schema.json by
# scripts/python/sync_dataset_schema.py: edit the JSON, then run the script.
"""
SHEET_CONFIG = {
    "root": "_datasets",
    "path": "${{ slug }}",
    "format": {"type": "markdown", "body": "body"},
}


def front_matter(path, key):
    return yaml.safe_load(path.read_text().split("---")[1])[key]


def items(path):
    return [item["name"] for item in yaml.safe_load(path.read_text())["items"]]


def sorted_values(values):
    return sorted(set(values), key=str.casefold)


schema = json.loads(SCHEMA.read_text())
props = schema["properties"]
props["organization"]["enum"] = sorted_values(
    front_matter(p, "title") for p in ROOT.glob("_organizations/*.md"))
props["category"]["items"]["enum"] = sorted_values(
    front_matter(p, "name") for p in ROOT.glob("_dataset_categories/*.md"))
props["license"]["enum"] = items(ROOT / "_data/licenses.yml")
props["area_of_interest"]["enum"] = items(ROOT / "_data/spatial_coverage.yml")

outputs = {
    SCHEMA: json.dumps(schema, indent=2, ensure_ascii=False) + "\n",
    SHEET: SHEET_HEADER + "\n" + tomli_w.dumps(
        {"gitsheet": {**SHEET_CONFIG, "schema": schema}}),
}
for path, text in outputs.items():
    if "--check" not in sys.argv:
        path.write_text(text)
    elif not path.exists() or path.read_text() != text:
        sys.exit(f"{path.relative_to(ROOT)} is out of date: run "
                 "`uv run scripts/python/sync_dataset_schema.py` and commit")
