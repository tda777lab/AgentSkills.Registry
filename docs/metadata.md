# Registry metadata 1.0.0

A registry entry is one directory, `skills/<skill-id>/`. Keep the instructions
in [SKILL.md](https://agentskills.io/specification) and registry data in a
sibling [metadata.json](../schemas/metadata.schema.json). Both are UTF-8.
Read the name and description from the YAML front matter at display time.
Visibility comes exclusively from the repository that contains the entry.
Reject unknown fields, including visibility, name and description.

## Required fields

| Field | Rule |
| --- | --- |
| schemaVersion | Exact schema release, currently `1.0.0`. Migrate deliberately when the schema changes. |
| id | Stable catalog key across repositories. Match the directory and YAML name. Use 1–64 lowercase ASCII letters, digits and internal single hyphens. Reserve a new ID for a different skill. |
| version | Local [SemVer 2.0.0](https://semver.org/) release, independent of upstream and schema versions. |
| origin | `own` or `third-party`. |
| upstream | Null for own work. For a third-party copy, supply the object below. |
| locallyModified | False for own work. For imports, true when the skill files differ from the pinned source. Ignore the registry sidecar when comparing. |
| license | SPDX expression when available, otherwise a documented license reference or NOASSERTION if unknown. Preserve license files and notices. This field does not grant rights. |
| languages | Unique nonempty list of skill languages. Use lowercase two- or three-letter codes with optional script and region, e.g. en, pt-BR, zh-Hant. |
| categories | Unique nonempty list of lowercase hyphenated slugs, e.g. data-analysis. |

## Upstream snapshot

| Field | Rule |
| --- | --- |
| repository | HTTPS repository URL without credentials, query or fragment. |
| path | Repository-relative directory using forward slashes, or `.` for the root. |
| refType, ref | `branch` or `tag` and the corresponding short name, e.g. main or v2.0. |
| version | Source release label as published, or null if unavailable. |
| commit | Full 40-character lowercase Git SHA-1 of the resolved commit, including for annotated tags. |
| importedAt | Calendar date of the current snapshot import in UTC, YYYY-MM-DD. Keep it unchanged for purely local edits. |

The commit identifies the exact snapshot even when a branch moves.
The [own example](../examples/skills/demo-heading/metadata.json) and
[third-party example](../examples/skills/demo-list/metadata.json) are
synthetic. The URL, commit and license values are illustrative.

## Version history

Define compatibility by the skill's documented inputs, required tools and
output contract. Bump MAJOR for incompatible changes, MINOR for compatible
features and PATCH for compatible fixes. Start stable releases at 1.0.0.
Use a prerelease suffix for previews. Build metadata does not change precedence.
Never reuse a published version for different skill content.

Commit the skill changes and metadata together. For a new source snapshot,
refresh upstream fields, review local differences and choose the local
version by impact. Catalog-only corrections can keep the local version.
Keep one directory per ID. Inspect history from the repository root with
`git log -- skills/<skill-id>/` and recover a previous record with
`git show <commit>:skills/<skill-id>/metadata.json`.

## Validation

Use Python 3.10+ and install dependencies in a virtual environment.

```sh
python3 -m pip install 'jsonschema[format]>=4.18,<5' 'PyYAML>=6,<7'
python3 tests/validate.py
```

The script uses JSON Schema Draft 2020-12 with format checks enabled.
It validates the schema, exercises positive and negative fixtures, then checks
each immediate skill directory. Pass multiple skills directories to check ID
uniqueness across them. Example IDs are excluded from the live catalog.

The script checks required front matter, directory identity and nonempty
instructions. It does not execute skills, contact upstream, verify license
rights or compare versions against Git history. Review those separately.
