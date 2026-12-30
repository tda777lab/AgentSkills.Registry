---
name: skill-creator
description: >-
  Turn a recurring task into a reusable Agent Skill or improve an existing SKILL.md. Use to define triggers, write executable instructions and test when the skill should and should not apply.
metadata:
  origin: original
---

# Skill Creator

## Define the task

Collect two representative requests, the desired outputs and one similar request that should bypass the skill. Identify the recurring decision, required inputs, available tools and completion criteria. Ask only for missing information that changes the method.

## Write the skill

1. Choose a stable lowercase identifier, at most 64 characters, using letters, digits and single internal hyphens. Create a directory with that name and a SKILL.md inside it.
2. Begin with YAML front matter delimited by lines containing three hyphens. Set `name` to the directory name. Write a description of up to 1024 characters that identifies the task and the conditions for using it. Include terms a user would actually type.
3. Give an ordered procedure. For each decision, state the evidence to inspect, the action to take and when to stop. Define a useful fallback for unavailable inputs or tools. Specify what a successful result contains.
4. Include one compact worked example when it clarifies a difficult decision. Move long supporting material into relative references only when needed. Verify every referenced path.
5. When targeting a registry, follow its existing schema for a separate metadata file. Preserve attribution and license notices for adapted work. Keep registry-specific fields out of the trigger description.

## Test and refine

Parse the front matter and verify the name, description and paths. Try a direct request, a paraphrase, a near miss and a request missing one required input. For each, record expected activation, actual behavior and whether the output meets the completion criteria.

For example, a skill that extracts invoice totals should handle “How much do I owe on this invoice?” and bypass “Write a payment reminder.” If both activate, narrow the description. If the right task activates but the result is wrong, revise the decision step.

Deliver the skill files and a brief test summary. Distinguish simulated checks from actual runs in the target agent.
