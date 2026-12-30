# AgentSkills.Registry

A public catalog of [Agent Skills](https://agentskills.io/specification).

Each skill lives in `skills/<skill-id>/`. Its `SKILL.md` starts with YAML
front matter containing a `name` matching the directory and a `description`
of what the skill does and when to use it. Optional resources belong in
`scripts/`, `references/`, or `assets/` inside the skill directory.

To use a skill, review its instructions, scripts and license, then copy
the entire skill directory into a skills location supported by your agent.

## Registry metadata

Each skill also carries a [metadata.json](docs/metadata.md) validated by
[the shared schema](schemas/metadata.schema.json). The two synthetic
[examples](examples/skills/) are outside the catalog.

Run `python3 tests/validate.py` from this repository after installing the
[validation dependencies](docs/metadata.md#validation).
