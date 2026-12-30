---
name: minimal-change
description: >-
  Implement a narrowly scoped fix or feature while preserving unrelated behavior, interfaces and user edits. Use when the user requests a small patch or the change must be easy to review.
metadata:
  origin: original
---

# Minimal Change

## Set the boundary

Turn the request into one observable before-and-after example. List the behavior that must stay unchanged. Inspect the working tree and relevant diff before editing. Treat existing edits as user work and preserve them.

## Choose the smallest complete fix

1. Trace the example from the entry point to the first decision that produces the wrong result. Check callers of that decision.
2. Compare a local fix with a shared fix. Change shared logic only when all affected callers require the same rule. Prefer existing helpers and conventions.
3. Write a focused regression case or record a repeatable manual check. Verify the old behavior first when possible.
4. Edit only the necessary lines and directly related tests. Avoid unrelated renames, formatting, dependency upgrades and speculative options. If the fix requires a broader contract change, explain the impact before expanding the scope.

For example, if a form should accept a zero discount, test zero, a missing value and a positive discount. Replace the specific truthiness check with an explicit missing-value check. Preserve any separate negative-value restriction.

## Audit the patch

Run the target check, a neighboring unchanged case and relevant existing tests. Inspect the final diff hunk by hunk. Remove only your own incidental changes. Every remaining hunk should implement the requested behavior or verify it.

Summarize what changed, what stayed the same and which checks passed. Identify any verification you could not perform.
