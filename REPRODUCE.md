# Datasette companion · Reproducibility exercise

**A column is renamed between two exports. Is a missing facet really a zero result?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/datasette/tree/62bf5fd1f6facaf0bfb8e98799cbb07d77bdb57b). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Compare field names and types against the exported metadata before using the filter. Reconcile the row count with the source table.

**Boundary of the conclusion**
Record schema drift before interpreting missing values.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/datasette/blob/62bf5fd1f6facaf0bfb8e98799cbb07d77bdb57b/README.md)
- [docs/getting_started.rst](https://github.com/Albertito-AI/datasette/blob/62bf5fd1f6facaf0bfb8e98799cbb07d77bdb57b/docs/getting_started.rst)
- [docs/facets.rst](https://github.com/Albertito-AI/datasette/blob/62bf5fd1f6facaf0bfb8e98799cbb07d77bdb57b/docs/facets.rst)
- [docs/csv_export.rst](https://github.com/Albertito-AI/datasette/blob/62bf5fd1f6facaf0bfb8e98799cbb07d77bdb57b/docs/csv_export.rst)
- [docs/json_api.rst](https://github.com/Albertito-AI/datasette/blob/62bf5fd1f6facaf0bfb8e98799cbb07d77bdb57b/docs/json_api.rst)
- [docs/metadata.rst](https://github.com/Albertito-AI/datasette/blob/62bf5fd1f6facaf0bfb8e98799cbb07d77bdb57b/docs/metadata.rst)

## Compare the workflow

Compare the decision above with the upstream project at a recorded revision.

Use [simonw/datasette (upstream)](https://github.com/simonw/datasette) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correct decisions, number of manual lookups and time until the supporting record is found.
- **Scope** Compare the shared task only. A fork may add a companion that upstream does not supply.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
2e8db86098c9a04b0f2ff3a3b5538db987c5ccae04b5fb66816e38ddbffd6fba  README.md
3cd2928c0a28de216348df7e46a04b363f16272238f2e15fec896ad4db584191  docs/getting_started.rst
6c97de353edfd389f86ae66fe9a603bc6bb007bc5d285b5488f9730f914a8200  docs/facets.rst
727885e49fa2c4d01e60493bc9f6963d406482aa517e5841b9a09fc74aff1c9f  docs/csv_export.rst
c5a2f9df5ad0712fa80bc6f326d6afb7bf43f26f76224ffa7135f0ba377b604f  docs/json_api.rst
8ad851667e025e2516bda2967542fbb966a46485d2dbe1654dec5bc21ee22ec0  docs/metadata.rst
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
