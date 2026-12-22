"""Self-check for import-chester-county.py. Run: python import/import-chester-county-test.py"""

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "chester", Path(__file__).with_name("import-chester-county.py"))
chester = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chester)

# notes: the summary wins; the description is only a fallback
assert chester.item_notes({"snippet": "Surfaced trails.", "description": "Chester County tax parcels"}) == "Surfaced trails."
assert chester.item_notes({"snippet": "  ", "description": "<div>Long</div>"}) == "<br/>Long<br/>"
assert chester.item_notes({"snippet": None, "description": None}) is None
# a summary cut off mid-word gives way to the description that holds the full text
assert chester.item_notes({"snippet": "Rail lines, updated from aerial photog",
                           "description": "Rail lines, updated from aerial photography."}) == "Rail lines, updated from aerial photography."
# a long description that doesn't repeat the summary never replaces it
assert chester.item_notes({"snippet": "Parcels in Chester County", "description": "Description The PARCELS layer..."}) == "Parcels in Chester County"

# downloads use Hub Download API v1 with the layer number, no projection
resources = chester.build_resources("abc123_4", "Fire ESZ", "https://s/FeatureServer/4")
assert [r["format"] for r in resources] == ["HTML", "CSV", "GeoJSON", "SHP", "API"]  # Metadata first
urls = {r["format"]: r["url"] for r in resources}
assert urls["API"] == "https://s/FeatureServer/4"
assert chester.layer_url("https://s/FeatureServer/", 2) == "https://s/FeatureServer/2"
assert chester.layer_url("https://s/MapServer/3", 3) == "https://s/MapServer/3"
assert urls["CSV"] == "https://hub.arcgis.com/api/download/v1/items/abc123/csv?redirect=true&layers=4"
assert urls["SHP"].endswith("/abc123/shapefile?redirect=true&layers=4")
assert urls["GeoJSON"].endswith("/abc123/geojson?redirect=true&layers=4")
assert urls["HTML"] == "https://chester-county-s-gis-hub-chesco.hub.arcgis.com/datasets/abc123_4/about"


# layers: a service URL expands to every layer; a /<n> URL is that one layer
def fake_fetch(url, logger):
    if url.endswith("FeatureServer?f=json"):
        return {"layers": [{"id": 1}, {"id": 4}]}
    return {"id": int(url.split("/")[-1].split("?")[0]), "name": "x"}


chester.fetch_json = fake_fetch
assert [layer["id"] for layer in chester.service_layers("https://s/FeatureServer", None)] == [1, 4]
assert [layer["id"] for layer in chester.service_layers("https://s/MapServer/2/", None)] == [2]

# names: underscores and run-together words become spaced words
assert chester.display_name("Fire_Stations") == "Fire Stations"
assert chester.display_name("PSAPBoundary") == "PSAP Boundary"

print("ok")
