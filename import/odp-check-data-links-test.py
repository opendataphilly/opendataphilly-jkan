"""Self-check for the link checker's classification. Run: python import/odp-check-data-links-test.py"""
import importlib.util, os
spec = importlib.util.spec_from_file_location(
    "m", os.path.join(os.path.dirname(os.path.abspath(__file__)), "odp-check-data-links.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

assert m.classify(200, False)[0] == m.OK
assert m.classify(200, True, "https://new")[0] == m.REDIRECT
assert m.classify(404, True)[0] == m.BROKEN  # redirect that ends in a 404 is broken, not a redirect
assert m.classify(410, False)[0] == m.BROKEN
assert m.classify(503, False)[0] == m.SERVER_ERROR
for code in (401, 403, 429):
    assert m.classify(code, False)[0] == m.CHECK  # often bot blocking

hub = m.HUB_ID_RE.search
assert hub("https://hub.arcgis.com/api/v3/datasets/1839b35258604422b0b520cbb668df0d_0/downloads/data?format=csv").group(1) \
    == "1839b35258604422b0b520cbb668df0d_0"  # keep the layer suffix
assert hub("https://opendata.arcgis.com/datasets/1f5d8108e06d457783538d4b7808c246_0.csv").group(1) \
    == "1f5d8108e06d457783538d4b7808c246_0"
assert hub("https://chester-county-s-gis-hub-chesco.hub.arcgis.com/datasets/98861f4883634b28a2dbe95e41f6deaf_0/about")
assert not hub("https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/x/FeatureServer/0")
assert m.METADATA_RE.search("http://metadata.phila.gov/#home/datasetdetails/1/representationdetails/2/")
assert m.CARTO_RE.search("https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+x&format=csv")
assert not m.CARTO_RE.search("https://phl.carto.com/u/phl/builder/abc")

row = lambda org, status: {"organization": org, "file": "_datasets/x.md", "title": "X", "name": "CSV",
                           "url": "https://x", "status": status, "detail": "404", "final_url": ""}
blocks = m.render_sections([row("PA Department of Transportation", m.BROKEN), row("City of Philadelphia", m.BROKEN),
                            row("City of Philadelphia", m.REDIRECT)])
assert [b[0].split(":")[0] for b in blocks] == ["## ❌ Broken", "## ↪️ Redirects"]  # broken first, empty sections skipped
text = "\n".join(blocks[0])
assert text.index("### City of Philadelphia") < text.index("### PA Department of Transportation")
page = """See [API](https://a.org/x).__ and `https://b.org/y`, or https://c.org/z.
Built to be [DCAT](https://d.org/dcat)-compliant, again https://c.org/z.
```
curl http://localhost:4000/
```
<a href="https://e.org/p?q=1">e</a>"""
assert m.page_urls(page) == ["https://a.org/x", "https://b.org/y", "https://c.org/z", "https://d.org/dcat",
                             "https://e.org/p?q=1"]  # code fences skipped, trailing punctuation dropped
print("self-check ok")
