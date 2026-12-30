---
name: technical-fact-check
description: >-
  Verify technical claims in documentation, answers or specifications against primary sources and reproducible observations. Use when version, platform, configuration or date could change the answer.
metadata:
  origin: original
---

# Technical Fact Check

## Split and scope

Quote or paraphrase each independently testable claim. Record the exact product, edition, version, operating system, configuration and date that matter. Separate claims about defaults from claims about what is possible.

## Collect evidence

1. Choose the authority for each question. Use the relevant standard for a protocol requirement, versioned vendor documentation for supported behavior and a controlled observation for the installed system.
2. Open the source and find the exact section supporting the claim. Record a stable URL, section, version and date. Check release notes for changes and exceptions. Trace secondary summaries back to their primary source.
3. When useful, run a small read-only comparison with one variable changed. Record the command, environment, expected result and actual output. Never present an unexecuted example as an observation.
4. Resolve conflicts by comparing scope, dates and terminology. Distinguish an implementation quirk from a documented guarantee. If sources are unavailable, specify what remains unknown.

## Decide and correct

Assign each claim one verdict: **Supported**, **Contradicted**, **Conditional** or **Unverified**. Give the shortest accurate replacement and put supporting evidence beside it. For multiple claims, use columns for claim, verdict, correction and evidence.

Example — A service listening on port 8443 does not establish that 8443 is the product default. Check the effective configuration for an override and the documentation for that release. Report the observed port and the documented default separately.
