# Adding and editing datasets

Each dataset is one Markdown file in `_datasets/`, as before. The site,
its URLs, `data.json` and the search index work the same way. What
changed is the block at the top of each file: it is now TOML between
`+++` lines instead of YAML between `---` lines.

```toml
+++
area_of_interest = "City of Philadelphia"
category = ["Transportation"]
license = "City of Philadelphia License"
metadata_modified = "2026-12-16"
notes = "This becomes the description on the dataset page."
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "bus-shelters"
title = "Bus Shelters"

[[resources]]
description = ""
format = "CSV"
name = "Bus Shelters (CSV)"
url = "https://example.org/bus-shelters.csv"
+++
```

- `slug` must match the file name (`_datasets/bus-shelters.md`). It is also
  the page address: `/datasets/bus-shelters/`.
- Each `[[resources]]` block is one download link. Add another block for
  another link.
- Text goes in double quotes. Lists go in square brackets.
- Dates are text in quotes, `"YYYY-MM-DD"`. `modified` may also be a
  repeat interval such as `"R/P1D"` (daily).

The full list of fields and allowed values is in
`_data/schemas/dataset.schema.json`.

## Editing in the GitHub web interface

This still works. Open the file in `_datasets/`, click the pencil, change
the value between the quotes, and open a pull request.

## Editing from the command line

The catalog is also a [gitsheets](https://www.npmjs.com/package/gitsheets)
sheet, set up in `.gitsheets/datasets.toml`. After `npm install` you can
use it to read and change records. Every change is checked against the
schema before it is written, and only the fields you change show up in the
diff.

```sh
# Change one field on one dataset (other fields are left alone)
npx gitsheets upsert datasets --patch '{"slug": "bus-shelters", "modified": "2026-12-16"}'

# Show a dataset
npx gitsheets read datasets bus-shelters

# Check one file you edited by hand; --fix tidies spacing and key order
npx gitsheets check datasets _datasets/bus-shelters.md --fix
```

`upsert` makes a commit on your current branch for you. It does not update
the files in your working folder, so run `git checkout HEAD -- _datasets`
afterwards to see the change there.

## What CI tells you

The `datasets` job in `.github/workflows/ci.yml` runs on every pull request:

- **Fails** when a dataset breaks a rule, with one line per problem, for
  example
  `bus-shelters: category.0: "Transit" is not one of "Arts / Culture / History", ...`.
  Run the same check locally with
  `npx gitsheets contracts test datasets --against _data/schemas/dataset.schema.json`.
- **Warns** (does not fail) when a file is valid but not in the standard
  layout. Fix it with the `check --fix` command above, or leave it; a
  maintainer can tidy every file at once with `npx gitsheets normalize datasets`.
- **Fails** when someone adds an organization, category, license or area
  without updating the schema. Fix with
  `uv run scripts/python/sync_dataset_schema.py` and commit both changed files.

## Previewing locally

Nothing changes: `bundle install`, then `bundle exec jekyll serve`. The
plugin in `_plugins/toml_front_matter.rb` lets Jekyll read the TOML block.

## Trade-offs

This adds a second front matter format to a Jekyll site, an 84-line Ruby
plugin (about 50 lines of code) that patches how Jekyll reads files (Jekyll has no official hook for
this, so a future Jekyll release could break it), and a Node dev dependency
for the checks. Contributors who know YAML have to learn a little TOML, and
the GitHub web editor does not check TOML as you type. Decap CMS
(`editor/`) is still set up for YAML and would need changes before it is
used with these files. The Python importers in `import/` still write YAML
files; the site reads those too, but the checks treat them as invalid until
they are converted, so the importers should move to writing through
gitsheets. In return the project gets one schema enforced in CI, files with
a single canonical layout, and scripted edits that change only the fields
they mean to change.
