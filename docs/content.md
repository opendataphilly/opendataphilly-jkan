# Adding and editing content

## How content is organized

Editable JKAN content comprises datasets and organizations, and these live in the following directories:
- `_datasets`
- `_organizations`

## Adding content

In order to add an organization, for example, you just need to create a new markdown file under `_organizations` and fill it with YAML following the schema of the sample organization.

Datasets work the same way, but their front matter is TOML between `+++` lines and is checked against a schema. See [Adding and editing datasets](datasets.md) for the template and the checks.

### Organization template

```
---
description: Put an organization description here
logo: Optionally, include a path or url for a logo image (e.g. img/organizations/somelogo.jpg)
schema: default
title: Organization name
---
```

## Editing content

Editing is similarly just a matter of editing an existing markdown file.

## Test before posting a PR

Please test your changes locally before submitting a pull request. See the instructions for [running locally](running-locally.md), and make sure that any datasets or organizations that you create or edit look how you expect!

Routes to check:
- http://localhost:4000/organizations/new-or-edited-organization
- http://localhost:4000/datasets/new-or-edited-dataset
