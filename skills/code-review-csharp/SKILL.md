---
name: code-review-csharp
description: >-
  Review a C# or .NET patch for concrete correctness, lifetime, asynchronous execution and compatibility problems. Use for pull requests, diffs and focused reviews of existing code.
metadata:
  origin: original
---

# C# Code Review

## Establish the contract

Read the diff, affected callers, tests and nearest project file. Check target frameworks, nullable settings, language version and package versions. Identify which inputs, outputs, exceptions and side effects callers rely on. Keep the review read-only unless edits were requested.

## Trace each changed path

1. Follow one successful call, one empty or missing input and one failure after the first side effect. Compare return values, state and exceptions with the contract.
2. For each task, identify who awaits it, where exceptions surface and whether cancellation reaches the underlying operation. Check for shared mutable state across awaits and concurrent calls.
3. For each resource, identify its owner and last use. Follow deferred LINQ queries, streams and background work beyond the lifetime of the creating scope. Check early returns and exception paths for cleanup.
4. For database code, count queries for one item and many items. Check where enumeration occurs, whether a retry duplicates writes and which writes share a transaction.
5. For public changes, inspect a real caller and a serialized example. Check nullability, overload selection, default values and wire names.

## Confirm and report

For a suspected defect, give the smallest triggering input or event ordering. Check existing guards and tests before reporting. If execution is appropriate, use the project's test command with a focused filter such as `dotnet test <project> --filter FullyQualifiedName~<test>`. State which checks actually ran.

Lead with findings ordered by impact. Give the file and line, trigger, observed or predicted consequence, smallest correction and regression test. Separate unanswered questions from confirmed findings. If none are confirmed, state the remaining coverage gaps.

Example finding — A method returns `context.Orders.Where(...)` from inside a `using` block. The caller enumerates after disposal. Materialize inside the scope if the contract permits it, then test enumeration after the method returns.
