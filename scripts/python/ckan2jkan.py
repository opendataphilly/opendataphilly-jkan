#!/usr/bin/env python3
"""Convert CKAN dataset metadata in JSON into JKAN frontmatter."""

import argparse
import json
import logging
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


LOGGER = logging.getLogger("ckan2jkan")


@dataclass
class ResourceInfo:
    name: str | None = None
    url: str | None = None
    format: str | None = None


def slugify(value: str, allow_unicode: bool = False) -> str:
    """Convert to ASCII if allowed; otherwise strip non-alphanumerics.

    Spaces and repeated dashes become single dashes.
    Leading/trailing whitespace/dashes/underscores are stripped.
    """
    value = str(value)
    if allow_unicode:
        value = unicodedata.normalize("NFKC", value)
    else:
        value = (
            unicodedata.normalize("NFKD", value)
            .encode("ascii", "ignore")
            .decode("ascii")
        )
    value = re.sub(r"[^\w\s-]", "", value.lower())
    value = re.sub(r"[-\s]+", "-", value).strip("-_")
    return value


def make_resource(ckan_resource: dict[str, Any]) -> ResourceInfo:
    """Convert a CKAN resource metadata dict into a ResourceInfo dataclass."""
    return ResourceInfo(
        name=ckan_resource.get("name"),
        url=ckan_resource.get("url"),
        format=ckan_resource.get("format"),
    )


def make_dataset_frontmatter(ckan_ds: dict[str, Any]) -> dict[str, Any]:
    """Formats a CKAN dataset metadata dict into JKAN frontmatter.

    Returns a dict ready for yaml.dump; title must be present or will throw.
    """
    data = ckan_ds.get("result", ckan_ds)
    extras = {}
    if data.get("extras"):
        extras = {
            extra.get("key", ""): extra.get("value", "")
            for extra in data["extras"]
        }

    return {
        "area_of_interest": extras.get("Area of Interest"),
        "maintainer_link": extras.get("Maintainer Link"),
        "maintainer_phone": extras.get("Maintainer Phone"),
        "opendataphilly_rating": extras.get("OpenDataPhilly Rating"),
        "time_period": extras.get("Time Period"),
        "category": [group.get("title") for group in data.get("groups", [])],
        "created": data.get("metadata_created"),
        "license": data.get("license_title"),
        "maintainer": data.get("maintainer"),
        "maintainer_email": data.get("maintainer_email"),
        "notes": data.get("notes"),
        "source": data.get("url"),
        "organization": data.get("organization", {}).get("title", None),
        "resources": [make_resource(r) for r in data.get("resources", [])],
        "schema": "philadelphia",
        "tags": [tag.get("display_name") for tag in data.get("tags", [])],
        "title": data["title"],  # title is required by write_yaml; throw if it's missing
    }


def make_organization_frontmatter(ckan_ds: dict[str, Any]) -> dict[str, Any]:
    """Formats a CKAN organization metadata dict into JKAN frontmatter."""
    data = ckan_ds.get("result", ckan_ds)
    org = data.get("organization", {})
    return {
        "description": org.get("description", None),
        "logo": org.get("logo"),
        "schema": "default",
        "tags": [tag.get("display_name") for tag in data.get("tags", [])],
        "title": org.get("title", None),
    }


def write_frontmatter(metadata: dict[str, Any], output_path: Path) -> None:
    """Write YAML frontmatter to a markdown file.

    Empty body; frontmatter only.
    """
    filename = slugify(metadata.get("name", metadata["title"]), allow_unicode=True) + ".md"
    with open(output_path / filename, "w", encoding="utf-8") as outfile:
        outfile.write("---\n")
        outfile.write(yaml.dump(metadata))
        outfile.write("---\n")


def main(argv: list[str] | None = None) -> int:
    """Entry point: convert CKAN dataset JSON into JKAN frontmatter files.

    Returns exit code: 0 on success, 1 on error.
    """
    ap = argparse.ArgumentParser(
        description="Convert CKAN dataset metadata in JSON into JKAN frontmatter"
    )
    ap.add_argument(
        "--input_file",
        help="Path to a dump of CKAN datasets, in JSON format",
        default="working_files/odp_datasets.json",
    )
    args = ap.parse_args(argv)

    # Setup logging once at entry point
    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        stream=sys.stderr,
    )

    # Create output directories if needed
    working_dir = Path(args.input_file).parent
    for d in [working_dir, working_dir / "_datasets", working_dir / "_organizations", working_dir / "img"]:
        d.mkdir(parents=True, exist_ok=True)

    # Open input
    try:
        with open(args.input_file, encoding="utf-8") as f:
            dataset_json_array = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        LOGGER.error("Could not read input file %s: %s", args.input_file, exc)
        return 1

    # Process each dataset
    for dataset_json in dataset_json_array:
        if dataset_json.get("result", {}).get("type") != "dataset":
            continue

        try:
            dataset_frontmatter = make_dataset_frontmatter(dataset_json)
            organization_frontmatter = make_organization_frontmatter(dataset_json)

            # Write dataset frontmatter
            write_frontmatter(dataset_frontmatter, working_dir / "_datasets")

            # Write organization frontmatter
            write_frontmatter(organization_frontmatter, working_dir / "_organizations")

        except KeyError as exc:
            LOGGER.warning("Skipping dataset missing required field %s", exc)
            continue

    LOGGER.info("Done! Look in the import README to see what to do with these files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
