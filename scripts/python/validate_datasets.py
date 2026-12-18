"""Check YAML front matter used to render dataset pages and catalog feeds."""

import os
import re
import subprocess
import sys
from dataclasses import dataclass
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
# Jekyll's default markdown_ext; _config.yml does not override it.
MARKDOWN = (".md", ".markdown", ".mkdown", ".mkdn", ".mkd")
# Every dataset sets at least one of these; no other page in the site does.
DATASET_KEY = re.compile(r"(?:resources|organization|category)[ \t]*:", re.MULTILINE)


@dataclass(frozen=True)
class Problem:
    field: str
    value: object
    expected: str

    def __str__(self):
        return f"{self.field} must be {self.expected}"

    def signature(self):
        return self.field, value_signature(self.value), self.expected


class InvalidFrontMatter(ValueError):
    pass


def value_signature(value):
    # Python considers True, 1 and 1.0 equal. A change between YAML types
    # must not inherit an error from the base file, even inside a list or map.
    if isinstance(value, dict):
        value = frozenset((value_signature(k), value_signature(v)) for k, v in value.items())
        return dict, value
    if isinstance(value, (list, tuple)):
        return type(value), tuple(value_signature(item) for item in value)
    if isinstance(value, set):
        return set, frozenset(value_signature(item) for item in value)
    return type(value), value


def nonblank_string(value):
    return isinstance(value, str) and bool(value.strip())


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


def problems_in(contents):
    lines = contents.split("\n")
    if not OPENING.fullmatch(lines[0].removesuffix("\r")):
        raise InvalidFrontMatter("expected opening --- on line 1")
    for closing, line in enumerate(lines[1:], start=1):
        if CLOSING.fullmatch(line.removesuffix("\r")):
            break
    else:
        raise InvalidFrontMatter("missing closing front matter delimiter")

    # Keep the opening delimiter so YAML diagnostics use Markdown line numbers.
    source = "\n".join(lines[:closing]) + "\n"
    try:
        # Use libyaml, as Psych does, to read legacy front matter with tabs.
        for event in yaml.parse(source, Loader=yaml.CSafeLoader):
            if isinstance(event, yaml.AliasEvent):
                raise InvalidFrontMatter(
                    f"YAML aliases are not supported in front matter (line {event.start_mark.line + 1})"
                )
        loader = yaml.CSafeLoader(source)
        try:
            node = loader.get_single_node()
            if not isinstance(node, yaml.MappingNode):
                raise InvalidFrontMatter("front matter must be a YAML mapping")
            # PyYAML's construction can change mapping nodes when applying merges.
            duplicates = list(duplicate_keys(node))
            data = loader.construct_document(node)
        finally:
            loader.dispose()
    except InvalidFrontMatter:
        raise
    except (yaml.YAMLError, ValueError, OverflowError) as error:
        raise InvalidFrontMatter(str(error)) from error
    if not isinstance(data, dict):
        raise InvalidFrontMatter("front matter must be a YAML mapping")
    return [*field_problems(data), *duplicates]


def validate(path, base=None):
    if path.is_symlink() or not path.is_file():
        return ["expected a regular dataset file"]
    try:
        problems = problems_in(path.read_bytes().decode("utf-8"))
    except (InvalidFrontMatter, OSError, UnicodeError) as error:
        return [str(error)]

    if base and problems:
        previous = subprocess.run(
            ["git", "show", f"{base}:{path.as_posix()}"], capture_output=True, check=False,
        )
        if previous.returncode == 0:
            try:
                existing = {problem.signature() for problem in problems_in(previous.stdout.decode("utf-8"))}
            except (InvalidFrontMatter, UnicodeError):
                # An unreadable base cannot exempt any errors in the current file.
                existing = set()
            problems = [problem for problem in problems if problem.signature() not in existing]
    return [str(problem) for problem in problems]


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
        if path.suffix.lower() in MARKDOWN:
            return None
        return f"dataset files must end in .md; rename it to {path.parent.as_posix()}/{path.stem}.md"
    if path.suffix.lower() in MARKDOWN and looks_like_dataset(path):
        return (f"this looks like a dataset, but dataset files only appear in the catalog "
                f"from the {DATASETS}/ folder; move it to {target}")
    return None


def changed_files(base):
    """Return the datasets changed since base, and the files added outside them."""
    diff = subprocess.run(
        ["git", "diff", "--name-status", "--no-renames", "--diff-filter=AMT", "-z", base, "HEAD"],
        stdout=subprocess.PIPE, check=False,
    )
    if diff.returncode != 0:
        return None
    fields = [os.fsdecode(name) for name in diff.stdout.split(b"\0") if name]
    datasets, added = [], []
    for status, name in zip(fields[::2], fields[1::2]):
        path = Path(name)
        if ignored_by_jekyll(path):
            continue
        if path.parts[0] == DATASETS:
            datasets.append(path)
        elif status == "A" and path.suffix.lower() in MARKDOWN:
            added.append(path)
    return datasets, added


def main(args):
    base = None
    if args and args[0] == "--changed-since":
        if len(args) != 2:
            print("usage: --changed-since BASE", file=sys.stderr)
            return 1
        base = args[1]
        changed = changed_files(base)
        if changed is None:
            print("unable to list changed datasets", file=sys.stderr)
            return 1
        datasets, added = changed
        paths = datasets + [path for path in added if placement_problem(path)]
    elif args:
        paths = [Path(name) for name in args]
    else:
        paths = sorted(
            path for path in Path(DATASETS).rglob("*")
            if path.is_file() and not ignored_by_jekyll(path)
        )

    failed = False
    for path in paths:
        misplaced = placement_problem(path)
        for message in [misplaced] if misplaced else validate(path, base):
            print(f"{path}: {message}", file=sys.stderr)
            failed = True
    print(f"Checked {len(paths)} dataset file(s).")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
