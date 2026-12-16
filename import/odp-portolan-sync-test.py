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

# text edit: groups City resources, inserts after its group, replaces old portolan blocks, keeps comments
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
out, unmatched = sync.sync_text(src, "Census Tracts", entries, "2026-12-15")
res = yaml.safe_load(out.split("---")[1])["resources"]
assert [r["name"] for r in res] == [
    "Census Tracts - 2010 (CSV)", "Census Tracts - 2010 (GeoParquet)",
    "Census Tracts - 2000 (CSV)", "Census Tracts - 2000 (GeoParquet)", "Census Tracts - 2000 (PMTiles)"], res
assert [r["group"] for r in res] == ["2010", "2010", "2000", "2000", "2000"]
assert "#- description: hidden" in out and "\n\n- description: ''" in out and unmatched == []
assert "metadata_modified: 2026-12-15" in out
# idempotent: a second run changes nothing
assert sync.sync_text(out, "Census Tracts", entries, "2027-01-01")[0] == out

print("self-check ok")
