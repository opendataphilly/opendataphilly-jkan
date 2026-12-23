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

# text edit: inserts after the last resource of its group, never edits City resources, keeps comments;
# --prune drops collections gone from the catalog
src = """---
title: Census Tracts
metadata_modified: 2026-01-01
resources:
- description: ''
  format: CSV
  group: '2010'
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
  group: '2000'
  name: Census Tracts - 2000 (CSV)
  url: https://example.com/2000.csv
schema: philadelphia
---
"""
entries = [("2010", "https://c/2010/collection.json", [("GeoParquet", "https://c/2010.parquet")]),
           ("2000", "https://c/2000/collection.json", [("GeoParquet", "https://c/2000.parquet"),
                                                       ("PMTiles", "https://c/2000.pmtiles")])]
out, stale = sync.sync_text(src, "Census Tracts", entries, "2026-12-15", prune=True)
assert stale == ["https://x/collection.json"]
res = yaml.safe_load(out.split("---")[1])["resources"]
assert [r["name"] for r in res] == [
    "Census Tracts - 2010 (CSV)", "Census Tracts - 2010 (GeoParquet)",
    "Census Tracts - 2000 (CSV)", "Census Tracts - 2000 (GeoParquet)", "Census Tracts - 2000 (PMTiles)"], res
assert [r["group"] for r in res] == ["2010", "2010", "2000", "2000", "2000"]
assert "#- description: hidden" in out and "\n\n- description: ''" in out
assert "metadata_modified: 2026-12-15" in out
# idempotent: a second run changes nothing
assert sync.sync_text(out, "Census Tracts", entries, "2027-01-01")[0] == out

# without --prune, a collection gone from the catalog is kept (it may be the only archive) and reported
kept, stale = sync.sync_text(src, "Census Tracts", entries, "2026-12-15")
names = [r["name"] for r in yaml.safe_load(kept.split("---")[1])["resources"]]
assert "stale" in names and len(names) == 6 and stale == ["https://x/collection.json"], names
# a dataset with no collections left in the catalog is untouched, metadata_modified included
assert sync.sync_text(src, "Census Tracts", [], "2026-12-15") == (src, ["https://x/collection.json"])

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

# indented list items ("  - ...") keep their indent, and a re-run is a no-op
src3 = "---\ntitle: Help\nmetadata_modified: 2026-01-01\nresources:\n  - format: CSV\n    name: Help (CSV)\n    url: https://e/h.csv\nschema: philadelphia\n---\n"
one = [(None, "https://c/help/collection.json", [("GeoParquet", "https://c/help/h.parquet")])]
out3 = sync.sync_text(src3, "Help", one, "2026-12-19")[0]
res = yaml.safe_load(out3.split("---")[1])["resources"]
assert [r["name"] for r in res] == ["Help (CSV)", "Help (GeoParquet)"], res
assert sync.sync_text(out3, "Help", one, "2027-01-01")[0] == out3

# derived labels land in the hand-named groups already in the file
mg = sync.match_group
assert mg("2007", ["Permits 2008", "Permits 2007", "Permit Contractors"]) == "Permits 2007"
assert mg("L&I Code Violations - 2007", ["Violations 2007", "Contractor Violations"]) == "Violations 2007"
assert mg("L&I Unsafe Buildings", ["Violations 2007", "Unsafe Buildings", "Imminently Dangerous Buildings"]) == "Unsafe Buildings"
assert mg("Finance: All transactions - 2024", ["All Transactions", "Contributions", "2005-2012 Records"]) == "All Transactions"
assert mg("Finance: Summary of each filer", ["Balances", "Summary"]) == "Summary"
assert mg("1985", ["2000", "1999 and before"]) == "1999 and before"
assert mg("1933", ["2007", "before 2007"]) == "before 2007"
assert mg("2026", ["2019 to present", "2018"]) == "2019 to present"
assert mg("2014", ["2015", "2007-2014"]) == "2007-2014"
assert mg("2023", ["2020-2024", "2019-2023", "2018-2022"]) == "2019-2023"  # overlapping ranges
assert mg("Blocks", ["Block Scores 2017-2025", "Neighborhood Scores 2017-2025"]) == "Block Scores 2017-2025"
assert mg("2011", ["2011 Leaf-Off", "2011 Leaf-On"]) is None  # ambiguous
assert mg("100-year", ["2015 100-Year", "2007 100-Year"]) is None  # ambiguous
assert mg("No year", ["Permits 2007", "Permit Contractors"]) is None
assert mg("2006", ["2008", "2007"]) is None
src4 = "---\ntitle: P\nmetadata_modified: 2026-01-01\nresources:\n- format: CSV\n  group: 'Permits 2007'\n  name: P 2007 (CSV)\n  url: https://e/7.csv\n- format: CSV\n  group: Permit Contractors\n  name: Contractors (CSV)\n  url: https://e/c.csv\nschema: philadelphia\n---\n"
miss = []
out4 = sync.sync_text(src4, "P", [("2007", "https://c/7/collection.json", [("Parquet", "https://c/7.parquet")]),
                                  ("No year", "https://c/n/collection.json", [("Parquet", "https://c/n.parquet")])],
                      "2026-12-20", unmatched=miss)[0]
res = yaml.safe_load(out4.split("---")[1])["resources"]
assert [(r["name"], str(r.get("group"))) for r in res] == [
    ("P 2007 (CSV)", "Permits 2007"), ("P 2007 (Parquet)", "Permits 2007"),
    ("Contractors (CSV)", "Permit Contractors"), ("P - No year (Parquet)", "No year")], res
assert miss == ["No year"], miss

# a year in the id keeps the title's extra words, and siblings settle ambiguous labels
assert sync.derive_label("FEMA Flood Plain", "fema_100_flood_plain_2007", "FEMA Flood Plain (100-year, 2007)") == "100-year, 2007"
assert sync.derive_label("Census Tracts", "census_tracts_2010", "Census Tracts 2010") == "2010"
fema = ["2023", "2015 100-Year", "2015 500-Year", "2007 100-Year", "2007 500-Year"]
src5 = "---\ntitle: F\nmetadata_modified: 2026-01-01\nresources:\n" + "".join(
    f"- format: CSV\n  group: '{g}'\n  name: F {g} (CSV)\n  url: https://e/{i}.csv\n" for i, g in enumerate(fema)) + "schema: philadelphia\n---\n"
ents = [(g, f"https://c/{i}/collection.json", [("Parquet", f"https://c/{i}.parquet")])
        for i, g in enumerate(["2023", "100-year", "500-year", "100-year, 2007", "500-year, 2007"])]
miss = []
res = yaml.safe_load(sync.sync_text(src5, "F", ents, "2026-12-20", unmatched=miss)[0].split("---")[1])["resources"]
assert [str(r["group"]) for r in res if r["format"] == "Parquet"] == fema and not miss, (res, miss)

assert sync.derive_label("PPR Program Districts", "ppr_program_districts_2023", "Parks and Recreation Program Districts (2023)") == "2023"
assert mg("2019 to 2023", ["2020-2024", "2019-2023", "2018-2022"]) == "2019-2023"

# no groups in the file: each collection sits after the City files on its topic and borrows their name
src7 = "---\ntitle: Complaints Against Police\nmetadata_modified: 2026-01-01\nresources:\n" + "".join(
    f"- format: {f}\n  name: {n} ({f})\n  url: https://e/{i}\n" for i, (n, f) in enumerate(
        [("Complaints Against Police", "CSV"), ("Complaints Against Police", "API"),
         ("CAP Findings", "CSV"), ("CAP Findings", "Metadata"), ("CAP History", "CSV")])) + "schema: philadelphia\n---\n"
ents7 = [(lbl, f"https://c/{i}/collection.json", [("Parquet", f"https://c/{i}.parquet")])
         for i, lbl in enumerate(["Findings", "History", None])]
out7 = sync.sync_text(src7, "Complaints Against Police", ents7, "2026-12-22")[0]
res = yaml.safe_load(out7.split("---")[1])["resources"]
assert [r["name"] for r in res] == [
    "Complaints Against Police (CSV)", "Complaints Against Police (API)", "Complaints Against Police (Parquet)",
    "CAP Findings (CSV)", "CAP Findings (Metadata)", "CAP Findings (Parquet)",
    "CAP History (CSV)", "CAP History (Parquet)"], res
assert sync.sync_text(out7, "Complaints Against Police", ents7, "2027-01-01")[0] == out7
assert not sync.is_data_name({"format": "HTML", "name": "Land Bank Projects and Properties Metadata (HTML)"})
assert not sync.is_data_name({"format": "CSV", "name": "Democratic 2015 Primary CSV"})
assert sync.is_data_name({"format": "CSV", "name": " Population Metrics by Census Tract (CSV) "})

# borrowed City names keep what the file is, and a space before the format
city = [("2020", "2020 Aerial Imagery (SHP)", 2020)]
assert sync.city_name("2020 tile index", "2020", "PMTiles", city, "Aerial Photography") is None
assert sync.city_name("2020", "2020", "PMTiles", city, "Aerial Photography") == "2020 Aerial Imagery (PMTiles)"
assert sync.city_name("2024", "2024", "Parquet", [("2024", "2024 V Inv.(CSV)", 2024)], "V") == "2024 V Inv. (Parquet)"

# an undated group: yearly files sit after that year's resources, or after the next newer year's
assert sync.name_year("CF Contributions - 2024 (CSV)") == 2024
assert sync.name_year("CF Contributions - 2019 to present (API)") is None
assert sync.name_year("2005 - 2012 Campaign Finance Records (zip file)") is None
src6 = "---\ntitle: C\nmetadata_modified: 2026-01-01\nresources:\n" + "".join(
    f"- format: CSV\n  group: All Transactions\n  name: CF All Transactions - {y} (CSV)\n  url: https://e/{y}.csv\n"
    for y in ("2026", "2025", "2024", "2019 to present")) + \
    "- format: HTML\n  group: Prior to 2019\n  name: Old reports (HTML)\n  url: https://e/o\nschema: philadelphia\n---\n"
col6 = {"id": "campfin_transactions", "assets": {f"campfin_transactions-{y}": {
    "type": "application/vnd.apache.parquet", "href": f"year={y}/t.parquet"} for y in ("2029", "2027", "2026", "2025", "2023", "2018")}}
D = sync.datetime.date
assert [p for _, _, p in sync.collection_assets("https://c/t/collection.json", col6, D(2026, 9, 1))][0] == "2026"
assets6 = sync.collection_assets("https://c/t/collection.json", col6, D(2026, 12, 22))
assert [p for _, _, p in assets6] == ["2027", "2026", "2025", "2023", "2018"], assets6  # 2029 is > a quarter ahead
out6 = sync.sync_text(src6, "C", [("Finance: All transactions", "https://c/t/collection.json", assets6)], "2026-12-22")[0]
res = yaml.safe_load(out6.split("---")[1])["resources"]
assert [(r["name"], r["group"]) for r in res] == [
    ("CF All Transactions - 2027 (Parquet)", "All Transactions"),  # no newer City year: top of the group
    ("CF All Transactions - 2026 (CSV)", "All Transactions"), ("CF All Transactions - 2026 (Parquet)", "All Transactions"),
    ("CF All Transactions - 2025 (CSV)", "All Transactions"), ("CF All Transactions - 2025 (Parquet)", "All Transactions"),
    ("CF All Transactions - 2024 (CSV)", "All Transactions"), ("CF All Transactions - 2023 (Parquet)", "All Transactions"),
    ("CF All Transactions - 2019 to present (CSV)", "All Transactions"),
    ("Old reports (HTML)", "Prior to 2019"), ("CF All Transactions - 2018 (Parquet)", "Prior to 2019")], res
assert sync.sync_text(out6, "C", [("Finance: All transactions", "https://c/t/collection.json", assets6)], "2027-01-01")[0] == out6

print("self-check ok")
