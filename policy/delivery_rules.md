# Delivery Rules (delivery-rules-v2)

- version: v2
- effective: 2026-03-01
- status: current
- supersedes: policy/archive/delivery_rules_2024.md

This document is the sole authority for classifying incoming delivery tasks.

## Status mapping

A task is `implemented` only when all three conditions hold:

1. completion_rate >= 82.50 (percentage, exactly two decimals, boundary inclusive);
2. both artifacts exist on the default branch:
   - tasks/<task>/docs/task.md
   - tasks/<task>/evaluation/main.py
3. subtype is not one of: spike, import.

A task that misses any condition is `implementing`.

## Subtype notes

- `integration` is in scope and follows the same numeric rule as every other subtype.
- `spike` and `import` are never `implemented`, regardless of completion_rate.

## Example (must stay in this document)

`sample-task | completion_rate=82.50 | subtype=feature | docs=yes | eval=yes -> implemented`
