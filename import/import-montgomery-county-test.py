"""Self-check for import-montgomery-county.py. Run: python import/import-montgomery-county-test.py"""

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "montco", Path(__file__).with_name("import-montgomery-county.py"))
montco = importlib.util.module_from_spec(spec)
spec.loader.exec_module(montco)

ID = "a" * 32
HUB = f"https://gis-montcopa.hub.arcgis.com/datasets/{ID}"
DL = f"https://gis-montcopa.hub.arcgis.com/api/download/v1/items/{ID}"


def entry(title, layer=None, downloads=True, service="https://s/FeatureServer", publisher="Montgomery County"):
    ident = f"https://www.arcgis.com/home/item.html?id={ID}" + (f"&sublayer={layer}" if layer is not None else "")
    dist = [{"title": "ArcGIS Hub Dataset", "accessURL": HUB}, {"title": "ArcGIS GeoService", "accessURL": service}]
    if downloads:
        dist += [{"title": t, "accessURL": f"{DL}/{t.lower()}?layers={layer}"} for t in ("CSV", "GeoJSON", "Shapefile")]
    return {"identifier": ident, "landingPage": HUB if layer is None else f"{HUB}_{layer}", "title": title,
            "distribution": dist, "publisher": {"name": publisher}}


class Log:
    def __getattr__(self, name):
        return lambda *a, **k: None


# a one-layer item: Metadata first, feed download URLs as-is, API narrowed to the layer, no groups
r = montco.build_resources("Parks", [entry("Parks", 0)])
assert [x["format"] for x in r] == ["HTML", "CSV", "GeoJSON", "SHP", "API"]
assert r[1]["url"] == f"{DL}/csv?layers=0" and r[4]["url"] == "https://s/FeatureServer/0"
assert not any("group" in x for x in r)

# several data layers: the item's own entry gives the Metadata link, each layer gets a group
r = montco.build_resources("Waze", [entry("Waze", downloads=False), entry("Waze Alerts", 0), entry("Waze_Jams", 1)])
assert r[0]["url"] == HUB and "group" not in r[0]
assert [x["group"] for x in r[1:]] == ["Waze Alerts"] * 4 + ["Waze Jams"] * 4
assert r[-1]["url"] == "https://s/FeatureServer/1"

# no downloads: imagery keeps its service as API; an Experience link is an application
r = montco.build_resources("Imagery", [entry("Imagery", downloads=False, service="https://p/MapServer"), entry("a.tif", 3, downloads=False)])
assert [(x["format"], x["url"]) for x in r[1:]] == [("API", "https://p/MapServer")]
# imagery tile indexes have downloads, but only the service is listed
r = montco.build_resources("Imagery", [entry("Imagery", downloads=False, service="https://p/MapServer"), entry("Footprint", 1)], imagery=True)
assert [x["format"] for x in r] == ["HTML", "API"]
r = montco.build_resources("Table", [entry("Table", downloads=False, service="https://experience.arcgis.com/experience/x")])
assert r[1]["name"] == "Table (Application)" and r[1]["format"] == "HTML"

# third-party items are skipped by publisher, by national service host, or by item id
assert montco.skip_reason([entry("ACS", 0, publisher="Esri")]) == "published by Esri"
assert montco.skip_reason([entry("NOAA", 0, service="https://services9.arcgis.com/RHVPKKiFTONKtxq3/arcgis/rest/services/x/FeatureServer")])
assert montco.skip_reason([entry("Parks", 0)]) is None

# categories come from keywords and ArcGIS categories, any case; overrides win
e = dict(entry("x", 0), keyword=["planning", "Commuity", "Live Feeds"])
names = montco.portal_categories([e], {"categories": ["/Categories/Facilites-Assets", "/Categories/Status/General Availability"]})
assert names == {"planning", "live feeds", "facilites-assets"}
assert montco.record("k", "T", None, names, [])["category"] == ["Planning / Zoning", "Public Safety"]
assert montco.record("c71aca0d359e4cc291459612cd144686", "Farmers Markets", None, set(), [])["category"] == ["Food"]
assert montco.record("k", "T", '<p style="color:red"><span>Feed.</span></p><br/>', set(), [], logger=Log())["notes"] == "<p>Feed.</p>"

# file names drop the "montgomery-county-" most titles start with
assert montco.file_stem("Montgomery County Waze Alerts") == "montco-waze-alerts"
assert montco.file_stem("Imagery 2018 - PEMA") == "montco-imagery-2018-pema"
assert montco.full_title("Imagery 2018") == "Montgomery County Imagery 2018"

# files are matched by the item id in their first resource, or by a self-hosted app's URL
assert montco.record_key(f"{HUB}_0") == ID
assert montco.record_key("https://gis.montcopa.org/opendata/census.html") == "https://gis.montcopa.org/opendata/census.html"

# apps: the APPS list is read from the page script; commented-out entries are ignored
page = """<script>
const APPS = [
  // 1. Viewer
  {
    id: 1,
    cat: 'Property',
    title: 'Parcel & Street Viewer',
    desc: 'Search parcels, the county\\'s streets.',
    url: 'https://gis.montcopa.org/opendata/parcel-viewer.html',
    tags: ['Property', 'Parcels'],
    itemId: null,
  },
  { id: 5, cat:'Elections', title: null, desc: null, url: 'https://experience.arcgis.com/experience/b/', itemId: 'bbb', autoMeta: true },
  // {
  //   title: 'Permit Portal',
  //   url: 'https://permits.montcopa.org/',
  // },
];
</script>"""
apps = montco.parse_apps(page)
assert [a["url"] for a in apps] == ["https://gis.montcopa.org/opendata/parcel-viewer.html", "https://experience.arcgis.com/experience/b/"]
assert apps[0]["desc"] == "Search parcels, the county's streets." and apps[0]["tags"] == ["Property", "Parcels"]
assert apps[0]["itemId"] is None and apps[1]["itemId"] == "bbb" and apps[1]["title"] is None
assert montco.parse_apps("<html></html>") == []
assert montco.page_title_and_description(
    '<title>Community Atlas — Montgomery County Open Data Portal</title><meta name="description" content="Maps &amp; forecasts.">'
) == ("Community Atlas", "Maps & forecasts.")

# combining: years become groups, newest first; a pattern without a year just merges resources
def fm(title, url, created, cats, group=None):
    res = {"name": f"{title} (CSV)", "url": url, "format": "CSV", **({"group": group} if group else {})}
    return montco.record(url, title, title, set(), [res], created=created, modified=created, logger=Log()) | {"category": cats}


out = montco.combine({
    "a": fm("Montgomery County Land Use 2015", "u15", "2016-01-01", ["Planning / Zoning"]),
    "b": fm("Montgomery County Land Use 2025", "u25", "2026-01-01", ["Planning / Zoning", "Environment"], group="Layer"),
    "c": fm("Montgomery County Future Land Use 2020", "f20", None, []),
    "z1": fm("Montgomery County Municipal Zoning", "zd", None, []),
    "z2": fm("Montgomery County Municipal Zoning", "za", None, []) | {"resources": [
        {"name": "Montgomery County Municipal Zoning (Application)", "url": "za", "format": "HTML"}]},
    "k": fm("Montgomery County Parks", "p", None, []),
})
assert set(out) == {"k", "combined:Montgomery County Land Use", "combined:Montgomery County Future Land Use",
                    "combined:Montgomery County Municipal Zoning"}
lu = out["combined:Montgomery County Land Use"]
assert [(r["url"], r["group"]) for r in lu["resources"]] == [("u25", "2025 - Layer"), ("u15", "2015")]
assert lu["notes"] == "Montgomery County Land Use 2025" and lu["category"] == ["Planning / Zoning", "Environment"]
assert (lu["created"], lu["modified"]) == ("2016-01-01", "2026-01-01")
zoning = out["combined:Montgomery County Municipal Zoning"]["resources"]
assert [r["url"] for r in zoning] == ["za", "zd"] and not any("group" in r for r in zoning)  # app first
assert montco.file_stem("Montgomery County Imagery - PAMAP") == "montco-imagery-pamap"

assert montco.clean_notes("<p>Care.</p><p>https://x</p><br/>&nbsp;<br/><br/>&nbsp;\n") == "<p>Care.</p><p>https://x</p>"
assert montco.clean_notes("<p>&nbsp;</p><br>Text <br/>  ") == "Text"

print("ok")
