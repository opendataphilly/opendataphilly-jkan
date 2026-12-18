import os
import re
import subprocess
import sys
import textwrap
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from check_pr_scope import out_of_scope
from validate_datasets import REQUIRED, check, field_problems, load_catalog, resource_problems, validate


SCRIPT = Path(__file__).with_name("validate_datasets.py").resolve()
SCOPE_SCRIPT = Path(__file__).with_name("check_pr_scope.py").resolve()
VALID_DATASET = textwrap.dedent("""\
    ---
    title: Example
    category: [Environment]
    modified:
    organization:
    license:
    notes:
    resources: []
    tags: []
    area_of_interest:
    maintainer:
    maintainer_email:
    maintainer_link:
    ---
    """)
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

    def check(self, *args, env=None, script=SCRIPT):
        return subprocess.run(
            [sys.executable, script, *args], cwd=self.root, capture_output=True, text=True,
            env=env,
        )


class DatasetValidationTest(unittest.TestCase):
    def validate_contents(self, contents, catalog=None):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "example.md"
            path.write_bytes(contents.encode("utf-8"))
            return validate(path, catalog=catalog)

    def test_reads_only_front_matter(self):
        text = VALID_DATASET.replace("modified:", "modified: 2025-01-02T10:30:00Z")
        # Close with "...", then leave blank and whitespace-only lines.
        text = text.replace("\n---\n", "\n...\n \t\n\n")
        self.assertEqual(self.validate_contents(text.replace("\n", "\r\n")), [])
        with TemporaryDirectory() as directory:
            path = Path(directory) / "example.md"
            path.write_text(text + "Body: [this is not YAML\n", encoding="utf-8")
            problems = [(problem.line, str(problem)) for problem in check(path)]
        self.assertEqual(problems, [
            (17, "dataset pages take all their content from the front matter fields above, so text "
            "after the closing --- is never shown; move it into the notes field, or delete it"),
        ])

    def test_every_dataset_has_the_same_fields(self):
        contents = re.sub(r"(?m)^(license|maintainer_link):.*\n", "", VALID_DATASET)
        self.assertEqual(self.validate_contents(contents), [
            'license is missing; every dataset has this field, so add a "license:" line',
            'maintainer_link is missing; every dataset has this field, so add a "maintainer_link:" line',
        ])
        # A missing title or category gets one message, not a second about its value.
        self.assertEqual(self.validate_contents("---\nnotes: Example\n---\n"), [
            f'{key} is missing; every dataset has this field, so add a "{key}:" line'
            for key in REQUIRED if key != "notes"
        ])

    def test_repeated_fields_cannot_silently_replace_resources(self):
        text = VALID_DATASET.replace(
            "resources: []", 'resources: []\nresources: [{name: First, name: Last, url: "https://example.org"}]')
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

    def test_flags_datasets_added_outside_the_datasets_folder(self):
        with TemporaryDirectory() as directory:
            repo = Repository(Path(directory))
            repo.write("about.md", "---\ntitle: About\nlayout: page\n---\n")
            repo.write("_organizations/example.md", "---\ntitle: Example\nschema: default\n---\n")
            repo.write("docs/notes.md", "# Notes\nresources: none\n")
            repo.commit("pages that are not datasets")
            changed = repo.check()
            self.assertEqual(changed.returncode, 0, changed.stderr)
            self.assertEqual(changed.stdout, "Checked 0 dataset file(s).\n")

            repo.write("night-street-count.md", VALID_DATASET.replace("---\n", "---\nresources: []\n", 1))
            repo.write("_organizations/survey.markdown", VALID_DATASET)
            repo.write("drafts/untracked.md", VALID_DATASET)
            repo.write("node_modules/pkg/readme.md", VALID_DATASET)
            repo.write(".gitignore", "node_modules/\n")
            repo.commit("add datasets in the wrong place")
            repo.write("drafts/untracked.md", VALID_DATASET)
            changed = repo.check()
            self.assertEqual(changed.returncode, 1)
            self.assertIn("night-street-count.md: this looks like a dataset", changed.stderr)
            self.assertIn("move it to _datasets/night-street-count.md", changed.stderr)
            self.assertIn("move it to _datasets/survey.md", changed.stderr)
            self.assertIn("move it to _datasets/untracked.md", changed.stderr)
            self.assertNotIn("node_modules", changed.stderr)
            self.assertIn("Checked 3 dataset file(s).", changed.stdout)

    def test_datasets_folder_holds_only_md_files_directly(self):
        with TemporaryDirectory() as directory:
            repo = Repository(Path(directory))
            repo.write("_datasets/good.md", VALID_DATASET)
            repo.write("_datasets/long.markdown", VALID_DATASET)
            repo.write("_datasets/parks/trees.md", VALID_DATASET)
            repo.write("_datasets/text.txt", VALID_DATASET)
            repo.write("_datasets/.DS_Store", "")
            repo.write("_datasets/ignored.tmp", "")
            repo.write(".gitignore", "*.tmp\n")
            repo.commit("add files to the datasets folder")
            changed = repo.check()
            self.assertEqual(changed.returncode, 1)
            self.assertEqual(changed.stderr.splitlines()[:4], [
                "_datasets/.DS_Store: only dataset files belong in _datasets/, and the site skips "
                "files named like this one; remove it from the pull request",
                "_datasets/long.markdown: dataset files go directly in _datasets/ and end in .md; "
                "move it to _datasets/long.md",
                "_datasets/parks/trees.md: dataset files go directly in _datasets/ and end in .md; "
                "move it to _datasets/trees.md",
                "_datasets/text.txt: only dataset files ending in .md belong in _datasets/; remove "
                "this file, or if it is a dataset, rename it to _datasets/text.md",
            ])
            self.assertNotIn("good.md", changed.stderr)
            self.assertNotIn("ignored.tmp", changed.stderr)
            self.assertIn("Checked 5 dataset file(s).", changed.stdout)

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
                line = f"{field}: {value}"
                contents = (re.sub(rf"(?m)^{field}:.*$", line, VALID_DATASET) if f"\n{field}:" in VALID_DATASET
                            else VALID_DATASET.replace("category:", f"{line}\ncategory:"))
                problems = self.validate_contents(contents, CATALOG)
                self.assertEqual(len(problems), 1, problems)
                self.assertIn(expected, problems[0])
        valid = "organization: SEPTA\nlicense: License Not Specified\nschema: default\n"
        contents = VALID_DATASET.replace("organization:\nlicense:\n", valid)
        self.assertEqual(self.validate_contents(contents, CATALOG), [])

    def test_catalog_is_read_the_way_the_site_reads_it(self):
        catalog = load_catalog(SCRIPT.parents[2])
        self.assertIn("City of Philadelphia", catalog["organization"])
        self.assertIn("Health / Human Services", catalog["category"])
        self.assertIn("City of Philadelphia License", catalog["license"])
        self.assertEqual(catalog["schema"], ["default", "philadelphia"])

    def test_dates_must_be_dates(self):
        for value in ("2025-01-31", "'2025-01-31'", "'2025-01-31T10:30:00Z'", "R/P1D", "R/PT15M"):
            with self.subTest(value=value):
                contents = VALID_DATASET.replace("modified:", f"modified: {value}")
                self.assertEqual(self.validate_contents(contents), [])
        for value, expected in (
            ("last tuesday", 'modified: "last tuesday" is not a date; write it as YYYY-MM-DD'),
            ("01/31/2025", 'modified: "01/31/2025" is not a date'),
            ("'2025-02-30'", 'modified: "2025-02-30" is not a real date'),
        ):
            with self.subTest(value=value):
                contents = VALID_DATASET.replace("modified:", f"modified: {value}")
                self.assertIn(expected, self.validate_contents(contents)[0])

    def test_empty_dates_must_be_null(self):
        # data.json emits an empty string as "", which the DCAT check rejects.
        for key in ("created", "modified", "metadata_modified"):
            for value in ("''", "' '"):
                with self.subTest(key=key, value=value):
                    line, contents = ((4, VALID_DATASET.replace("modified:", f"modified: {value}"))
                                      if key == "modified" else
                                      (3, VALID_DATASET.replace("category:", f"{key}: {value}\ncategory:")))
                    with TemporaryDirectory() as directory:
                        path = Path(directory) / "example.md"
                        path.write_text(contents, encoding="utf-8")
                        self.assertEqual([(problem.line, str(problem)) for problem in check(path)], [
                            (line, f"{key}: is empty; write a date as YYYY-MM-DD, or null if there is none"),
                        ])
        # A null value or a missing key is fine; modified is null in VALID_DATASET.
        self.assertEqual(self.validate_contents(VALID_DATASET.replace("category:", "created: null\ncategory:")), [])
        self.assertEqual(self.validate_contents(VALID_DATASET), [])

    def test_old_errors_in_untouched_files_still_fail(self):
        with TemporaryDirectory() as directory:
            repo = Repository(Path(directory))
            repo.write("_dataset_categories/health.md", "---\nname: Health / Human Services\n---\n")
            repo.write("_datasets/old.md", VALID_DATASET.replace("[Environment]", "[Health and Human Services]"))
            other = VALID_DATASET.replace("[Environment]", "[Health / Human Services]")
            repo.write("_datasets/other.md", other)
            repo.commit("base")
            repo.write("_datasets/other.md", other.replace("Example", "Edited"))
            repo.commit("an unrelated edit")
            checked = repo.check()
            self.assertEqual(checked.returncode, 1)
            self.assertIn('_datasets/old.md, line 3: category: "Health and Human Services" is not a '
                          'category; did you mean "Health / Human Services"?', checked.stderr)
            self.assertNotIn("other.md", checked.stderr)

    def test_renaming_or_deleting_a_catalog_entry_flags_datasets_that_use_it(self):
        with TemporaryDirectory() as directory:
            repo = Repository(Path(directory))
            repo.write("_dataset_categories/environment.md", "---\nname: Environment\n---\n")
            repo.write("_organizations/septa.md", "---\ntitle: SEPTA\n---\n")
            repo.write("_datasets/trains.md", VALID_DATASET.replace("organization:", "organization: SEPTA"))
            repo.commit("base")
            before = repo.check()
            self.assertEqual(before.returncode, 0, before.stderr)

            repo.write("_dataset_categories/environment.md", "---\nname: Environment and Climate\n---\n")
            (repo.root / "_organizations/septa.md").unlink()
            repo.write("_organizations/other.md", "---\ntitle: Other\n---\n")
            repo.commit("rename a category and delete an organization")
            checked = repo.check()
            self.assertEqual(checked.returncode, 1)
            self.assertIn('_datasets/trains.md, line 5: organization: "SEPTA" is not an organization',
                          checked.stderr)
            self.assertIn('_datasets/trains.md, line 3: category: "Environment" is not a category; '
                          'did you mean "Environment and Climate"?', checked.stderr)

    def test_errors_name_the_field_and_line(self):
        text = VALID_DATASET.replace("resources: []", textwrap.dedent("""\
            resources:
              - name: Survey
                url: https://example.org
              - name: Map"""))
        with TemporaryDirectory() as directory:
            path = Path(directory) / "example.md"
            path.write_text(text, encoding="utf-8")
            self.assertEqual([(problem.line, str(problem)) for problem in check(path)], [
                (11, "resources[1].url must be a nonempty string"),
            ])
        contents = VALID_DATASET.replace("modified:", "modified: 2025-13-01")
        self.assertEqual(self.validate_contents(contents), [
            'line 4: modified: "2025-13-01" is not a real date (month must be in 1..12)',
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
            contents = VALID_DATASET.replace("modified:", "modified: last week")
            repo.write("_datasets/new, data.md", contents)
            repo.commit("add a dataset")
            plain = repo.check(env={**os.environ, "GITHUB_ACTIONS": "false"})
            self.assertNotIn("::error", plain.stdout)
            env = {**os.environ, "GITHUB_ACTIONS": "true"}
            changed = repo.check(env=env)
            self.assertEqual(changed.returncode, 1)
            message = 'modified: "last week" is not a date; write it as YYYY-MM-DD, for example 2025-01-31'
            self.assertIn(f"_datasets/new, data.md, line 4: {message}", changed.stderr)
            self.assertIn(f"::error file=_datasets/new%2C data.md,line=4::{message}\n", changed.stdout)
            self.assertIn("python3 scripts/python/validate_datasets.py", changed.stderr)


class PullRequestScopeTest(unittest.TestCase):
    def test_dataset_changes_stay_apart_from_other_changes(self):
        for paths, expected in (
            (["_datasets/a.md"], []),
            (["_datasets/a.md", "_organizations/b.md", "img/organizations/b.png"], []),
            (["_datasets/a.md", "_config.yml", "scripts/python/x.py"], ["_config.yml", "scripts/python/x.py"]),
            (["_datasets/a.md", "img/logo.png", "_organizations_old/b.md"],
             ["_organizations_old/b.md", "img/logo.png"]),
            (["scripts/python/x.py", ".github/workflows/ci.yml"], []),
            ([], []),
        ):
            with self.subTest(paths=paths):
                self.assertEqual(out_of_scope(paths), expected)

    def test_checks_the_merge_commit_github_makes(self):
        with TemporaryDirectory() as directory:
            repo = Repository(Path(directory))
            repo.write("_datasets/old.md", VALID_DATASET)
            repo.write("scripts/build.md", "# Build\n")
            repo.write(".github/workflows/ci.yml", "on: push\n")
            repo.commit("base")
            repo.git("checkout", "-qb", "pull-request")
            (repo.root / "_datasets/old.md").unlink()
            # Git sees a rename; only its new side is in a folder dataset pull requests may change.
            (repo.root / "scripts/build.md").unlink()
            repo.write("_organizations/build.md", "# Build\n")
            repo.write(".github/workflows/ci.yml", "on: pull_request\n")
            repo.commit("delete a dataset, move a script, change a workflow")
            repo.git("checkout", "-q", "-")
            repo.write("README.md", "changed on the base branch since\n")
            repo.commit("a later change to the base branch")
            repo.git("-c", "user.email=test@example.org", "-c", "user.name=Test",
                     "merge", "-q", "--no-ff", "-m", "merge", "pull-request")
            env = {**os.environ, "GITHUB_ACTIONS": "true"}
            checked = repo.check("HEAD^1", "HEAD", env=env, script=SCOPE_SCRIPT)
            self.assertEqual(checked.returncode, 1)
            self.assertEqual(checked.stdout.splitlines(), [
                "::error file=.github/workflows/ci.yml::this pull request changes datasets, so it may only "
                "change files in _datasets/, _organizations/ and img/organizations/; move this change to "
                "its own pull request",
                "::error file=scripts/build.md::this pull request changes datasets, so it may only "
                "change files in _datasets/, _organizations/ and img/organizations/; move this change to "
                "its own pull request",
                "Checked 4 changed file(s).",
            ])
            self.assertIn("open another pull request for the files named above", checked.stderr)
            self.assertNotIn("README.md", checked.stderr)
            self.assertEqual(repo.check("HEAD^1", "HEAD^1", script=SCOPE_SCRIPT).returncode, 0)
            missing = repo.check("HEAD~5", "HEAD", script=SCOPE_SCRIPT)
            self.assertEqual(missing.returncode, 1)
            self.assertIn("could not list the changed files", missing.stderr)


if __name__ == "__main__":
    unittest.main()
