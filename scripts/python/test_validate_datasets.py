import subprocess
import sys
import textwrap
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from validate_datasets import field_problems, resource_problems, validate


SCRIPT = Path(__file__).with_name("validate_datasets.py").resolve()
VALID_DATASET = "---\ntitle: Example\ncategory: [Environment]\n---\n"


class DatasetValidationTest(unittest.TestCase):
    def validate_contents(self, contents):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "example.md"
            path.write_bytes(contents.encode("utf-8"))
            return validate(path)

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


if __name__ == "__main__":
    unittest.main()
