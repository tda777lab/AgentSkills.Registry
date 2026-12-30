---
name: systematic-debugging
description: >-
  Isolate the cause of a software failure, regression or intermittent test by comparing failing and passing runs. Use when a symptom is known but the cause is uncertain.
metadata:
  origin: original
---

# Systematic Debugging

## Establish a failing case

1. Write down the input, expected result, observed result and first known failure. Record the revision, runtime, configuration and exact command. Redact secrets.
2. Reproduce in a disposable environment. Keep one passing input or known-good revision as a control. Reduce the failing input one dimension at a time until further reduction removes the symptom.
3. For an intermittent failure, record failures per attempt, seed, order and concurrency. Keep the same trial count and conditions for the comparison.

## Locate the first divergence

Trace one request through its boundaries. Compare the input and output at a midpoint in the passing and failing traces. If the midpoint agrees, move downstream. Otherwise move upstream. Repeat until two adjacent observations bracket the failure.

List competing causes. For each, predict one observation that would distinguish it from the others. Run the cheapest reversible experiment first. Record the prediction and result before changing another variable.

For example, if an invoice total doubles, compare the line IDs before and after the database join. Repeated IDs first appearing after the join point to row multiplication. Unique IDs with doubled amounts point toward arithmetic or conversion.

## Verify the explanation

If a fix is requested, capture the failing case in a regression test, change the responsible code and rerun the case and control. Where practical, remove the change in an isolated copy and confirm the failure returns. Repeat intermittent trials under the original conditions.

Report the reproduction command, first divergence, evidence for the cause, fix and test results. If reproduction fails, label the cause unconfirmed and specify the next observation needed.
