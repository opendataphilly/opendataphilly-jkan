"""Check YAML front matter used to render dataset pages and catalog feeds.

With no arguments, check the whole catalog; with file paths, check just those files.
"""

import difflib
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field as dataclass_field, replace
from datetime import date
from pathlib import Path

import yaml


OPENING = re.compile(r"---[ \t]*")
CLOSING = re.compile(r"(?:---|\.\.\.)[ \t]*")
STRING_FIELDS = (
    "organization", "notes", "schema", "area_of_interest", "license",
    "maintainer", "maintainer_email", "maintainer_link", "maintainer_phone",
    "source", "source_url", "usage",
)
DATASETS = "_datasets"
# Every dataset in the catalog has these keys, even when a value is left empty.
REQUIRED = (
    "title", "organization", "category", "license", "notes", "resources", "tags", "modified",
    "area_of_interest", "maintainer", "maintainer_email", "maintainer_link",
)
# Jekyll's default markdown_ext; _config.yml does not override it.
MARKDOWN = (".md", ".markdown", ".mkdown", ".mkdn", ".mkd")
# Every dataset sets at least one of these; no other page in the site does.
DATASET_KEY = re.compile(r"(?:resources|organization|category)[ \t]*:")
# The dates display/date.html shows: a calendar date, maybe with a time, or a repeat interval.
DATE_TEXT = re.compile(
    r"(\d{4}-\d{2}-\d{2})(?:[T ]\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:?\d{2})?)?"
    r"|R/P(?:\d+[YMWD])*(?:T(?:\d+[HMS])+)?"
)


@dataclass(frozen=True)
class Problem:
    field: str
    value: object
    expected: str
    text: str = dataclass_field(default=None, compare=False)
    # Where to look up the line number, when it is not the field itself.
    at: str = dataclass_field(default=None, compare=False)
    line: int = dataclass_field(default=None, compare=False)

    def __str__(self):
        return self.text or f"{self.field} must be {self.expected}"


class InvalidFrontMatter(ValueError):
    def __init__(self, message, line=None):
        super().__init__(f"line {line}: {message}" if line else message)
        self.message = message
        self.line = line


def yaml_error(error):
    """Explain a YAML syntax error in plain words, at the line to look at."""
    mark = getattr(error, "problem_mark", None)
    line = mark.line + 1 if mark else None
    context = getattr(error, "context", None) or ""
    problem = getattr(error, "problem", None) or str(error)
    if "quoted scalar" in context and error.context_mark:
        line = error.context_mark.line + 1
        explanation = "a quoted value starts on this line but its closing quote is missing"
    elif "mapping values are not allowed" in problem:
        explanation = 'a value contains ": "; put the whole value in quotes'
    elif "cannot start any token" in problem:
        explanation = ("a value starts with a character YAML does not allow there (like a tab, @ or `); "
                       "indent with spaces and put the value in quotes")
    elif "flow" in context and error.context_mark:
        line = error.context_mark.line + 1
        explanation = "a list in [ ] or a mapping in { } that starts on this line is not closed properly"
    else:
        explanation = f"{problem}; check the quotes, colons and indentation"
    return InvalidFrontMatter(f"the front matter is not valid YAML: {explanation}", line)


def nonblank_string(value):
    return isinstance(value, str) and bool(value.strip())


def date_problem(key, value):
    if not value.strip():
        # data.json would emit "" for it, which the DCAT check rejects.
        return Problem(key, value, "a date or null",
                       f"{key}: is empty; write a date as YYYY-MM-DD, or null if there is none")
    if value.startswith("R/P") and DATE_TEXT.fullmatch(value):
        return None
    match = DATE_TEXT.fullmatch(value)
    if match:
        try:
            date.fromisoformat(match.group(1))
            return None
        except ValueError as error:
            return Problem(key, value, "a real date", f'{key}: "{value}" is not a real date ({error})')
    return Problem(key, value, "a date like 2025-01-31",
                   f'{key}: "{value}" is not a date; write it as YYYY-MM-DD, for example 2025-01-31')


def load_catalog(root=Path(".")):
    """Read the names the site resolves dataset fields against, as the templates match them."""
    def front_matter(path):
        try:
            source, _ = split_front_matter(path.read_bytes().decode("utf-8"))
            data = yaml.load(source, Loader=yaml.CSafeLoader)
        except (InvalidFrontMatter, OSError, UnicodeError, yaml.YAMLError, ValueError):
            return {}
        return data if isinstance(data, dict) else {}

    def names(folder, key):
        if not (root / folder).is_dir():
            return None
        return sorted({value for path in (root / folder).iterdir() if path.is_file()
                       for value in [front_matter(path).get(key)] if isinstance(value, str)})

    catalog = {
        # _layouts/dataset.html: site.organizations | where:"title",page.organization
        "organization": names("_organizations", "title"),
        # _layouts/category.html: site.datasets | where: "category", page.name
        "category": names("_dataset_categories", "name"),
    }
    # _includes/display/license.html: licenses.items | find: "name", include.value
    licenses = root / "_data" / "licenses.yml"
    if licenses.is_file():
        data = yaml.load(licenses.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader) or {}
        items = [item for item in data.get("items") or [] if isinstance(item.get("name"), str)]
        catalog["license"] = [item["name"] for item in items]
        catalog["license_url"] = {item.get("url"): item["name"] for item in items}
    # _layouts/dataset.html: site.data.schemas[schema]
    schemas = root / "_data" / "schemas"
    if schemas.is_dir():
        catalog["schema"] = sorted(path.stem for path in schemas.iterdir()
                                   if path.suffix in (".yml", ".yaml", ".json", ".csv", ".tsv"))
    return {kind: known for kind, known in catalog.items() if known is not None}


NOUNS = {"organization": "an organization", "category": "a category",
         "license": "a license", "schema": "a schema"}
WHERE = {
    "organization": "use the title of a file in _organizations/, or add the organization there",
    "category": "use a name from _dataset_categories/",
    "license": "use a name from _data/licenses.yml",
}


def reference_problem(key, value, catalog, at=None):
    known = catalog[key]
    if value in known:
        return None
    message = f'{key}: "{value}" is not {NOUNS[key]}'
    if key == "license" and value in catalog.get("license_url", {}):
        message = f'{key}: "{value}" is a link; write the license name "{catalog["license_url"][value]}"'
    else:
        same = [name for name in known if name.casefold() == value.casefold()]
        close = same or difflib.get_close_matches(value, known, n=1)
        if close:
            message += f'; did you mean "{close[0]}"?'
        elif key == "schema":
            message += "; use " + " or ".join(f'"{name}"' for name in known)
        else:
            message += f"; {WHERE[key]}"
    return Problem(key, value, f"a known {key}", message, at)


def reference_problems(data, catalog):
    for key in ("organization", "license", "schema"):
        value = data.get(key)
        if key in catalog and nonblank_string(value):
            if problem := reference_problem(key, value, catalog):
                yield problem
    categories = data.get("category")
    if "category" in catalog and isinstance(categories, list):
        for index, item in enumerate(categories):
            if nonblank_string(item) and item.strip().casefold() != "uncategorized":
                if problem := reference_problem("category", item, catalog, f"category[{index}]"):
                    yield problem


def field_problems(data):
    title = data.get("title")
    if not nonblank_string(title):
        yield Problem("title", title, "a nonempty string")
    for key in STRING_FIELDS:
        value = data.get(key)
        if value is not None and not isinstance(value, str):
            yield Problem(key, value, "a string")
    for key in ("created", "modified", "metadata_modified"):
        value = data.get(key)
        if value is not None and not isinstance(value, (str, date)):
            yield Problem(key, value, "a date or string")
        elif isinstance(value, str) and (problem := date_problem(key, value)):
            yield problem
    period = data.get("time_period")
    if period is not None and not isinstance(period, str) and type(period) is not int:
        yield Problem("time_period", period, "a string or year")
    if "published" in data and not isinstance(data["published"], bool):
        yield Problem("published", data["published"], "true or false")

    categories = data.get("category")
    if not isinstance(categories, list) or not categories:
        yield Problem("category", categories, "a nonempty list of categories")
    else:
        for index, item in enumerate(categories):
            if not nonblank_string(item) or item.strip().casefold() == "uncategorized":
                yield Problem(f"category[{index}]", item, "a named category")

    if "tags" in data:
        tags = data["tags"]
        if isinstance(tags, list):
            for index, tag in enumerate(tags):
                if not isinstance(tag, str):
                    yield Problem(f"tags[{index}]", tag, "a string")
        else:
            yield Problem("tags", tags, "a list of strings")
    if "resources" in data:
        yield from resource_problems(data["resources"])


def resource_problems(resources):
    if not isinstance(resources, list):
        yield Problem("resources", resources, "a list")
        return
    for index, resource in enumerate(resources):
        field = f"resources[{index}]"
        if not isinstance(resource, dict):
            yield Problem(field, resource, "a mapping")
            continue
        for key in ("name", "url"):
            value = resource.get(key)
            if not nonblank_string(value):
                yield Problem(f"{field}.{key}", value, "a nonempty string")
        for key in ("format", "description"):
            value = resource.get(key)
            if value is not None and not isinstance(value, str):
                yield Problem(f"{field}.{key}", value, "a string")


def duplicate_keys(node, path=""):
    if isinstance(node, yaml.MappingNode):
        counts = {}
        for key, value in node.value:
            if not isinstance(key, yaml.ScalarNode):
                continue
            field = f"{path}.{key.value}" if path else key.value
            count = counts.get(key.value, 0) + 1
            counts[key.value] = count
            if count > 1:
                yield Problem(field, count, "specified only once")
            yield from duplicate_keys(value, field)
    elif isinstance(node, yaml.SequenceNode):
        for index, item in enumerate(node.value):
            yield from duplicate_keys(item, f"{path}[{index}]")


def split_front_matter(contents):
    """Return the front matter as YAML, and the lines after its closing delimiter."""
    lines = contents.split("\n")
    if not OPENING.fullmatch(lines[0].removesuffix("\r")):
        raise InvalidFrontMatter("the opening --- of the front matter must be the first line", 1)
    for closing, line in enumerate(lines[1:], start=1):
        if CLOSING.fullmatch(line.removesuffix("\r")):
            break
    else:
        raise InvalidFrontMatter("the front matter has no closing --- line")

    # Keep the opening delimiter so YAML diagnostics use Markdown line numbers.
    return "\n".join(lines[:closing]) + "\n", lines[closing + 1:]


def field_nodes(node, path=""):
    """Yield (field, line, node) for every key and list item."""
    if isinstance(node, yaml.MappingNode):
        for key, value in node.value:
            if isinstance(key, yaml.ScalarNode):
                field = f"{path}.{key.value}" if path else key.value
                yield field, key.start_mark.line + 1, value
                yield from field_nodes(value, field)
    elif isinstance(node, yaml.SequenceNode):
        for index, item in enumerate(node.value):
            field = f"{path}[{index}]"
            yield field, item.start_mark.line + 1, item
            yield from field_nodes(item, field)


def problems_in(contents, catalog=None):
    source, after = split_front_matter(contents)
    try:
        # Use libyaml, as Psych does, to read legacy front matter with tabs.
        for event in yaml.parse(source, Loader=yaml.CSafeLoader):
            if isinstance(event, yaml.AliasEvent):
                raise InvalidFrontMatter(
                    "YAML aliases (*name) are not supported in front matter", event.start_mark.line + 1
                )
        loader = yaml.CSafeLoader(source)
        try:
            node = loader.get_single_node()
            if not isinstance(node, yaml.MappingNode):
                raise InvalidFrontMatter("front matter must be a YAML mapping")
            # PyYAML's construction can change mapping nodes when applying merges.
            duplicates = list(duplicate_keys(node))
            lines = {}
            for field, line, value in field_nodes(node):
                lines[field] = line
                if isinstance(value, yaml.ScalarNode) and value.tag == "tag:yaml.org,2002:timestamp":
                    try:
                        loader.construct_yaml_timestamp(value)
                    except ValueError as error:
                        raise InvalidFrontMatter(
                            f'{field}: "{value.value}" is not a real date ({error})', line
                        ) from error
            data = loader.construct_document(node)
        finally:
            loader.dispose()
    except InvalidFrontMatter:
        raise
    except yaml.YAMLError as error:
        raise yaml_error(error) from error
    except (ValueError, OverflowError) as error:
        raise InvalidFrontMatter(str(error)) from error
    if not isinstance(data, dict):
        raise InvalidFrontMatter("front matter must be a YAML mapping")
    missing = [Problem(key, None, "present",
                       f'{key} is missing; every dataset has this field, so add a "{key}:" line')
               for key in REQUIRED if key not in data]
    # A missing title or category is reported once, as missing.
    fields = [problem for problem in field_problems(data)
              if problem.field in data or problem.field not in REQUIRED]
    references = reference_problems(data, catalog) if catalog else ()
    problems = [replace(problem, line=line_of(lines, problem.at or problem.field))
                for problem in (*missing, *fields, *duplicates, *references)]
    body = next((index for index, line in enumerate(after) if line.strip()), None)
    if body is not None:
        problems.append(Problem("body", None, "empty", (
            "dataset pages take all their content from the front matter fields above, so text after "
            "the closing --- is never shown; move it into the notes field, or delete it"),
            line=source.count("\n") + 2 + body))
    return problems


def line_of(lines, field):
    # A missing field is reported at the item that should contain it.
    while field not in lines:
        parent = re.sub(r"(?:\.[^.[]*|\[\d+\])$", "", field)
        if parent == field:
            return None
        field = parent
    return lines[field]


def validate(path, catalog=None):
    return [str(problem) for problem in check(path, catalog)]


def check(path, catalog=None):
    """Return the file's problems; each has a message and, when known, a line."""
    if path.is_symlink() or not path.is_file():
        return [InvalidFrontMatter("expected a regular dataset file")]
    try:
        return problems_in(path.read_bytes().decode("utf-8"), catalog)
    except InvalidFrontMatter as error:
        return [error]
    except UnicodeError:
        return [InvalidFrontMatter("the file is not saved as UTF-8 text")]
    except OSError as error:
        return [InvalidFrontMatter(str(error))]


def looks_like_dataset(path):
    try:
        lines = path.read_bytes().decode("utf-8").split("\n")
    except (OSError, UnicodeError):
        return False
    if not OPENING.fullmatch(lines[0].removesuffix("\r")):
        return False
    for line in lines[1:]:
        if CLOSING.fullmatch(line.removesuffix("\r")):
            break
        if DATASET_KEY.match(line):
            return True
    return False


def ignored_by_jekyll(path):
    return path.name.startswith((".", "_", "#")) or path.name.endswith("~")


def placement_problem(path):
    """Say why a file cannot be a catalog dataset where it is, or return None."""
    if path.is_absolute() and path.is_relative_to(Path.cwd()):
        path = path.relative_to(Path.cwd())
    target = f"{DATASETS}/{path.stem}.md"
    if path.parts[:1] == (DATASETS,):
        if ignored_by_jekyll(path):
            return (f"only dataset files belong in {DATASETS}/, and the site skips files named like this "
                    f"one; remove it from the pull request")
        if len(path.parts) == 2 and path.suffix == ".md":
            return None
        if path.suffix.lower() in MARKDOWN:
            return f"dataset files go directly in {DATASETS}/ and end in .md; move it to {target}"
        return (f"only dataset files ending in .md belong in {DATASETS}/; remove this file, "
                f"or if it is a dataset, rename it to {target}")
    if path.suffix.lower() in MARKDOWN and looks_like_dataset(path):
        return (f"this looks like a dataset, but dataset files only appear in the catalog "
                f"from the {DATASETS}/ folder; move it to {target}")
    return None


def catalog_paths():
    """Return every file in _datasets/, then any dataset-shaped Markdown file outside it."""
    # Ask git for the files, so node_modules/, _site/ and other ignored files are skipped.
    listed = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False)
    if listed.returncode != 0:
        print(f"not a git checkout; checking {DATASETS}/ only", file=sys.stderr)
        return sorted(path for path in Path(DATASETS).rglob("*") if path.is_file())
    files = sorted({Path(os.fsdecode(name)) for name in listed.stdout.split(b"\0") if name})
    files = [path for path in files if path.is_file() or path.is_symlink()]
    return ([path for path in files if path.parts[0] == DATASETS]
            + [path for path in files if path.parts[0] != DATASETS and not ignored_by_jekyll(path)
               and placement_problem(path)])


def main(args):
    paths = [Path(name) for name in args] if args else catalog_paths()
    catalog = load_catalog()
    annotate = os.environ.get("GITHUB_ACTIONS") == "true"
    failed = False
    for path in paths:
        misplaced = placement_problem(path)
        problems = [InvalidFrontMatter(misplaced)] if misplaced else check(path, catalog)
        for problem in sorted(problems, key=lambda problem: problem.line or 0):
            line = problem.line
            message = problem.message if isinstance(problem, InvalidFrontMatter) else str(problem)
            print(f"{path}, line {line}: {message}" if line else f"{path}: {message}", file=sys.stderr)
            if annotate:
                location = f"file={escape(path.as_posix(), True)}" + (f",line={line}" if line else "")
                print(f"::error {location}::{escape(message)}")
            failed = True
    print(f"Checked {len(paths)} dataset file(s).")
    if failed:
        print("Fix the lines named above and push again. To check on your computer first, run\n"
              "pip install PyYAML, then python3 scripts/python/validate_datasets.py from the repository folder.",
              file=sys.stderr)
    return int(failed)


def escape(text, attribute=False):
    """Escape text for a GitHub Actions workflow command."""
    text = text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    return text.replace(":", "%3A").replace(",", "%2C") if attribute else text


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
