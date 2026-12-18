"""Check that a pull request changing datasets changes nothing but catalog files.

Usage: python3 scripts/python/check_pr_scope.py BASE HEAD
In CI, on the merge commit GitHub makes for a pull request: check_pr_scope.py HEAD^1 HEAD
"""

import os
import subprocess
import sys


DATASETS = "_datasets/"
ALLOWED = (DATASETS, "_organizations/", "img/organizations/")


def out_of_scope(paths):
    """Return the paths a dataset pull request may not change; none if it changes no dataset."""
    if not any(path.startswith(DATASETS) for path in paths):
        return []
    return sorted(path for path in paths if not path.startswith(ALLOWED))


def changed_paths(base, head):
    # --no-renames lists both sides of a rename, so moving a file in or out of _datasets/ counts.
    listed = subprocess.run(["git", "diff", "--name-only", "--no-renames", "-z", base, head],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if listed.returncode != 0:
        raise RuntimeError(os.fsdecode(listed.stderr).strip())
    return [os.fsdecode(name) for name in listed.stdout.split(b"\0") if name]


def escape(text, attribute=False):
    """Escape text for a GitHub Actions workflow command."""
    text = text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    return text.replace(":", "%3A").replace(",", "%2C") if attribute else text


def main(args):
    if len(args) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        paths = changed_paths(*args)
    except RuntimeError as error:
        print(f"could not list the changed files: {error}", file=sys.stderr)
        return 1
    others = out_of_scope(paths)
    annotate = os.environ.get("GITHUB_ACTIONS") == "true"
    message = ("this pull request changes datasets, so it may only change files in "
               "_datasets/, _organizations/ and img/organizations/; "
               "move this change to its own pull request")
    for path in others:
        print(f"{path}: {message}", file=sys.stderr)
        if annotate:
            print(f"::error file={escape(path, True)}::{escape(message)}")
    print(f"Checked {len(paths)} changed file(s).")
    if others:
        print("Dataset changes and changes to code or process are reviewed separately. Keep the dataset\n"
              "changes here, and open another pull request for the files named above.", file=sys.stderr)
    return int(bool(others))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
