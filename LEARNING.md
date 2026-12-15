# What does a missing column description tell us?

**A ten-minute exercise in reading a data dictionary.** This lesson concerns the optional metadata companion added in the Albertito-AI fork. All examples are fictional. You can work entirely in a browser without creating or querying a database.

## Reconcile the names

The [example input](atlas_assist/README.md) supplies three column names. Its descriptions refer to two names. Before reading the final column of this table, decide which entries you would ask the author to check.

| Name | In the supplied column list? | Description provided? | Finding |
| --- | --- | --- | --- |
| `id` | Yes | Yes | A description is present |
| `region` | Yes | No | Missing |
| `entries` | Yes | No | Missing |
| `regions` | No | Yes | Stale name, possible match to `region` |

The [comparison routine](atlas_assist/domain.py) first looks for exact names with non-blank descriptions. It then looks for a close spelling among the unexplained columns. Removing the final “s” sounds plausible. It might also attach an old description of a group of regions to a new field containing just one. Ask what a row represents before editing the dictionary.

## Try another inventory

A club supplies two columns, `event` and `entries`. Its dictionary describes `event` twice, once as “Meeting code” and once as “Race title”. The description of `entries` contains only spaces. The site supplies a source address and the table supplies a source name. No licence fields are supplied anywhere.

1. Which names appear under `duplicate_descriptions`, `missing_or_blank` and `stale`?
2. Which source levels will the companion retain? What can the reviewer infer about the licence?
3. A committee wants to publish the number of competitors. What question would you ask about `entries` first?

<details>
<summary>Check your answers</summary>

1. The duplicate is `event`. At least one non-blank description exists for it. Only `entries` is missing or blank. No name is stale. The two meanings of `event` still need an explanation.
2. Both site and table are retained. The output lists `license` in `absent_at_all_levels`. That describes the supplied fields. Any applicable terms need a separate check.
3. Does one person entering several races contribute one entry or several? A count of entries alone cannot answer that question.

</details>

Inspect the [fork's test cases](atlas_assist/check_domain.py) for the spelling suggestion, duplicate handling and multiple attribution levels. These tests check supplied metadata. They leave the accuracy of descriptions, the live database and the validity of external links open.
