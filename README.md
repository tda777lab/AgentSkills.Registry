# AgentSkills.Registry

**[Open the skill catalog ↗](https://agent-skills-registry.vesialou-doc.workers.dev/)**

Browse reusable instructions for AI agents, copy a skill into your workflow,
or check whether its original author has updated it.

## Try it with Humanizer

Find **Humanizer** in the [catalog](https://agent-skills-registry.vesialou-doc.workers.dev/) and click the copy icon.
Paste the instructions into your AI chat, then add a request like this one.

> Rewrite this release note in plain English. Keep the numbers and the deadline.
>
> We are thrilled to announce that our enhanced export experience now
> supports 50,000 rows per file. The previous limit of 10,000 rows will
> remain in effect for legacy accounts until June 30.

**Example output**

> You can now export 50,000 rows per file. Legacy accounts keep the
> 10,000-row limit until June 30.

## Using a skill in an agent

The copy button copies only `SKILL.md`. If a skill uses scripts, templates
or reference files, download its entire folder from [skills/](skills/).
Review the instructions, dependencies and license before using it.

## Sources and versions

Each folder follows the [Agent Skills specification](https://agentskills.io/specification).
Its `metadata.json` records the local version, original repository and exact
upstream commit. Git keeps the history of earlier copies.

[Metadata guide](docs/metadata.md) · [JSON Schema](schemas/metadata.schema.json)
