# AgentSkills.Registry

This repository stores public [Agent Skills](https://agentskills.io/specification)
and their Git history. Browse [Humanizer](skills/humanizer/) and its
[original license](skills/humanizer/LICENSE).

Each `skills/<skill-id>/` directory contains the instructions in `SKILL.md`,
a `metadata.json` record and any supporting files. The record identifies the
local version and, for imports, the source repository, path, ref, version and
exact commit. See the [metadata guide](docs/metadata.md) and
[JSON Schema](schemas/metadata.schema.json).

## Maintenance and planned catalog

All imports, edits and updates go through ChatGPT with GitHub Connector.
Git preserves earlier versions of each skill in the same directory.

The planned Cloudflare catalog will be read-only. Its four controls will be
**Copy Skill**, **Open Source**, **Update Available** and **Copy Update Prompt**.
The update indicator will compare the saved `SKILL.md` with the original at
the recorded upstream ref. Copying a prompt will leave the repository unchanged.
