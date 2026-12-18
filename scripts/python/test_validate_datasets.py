import os
import subprocess
import sys
import textwrap
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from validate_datasets import check, field_problems, load_catalog, resource_problems, validate


SCRIPT = Path(__file__).with_name("validate_datasets.py").resolve()
VALID_DATASET = "---\ntitle: Example\ncategory: [Environment]\n---\n"
CATALOG = {
    "organization": ["City of Philadelphia", "SEPTA"],
    "category": ["Environment", "Health / Human Services", "Transportation"],
    "license": ["City of Philadelphia License", "License Not Specified"],
    "license_url": {"https://opendataphilly.org/licenses/other": "License Not Specified"},
    "schema": ["default", "philadelphia"],
}


class Repository:
    """A throwaway git repository to run the script in."""

    def __init__(self, root):
        self.root = root
        self.git("init", "-q")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def write(self, name, contents):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents, encoding="utf-8")

    def commit(self, message):
        self.git("add", "-A")
        self.git("-c", "user.email=test@example.org", "-c", "user.name=Test",
                 "commit", "-qm", message, "--allow-empty")
        return self.git("rev-parse", "HEAD")

    def check(self, *args, env=None):
        return subprocess.run(
            [sys.executable, SCRIPT, *args], cwd=self.root, capture_output=True, text=True,
            env=env,
        )


class DatasetValidationTest(unittest.TestCase):
    def validate_contents(self, contents, catalog=None):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "example.md"
            path.write_bytes(contents.encode("utf-8"))
            return validate(path, catalog=catalog)

    def test_reads_only_front_matter(self):
        text = textwrap.dedent("""\
            ---
            title: Example
            category: [Environment]
            tags: []
            modified: 2025-01-02
            metadata_modified: 2025-01-02T10:30:00Z
            maintainer: null
            resources:
              - name: Survey
                url: https://example.org
                format: GeoJSON
            ...
            Body: [this is not YAML
            """)
        self.assertEqual(self.validate_contents(text.replace("\n", "\r\n")), [])

    def test_repeated_fields_cannot_silently_replace_resources(self):
        text = textwrap.dedent("""\
            ---
            title: Example
            category: [Environment]
            resources: []
            resources: [{name: First, name: Last, url: "https://example.org"}]
            ---
            """)
        self.assertEqual(self.validate_contents(text), [
            "resources must be specified only once",
            "resources[0].name must be specified only once",
        ])

    def test_accepts_tabs_used_as_separation_in_legacy_front_matter(self):
        contents = VALID_DATASET.replace("title: ", "title: \t")
        self.assertEqual(self.validate_contents(contents), [])

    def test_requires_delimited_mapping(self):
        for contents, expected in (
            ("body", "opening"),
            ("---\ntitle: Example", "closing"),
            ("---\n- item\n---", "mapping"),
            ("---\ntitle: Example\n  - broken: [\n---", "line 3"),
            ("---\ntitle: &title Example\nnotes: *title\n---", "aliases"),
        ):
            with self.subTest(expected=expected):
                self.assertIn(expected, self.validate_contents(contents)[0])

    def test_category_must_name_at_least_one_category(self):
        for category in (None, "Transportation", [], ["  "], [None], ["Uncategorized"]):
            with self.subTest(category=category):
                problems = field_problems({"title": "Example", "category": category})
                self.assertTrue(any(problem.field.startswith("category") for problem in problems))
        self.assertIn(
            "category must be a nonempty list of categories",
            [str(problem) for problem in field_problems({"title": "Example"})],
        )

    def test_reports_each_invalid_rendering_field(self):
        problems = field_problems({
            "title": False, "category": ["Environment"], "tags": "tag", "notes": {},
            "resources": [42, {"name": [], "format": 3}],
        })
        self.assertEqual([problem.field for problem in problems], [
            "title", "notes", "tags", "resources[0]", "resources[1].name",
            "resources[1].url", "resources[1].format",
        ])
        self.assertEqual([str(problem) for problem in resource_problems({})], [
            "resources must be a list",
        ])

    def test_yaml_boolean_is_not_a_year(self):
        contents = VALID_DATASET.replace("category:", "time_period: true\ncategory:")
        self.assertEqual(self.validate_contents(contents), ["time_period must be a string or year"])

    def test_changed_dataset_only_inherits_existing_problems(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            datasets = root / "_datasets"
            datasets.mkdir()
            path = datasets / "edited dataset.md"
            original = VALID_DATASET.replace("category:", "tags: [1]\ncategory:")
            path.write_text(original, encoding="utf-8")
            deleted = datasets / "deleted.md"
            deleted.write_text("no front matter", encoding="utf-8")
            (datasets / "unchanged.md").write_text("no front matter", encoding="utf-8")

            def git(*args):
                return subprocess.check_output(["git", *args], cwd=root, text=True).strip()

            def commit(message):
                git("add", "-A")
                git("-c", "user.email=test@example.org", "-c", "user.name=Test",
                    "commit", "-qm", message)

            def check(*args):
                return subprocess.run(
                    [sys.executable, SCRIPT, *args], cwd=root, capture_output=True, text=True,
                )

            git("init", "-q")
            commit("base")
            base = git("rev-parse", "HEAD")
            deleted.unlink()
            path.write_text(original.replace("Example", "Corrected"), encoding="utf-8")
            commit("edit title and delete old record")

            changed = check("--changed-since", base)
            self.assertEqual(changed.returncode, 0, changed.stderr)
            self.assertEqual(changed.stdout, "Checked 1 dataset file(s).\n")
            self.assertIn("tags[0] must be a string", check("_datasets/edited dataset.md").stderr)

            path.write_text(original.replace("tags: [1]", "tags: [true]"), encoding="utf-8")
            commit("introduce a different invalid value")
            changed = check("--changed-since", base)
            self.assertEqual(changed.returncode, 1)
            self.assertIn("tags[0] must be a string", changed.stderr)

            path.write_text(original.replace("tags: [1]", "tags: ["), encoding="utf-8")
            commit("introduce malformed YAML")
            changed = check("--changed-since", base)
            self.assertEqual(changed.returncode, 1)
            self.assertIn("line 3", changed.stderr)

    def test_flags_datasets_added_outside_the_datasets_folder(self):
        with TemporaryDirectory() as directory:
            repo = Repository(Path(directory))
            repo.write("about.md", "---\ntitle: About\nlayout: page\n---\n")
            repo.write("_organizations/example.md", "---\ntitle: Example\nschema: default\n---\n")
            base = repo.commit("base")
            repo.write("about.md", "---\ntitle: About us\nlayout: page\n---\n")
            repo.write("_organizations/example.md", "---\ntitle: Example Org\n---\n")
            repo.write("docs/notes.md", "# Notes\nresources: none\n")
            repo.commit("edit pages that are not datasets")
            changed = repo.check("--changed-since", base)
            self.assertEqual(changed.returncode, 0, changed.stderr)
            self.assertEqual(changed.stdout, "Checked 0 dataset file(s).\n")

            repo.write("night-street-count.md", VALID_DATASET.replace("---\n", "---\nresources: []\n", 1))
            repo.write("_organizations/survey.markdown", VALID_DATASET)
            repo.commit("add datasets in the wrong place")
            changed = repo.check("--changed-since", base)
            self.assertEqual(changed.returncode, 1)
            self.assertIn("night-street-count.md: this looks like a dataset", changed.stderr)
            self.assertIn("move it to _datasets/night-street-count.md", changed.stderr)
            self.assertIn("move it to _datasets/survey.md", changed.stderr)
            self.assertIn("Checked 2 dataset file(s).", changed.stdout)

    def test_checks_every_file_in_the_datasets_folder(self):
        with TemporaryDirectory() as directory:
            repo = Repository(Path(directory))
            base = repo.commit("base")
            repo.write("_datasets/long.markdown", VALID_DATASET.replace("[Environment]", "[]"))
            repo.write("_datasets/text.txt", VALID_DATASET)
            repo.write("_datasets/.DS_Store", "")
            repo.commit("add datasets with other extensions")
            for args in (("--changed-since", base), ()):
                with self.subTest(args=args):
                    changed = repo.check(*args)
                    self.assertEqual(changed.returncode, 1)
                    self.assertIn("long.markdown, line 3: category must be", changed.stderr)
                    self.assertIn("text.txt: dataset files must end in .md; rename it to "
                                  "_datasets/text.md", changed.stderr)
                    self.assertIn("Checked 2 dataset file(s).", changed.stdout)

    def test_references_must_name_something_in_the_catalog(self):
        # cspell:ignore Transportaton
        for field, value, expected in (
            ("category", "[Transportaton]",
             'category: "Transportaton" is not a category; did you mean "Transportation"?'),
            ("category", "[Health and Human Services]", 'did you mean "Health / Human Services"?'),
            ("organization", "City Of Philadelphia",
             'organization: "City Of Philadelphia" is not an organization; did you mean "City of Philadelphia"?'),
            ("organization", "Acme Data Co",
             'is not an organization; use the title of a file in _organizations/'),
            ("license", "MIT", 'license: "MIT" is not a license; use a name from _data/licenses.yml'),
            ("license", "https://opendataphilly.org/licenses/other",
             'is a link; write the license name "License Not Specified"'),
            ("schema", "Philadelphia", 'schema: "Philadelphia" is not a schema; did you mean "philadelphia"?'),
            ("schema", "philly", 'schema: "philly" is not a schema; use "default" or "philadelphia"'),
        ):
            with self.subTest(field=field, value=value):
                contents = VALID_DATASET.replace("category: [Environment]", f"{field}: {value}")
                if field != "category":
                    contents = contents.replace("---\ntitle", "---\ncategory: [Environment]\ntitle")
                problems = self.validate_contents(contents, CATALOG)
                self.assertEqual(len(problems), 1, problems)
                self.assertIn(expected, problems[0])
        valid = "organization: SEPTA\nlicense: License Not Specified\nschema: default\ncategory:"
        self.assertEqual(self.validate_contents(VALID_DATASET.replace("category:", valid), CATALOG), [])

    def test_catalog_is_read_the_way_the_site_reads_it(self):
        catalog = load_catalog(SCRIPT.parents[2])
        self.assertIn("City of Philadelphia", catalog["organization"])
        self.assertIn("Health / Human Services", catalog["category"])
        self.assertIn("City of Philadelphia License", catalog["license"])
        self.assertEqual(catalog["schema"], ["default", "philadelphia"])

    def test_dates_must_be_dates(self):
        for value in ("2025-01-31", "'2025-01-31'", "'2025-01-31T10:30:00Z'", "R/P1D", "R/PT15M", "''"):
            with self.subTest(value=value):
                contents = VALID_DATASET.replace("category:", f"modified: {value}\ncategory:")
                self.assertEqual(self.validate_contents(contents), [])
        for value, expected in (
            ("last tuesday", 'modified: "last tuesday" is not a date; write it as YYYY-MM-DD'),
            ("01/31/2025", 'modified: "01/31/2025" is not a date'),
            ("'2025-02-30'", 'modified: "2025-02-30" is not a real date'),
        ):
            with self.subTest(value=value):
                contents = VALID_DATASET.replace("category:", f"modified: {value}\ncategory:")
                self.assertIn(expected, self.validate_contents(contents)[0])

    def test_changed_dataset_keeps_unknown_references_it_already_had(self):
        with TemporaryDirectory() as directory:
            repo = Repository(Path(directory))
            repo.write("_dataset_categories/health.md", "---\nname: Health / Human Services\n---\n")
            old = VALID_DATASET.replace("[Environment]", "[Health and Human Services]")
            repo.write("_datasets/old.md", old)
            base = repo.commit("base")
            self.assertIn('"Health and Human Services" is not a category', repo.check().stderr)

            repo.write("_datasets/old.md", old.replace("[Health", "[Health / Human Services, Health"))
            repo.commit("an unrelated edit")
            changed = repo.check("--changed-since", base)
            self.assertEqual(changed.returncode, 0, changed.stderr)

            repo.write("_datasets/new.md", old)
            repo.commit("copy the old mistake into a new dataset")
            changed = repo.check("--changed-since", base)
            self.assertEqual(changed.returncode, 1)
            self.assertIn('_datasets/new.md, line 3: category: "Health and Human Services" is not a '
                          'category; did you mean "Health / Human Services"?', changed.stderr)
            self.assertNotIn("old.md", changed.stderr)

    def test_errors_name_the_field_and_line(self):
        text = textwrap.dedent("""\
            ---
            title: Example
            category: [Environment]
            resources:
              - name: Survey
                url: https://example.org
              - name: Map
            ---
            """)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "example.md"
            path.write_text(text, encoding="utf-8")
            self.assertEqual([(problem.line, str(problem)) for problem in check(path)], [
                (7, "resources[1].url must be a nonempty string"),
            ])
        contents = VALID_DATASET.replace("category:", "modified: 2025-13-01\ncategory:")
        self.assertEqual(self.validate_contents(contents), [
            'line 3: modified: "2025-13-01" is not a real date (month must be in 1..12)',
        ])

    def test_yaml_errors_are_explained_plainly(self):
        for contents, expected in (
            ('---\ntitle: "Example\ncategory: [Environment]\n---\n',
             "line 2: the front matter is not valid YAML: a quoted value starts on this line"),
            ("---\ntitle: Parks: and Trails\ncategory: [Environment]\n---\n",
             'line 2: the front matter is not valid YAML: a value contains ": "'),
            ("---\ntitle: Example\ncategory: [Environment\n---\n",
             "line 3: the front matter is not valid YAML: a list in [ ]"),
        ):
            with self.subTest(expected=expected):
                problems = self.validate_contents(contents)
                self.assertEqual(len(problems), 1)
                self.assertTrue(problems[0].startswith(expected), problems[0])
                self.assertNotIn("<unicode string>", problems[0])

    def test_github_actions_shows_errors_on_the_changed_line(self):
        with TemporaryDirectory() as directory:
            repo = Repository(Path(directory))
            base = repo.commit("base")
            contents = VALID_DATASET.replace("category:", "modified: last week\ncategory:")
            repo.write("_datasets/new, data.md", contents)
            repo.commit("add a dataset")
            plain = repo.check("--changed-since", base)
            self.assertNotIn("::error", plain.stdout)
            env = {**os.environ, "GITHUB_ACTIONS": "true"}
            changed = repo.check("--changed-since", base, env=env)
            self.assertEqual(changed.returncode, 1)
            message = 'modified: "last week" is not a date; write it as YYYY-MM-DD, for example 2025-01-31'
            self.assertIn(f"_datasets/new, data.md, line 3: {message}", changed.stderr)
            self.assertIn(f"::error file=_datasets/new%2C data.md,line=3::{message}\n", changed.stdout)
            self.assertIn("python3 scripts/python/validate_datasets.py", changed.stderr)


if __name__ == "__main__":
    unittest.main()
