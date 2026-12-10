# Category mapping files

One file per compliance standard, `CATEGORIES/<KEY>.json`, maps KB entries to the
standard's controls. The reporting engine merges these files into each entry's
`categories` when it imports the KB, so a standard is mapped without editing the
`meta.json` files that other standards also edit.

```json
{
  "key": "NIST_CSF_2_0",
  "controls": ["PR_AA_01", "PR_DS_02"],
  "mappings": {
    "WEB_SERVICE/WEB/_HIGH/WEB_XSS": ["PR_DS_02"]
  }
}
```

After the merge, the `categories` of `WEB_SERVICE/WEB/_HIGH/WEB_XSS` holds
`"NIST_CSF_2_0": ["PR_DS_02"]` next to the groups from its `meta.json`.

- `key`: the standard's key in the reporting engine; the file name must match it.
- `controls`: every control key of the standard, as defined in the engine.
- `mappings`: KB entry folders, relative to the repository root, and the controls
  each entry is evidence against. Every control listed in a `mappings` value must
  be one of `controls`.

Register the standard and its control keys in the reporting engine before or
alongside its mapping file. The KB tests validate the file's structure and
internal references. At import, the engine skips files for unregistered
standards and omits mappings to unregistered controls.

The standards that existed before this folder keep their mappings in `meta.json`.

A mapping file takes effect:

- in the reporting engine, once the build that merges these files
  (Ostorlab/ogle_reporting_engine#7751) is deployed and the KB is re-imported with
  `python -m kb.importer`;
- in oxo, once its KB submodule is bumped to a commit that holds the file.

Until then, entries expose only the `categories` of their `meta.json`.

`tests/category_mappings_test.py` validates every file. A file is valid when:

- it holds exactly the fields `key`, `controls` and `mappings`;
- `key` is a string that matches the file name. The validator rejects standard
  keys reserved for the `categories` object in entry `meta.json` files;
- `controls` is a non-empty list of strings, without duplicates;
- `mappings` is an object whose keys are existing KB entry folders (each holds a
  `meta.json`);
- each `mappings` value is a non-empty list of control strings, without duplicates,
  each one of `controls`.

Run the test before opening a PR:

```shell
pytest tests/category_mappings_test.py
```
