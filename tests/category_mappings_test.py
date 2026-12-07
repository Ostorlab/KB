"""Tests for the per-standard category mapping files in CATEGORIES/."""

import json
import pathlib

import pytest

from tests import kb_test

KB_ROOT = pathlib.Path(__file__).parent.parent
MAPPING_FILES = sorted((KB_ROOT / "CATEGORIES").glob("*.json"))


def _mapping_errors(mapping_path: pathlib.Path, kb_root: pathlib.Path) -> list[str]:
    """Return what is wrong with a mapping file, or nothing when it is valid."""
    data = json.loads(mapping_path.read_text(encoding="utf-8"))
    if isinstance(data, dict) is False or sorted(data) != [
        "controls",
        "key",
        "mappings",
    ]:
        return ["the file must hold exactly the keys: controls, key, mappings"]

    errors: list[str] = []
    if data["key"] != mapping_path.stem:
        errors.append(f"key {data['key']} does not match the file name")
    if data["key"] in kb_test.CATEGORY_GROUPS:
        errors.append(f"{data['key']} is mapped in meta.json files, not here")

    controls = data["controls"]
    if isinstance(controls, list) is False or len(controls) == 0:
        return errors + ["controls must be a non-empty list"]
    if len(controls) != len(set(controls)):
        errors.append("controls has duplicates")

    for entry_path, keys in data["mappings"].items():
        if (kb_root / entry_path / "meta.json").is_file() is False:
            errors.append(f"{entry_path} is not a KB entry")
        if isinstance(keys, list) is False or len(keys) == 0:
            errors.append(f"{entry_path} maps no control")
            continue
        if len(keys) != len(set(keys)):
            errors.append(f"{entry_path} has duplicate controls")
        unknown = sorted(set(keys) - set(controls))
        if len(unknown) > 0:
            errors.append(f"{entry_path} maps unknown controls {unknown}")
    return errors


def _write_kb(tmp_path: pathlib.Path, mapping: dict[str, object]) -> pathlib.Path:
    entry = tmp_path / "WEB_SERVICE" / "WEB" / "_HIGH" / "WEB_XSS"
    entry.mkdir(parents=True)
    (entry / "meta.json").write_text("{}", encoding="utf-8")
    (tmp_path / "CATEGORIES").mkdir()
    mapping_path = tmp_path / "CATEGORIES" / "NIST_CSF_2_0.json"
    mapping_path.write_text(json.dumps(mapping), encoding="utf-8")
    return mapping_path


def testMappingErrors_withValidFile_returnsNoError(tmp_path: pathlib.Path) -> None:
    mapping_path = _write_kb(
        tmp_path,
        {
            "key": "NIST_CSF_2_0",
            "controls": ["PR_AA_01", "PR_DS_02"],
            "mappings": {"WEB_SERVICE/WEB/_HIGH/WEB_XSS": ["PR_DS_02"]},
        },
    )

    assert _mapping_errors(mapping_path, tmp_path) == []


def testMappingErrors_withUnknownEntryAndControl_returnsEveryError(
    tmp_path: pathlib.Path,
) -> None:
    mapping_path = _write_kb(
        tmp_path,
        {
            "key": "OTHER_KEY",
            "controls": ["PR_AA_01"],
            "mappings": {
                "WEB_SERVICE/WEB/_HIGH/WEB_XSS": ["PR_DS_02"],
                "WEB_SERVICE/WEB/_LOW/REMOVED": ["PR_AA_01"],
            },
        },
    )

    assert _mapping_errors(mapping_path, tmp_path) == [
        "key OTHER_KEY does not match the file name",
        "WEB_SERVICE/WEB/_HIGH/WEB_XSS maps unknown controls ['PR_DS_02']",
        "WEB_SERVICE/WEB/_LOW/REMOVED is not a KB entry",
    ]


@pytest.mark.parametrize("mapping_path", MAPPING_FILES, ids=lambda path: path.stem)
def testCategoryMappingFile_eachFile_hasNoError(mapping_path: pathlib.Path) -> None:
    assert _mapping_errors(mapping_path, KB_ROOT) == []
