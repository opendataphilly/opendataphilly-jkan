"""Self-check for write_modified_field. Run: python import/test_import_phl_modified_date.py"""
import importlib.util, os, tempfile
spec = importlib.util.spec_from_file_location("m", os.path.join(os.path.dirname(os.path.abspath(__file__)), "import-phl-modified-date.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
def run(body):
    f = tempfile.mktemp(suffix=".md"); open(f, "w").write(body)
    m.write_modified_field(f, "2025-05-02"); return open(f).read()
out = run("---\ntitle: X\nmodified:\norganization: City\nnotes: a --- b\n---\n")
assert "modified: 2025-05-02\norganization: City\n" in out, out
assert run("---\ntitle: X\nmodified: null\n---\n").count("modified: 2025-05-02") == 1
assert "modified: 2025-05-02" in run("---\ntitle: X\n---\n")
# old regex behaviour must now be refused rather than reported as success
m._MODIFIED_LINE_RE = __import__("re").compile(r"^modified:\s*.*$", 8)
try: run("---\ntitle: X\nmodified:\norganization: City\n---\n"); raise SystemExit("guard missed")
except ValueError: pass
print("self-check ok")
