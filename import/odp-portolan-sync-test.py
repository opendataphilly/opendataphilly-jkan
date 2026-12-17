"""Self-check for odp-portolan-sync.py. Run: python -B import/odp-portolan-sync-test.py"""

import importlib.util
from pathlib import Path

import yaml

spec = importlib.util.spec_from_file_location("sync", Path(__file__).with_name("odp-portolan-sync.py"))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)

# group labels
assert sync.derive_label("Census Tracts", "census_tracts_2010", "Census Tracts (2010)") == "2010"
assert sync.derive_label("Real Estate Tax Balances", "real_estate_tax_balances_zip_code",
                         "Real Estate Tax Balances by ZIP Code") == "ZIP Code"
assert sync.derive_label("SEPTA Routes, Stops, and Locations", "septa_highspeed_lines",
                         "SEPTA High-Speed Lines") == "High-Speed Lines"
assert sync.derive_label("Historic Streams", "historic_streams_arc", "Historic Streams (lines)") == "Lines"
assert sync.derive_label("Vacant Property Indicators", "vacant_indicators_land",
                         "Vacant Property Indicators — Land") == "Land"

# matching City resource names to labels
labels = ["Regional Rail Stations", "Regional Rail Lines", "High-Speed Stations", "Trolley Lines"]
assert sync.match_group("Regional Rail Station GIS 2023 data CSV", labels) == "Regional Rail Stations"
assert sync.match_group("High Speed Stations GIS 2023 data Shapefile", labels) == "High-Speed Stations"
assert sync.match_group("Bus Stop Summary - Spring 2024 (CSV)", labels) is None
assert sync.match_group("City Landmarks Polygons (SHP)", ["Points", "Areas", "Aliases"]) == "Areas"
assert sync.match_group("Census Tracts- 2010 (CSV)", ["2010", "2000", "1990"]) == "2010"

# text edit: groups City resources, inserts after its group, keeps comments; --prune drops collections gone from the catalog
src = """---
title: Census Tracts
metadata_modified: 2026-01-01
resources:
- description: ''
  format: CSV
  name: Census Tracts - 2010 (CSV)
  url: https://example.com/2010.csv
#- description: hidden
#  url: https://example.com/old
- description: old
  format: PMTiles
  name: stale
  portolan: https://x/collection.json
  url: https://x/old.pmtiles

- description: ''
  format: CSV
  name: Census Tracts - 2000 (CSV)
  url: https://example.com/2000.csv
schema: philadelphia
---
"""
entries = [("2010", "https://c/2010/collection.json", [("GeoParquet", "https://c/2010.parquet")]),
           ("2000", "https://c/2000/collection.json", [("GeoParquet", "https://c/2000.parquet"),
                                                       ("PMTiles", "https://c/2000.pmtiles")])]
out, unmatched, stale = sync.sync_text(src, "Census Tracts", entries, "2026-12-15", prune=True)
assert stale == ["https://x/collection.json"]
res = yaml.safe_load(out.split("---")[1])["resources"]
assert [r["name"] for r in res] == [
    "Census Tracts - 2010 (CSV)", "Census Tracts - 2010 (GeoParquet)",
    "Census Tracts - 2000 (CSV)", "Census Tracts - 2000 (GeoParquet)", "Census Tracts - 2000 (PMTiles)"], res
assert [r["group"] for r in res] == ["2010", "2010", "2000", "2000", "2000"]
assert "#- description: hidden" in out and "\n\n- description: ''" in out and unmatched == []
assert "metadata_modified: 2026-12-15" in out
# idempotent: a second run changes nothing
assert sync.sync_text(out, "Census Tracts", entries, "2027-01-01")[0] == out

# without --prune, a collection gone from the catalog is kept (it may be the only archive) and reported
kept, _, stale = sync.sync_text(src, "Census Tracts", entries, "2026-12-15")
names = [r["name"] for r in yaml.safe_load(kept.split("---")[1])["resources"]]
assert "stale" in names and len(names) == 6 and stale == ["https://x/collection.json"], names
assert "group" not in yaml.safe_load(kept.split("---")[1])["resources"][names.index("stale")]  # not regrouped
# a dataset with no collections left in the catalog is untouched, metadata_modified included
assert sync.sync_text(src, "Census Tracts", [], "2026-12-15") == (src, [], ["https://x/collection.json"])

# Hive-partitioned collection: one GeoParquet per year, newest first, tiles with the newest year
col = {"id": "crime", "table:primary_geometry": "geometry", "assets": {
    "crime-tiles": {"type": "application/vnd.pmtiles", "href": "crime.pmtiles"},
    "crime-2025": {"type": "application/vnd.apache.parquet", "href": "year=2025/crime.parquet"},
    "crime-__HIVE_DEFAULT_PARTITION__": {"type": "application/vnd.apache.parquet", "href": "year=__HIVE_DEFAULT_PARTITION__/crime.parquet"},
    "crime-2026": {"type": "application/vnd.apache.parquet", "href": "year=2026/crime.parquet"}}}
assets = sync.collection_assets("https://c/crime/collection.json", col)
assert [(f, p) for f, _, p in assets] == [("GeoParquet", "2026"), ("PMTiles", "2026"),
                                          ("GeoParquet", "2025"), ("GeoParquet", "No year")], assets
assert assets[0][1] == "https://c/crime/year=2026/crime.parquet"
src2 = "---\ntitle: Crime\nmetadata_modified: 2026-01-01\nresources:\n- format: CSV\n  name: Crime (CSV)\n  url: https://e/c.csv\nschema: philadelphia\n---\n"
res = yaml.safe_load(sync.sync_text(src2, "Crime", [(None, "https://c/crime/collection.json", assets)],
                                    "2026-12-17")[0].split("---")[1])["resources"]
assert [(r["name"], r.get("group")) for r in res] == [
    ("Crime (CSV)", None), ("Crime - 2026 (GeoParquet)", "2026"), ("Crime - 2026 (PMTiles)", "2026"),
    ("Crime - 2025 (GeoParquet)", "2025"), ("Crime - No year (GeoParquet)", "No year")], res

print("self-check ok")
