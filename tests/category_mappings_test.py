"""Tests for the per-standard category mapping files in CATEGORIES/."""

import json
import pathlib
import typing

import pytest

from tests import kb_test

KB_ROOT = pathlib.Path(__file__).parent.parent
MAPPING_FILES = sorted((KB_ROOT / "CATEGORIES").glob("*.json"))
XSS_ENTRY = "WEB_SERVICE/WEB/_HIGH/WEB_XSS"


def _is_string_list(value: typing.Any) -> bool:
    return isinstance(value, list) is True and all(
        isinstance(item, str) is True for item in value
    )


def _mapping_errors(
    data: typing.Any, file_key: str, kb_root: pathlib.Path
) -> list[str]:
    """Return what is wrong with the content of `CATEGORIES/<file_key>.json`, or nothing when it is valid."""
    if isinstance(data, dict) is False or sorted(data) != [
        "controls",
        "key",
        "mappings",
    ]:
        return ["the file must hold exactly the keys: controls, key, mappings"]

    errors: list[str] = []
    key = data["key"]
    if isinstance(key, str) is False:
        errors.append("key must be a string")
    else:
        if key != file_key:
            errors.append(f"key {key} does not match the file name")
        if key in kb_test.CATEGORY_GROUPS:
            errors.append(f"{key} is mapped in meta.json files, not here")

    controls = data["controls"]
    known_controls: set[str] | None = None
    if _is_string_list(controls) is False or len(controls) == 0:
        errors.append("controls must be a non-empty list of strings")
    else:
        known_controls = set(controls)
        if len(controls) != len(known_controls):
            errors.append("controls has duplicates")

    mappings = data["mappings"]
    if isinstance(mappings, dict) is False:
        return errors + ["mappings must be an object"]

    for entry_path, keys in mappings.items():
        if (kb_root / entry_path / "meta.json").is_file() is False:
            errors.append(f"{entry_path} is not a KB entry")
        if _is_string_list(keys) is False or len(keys) == 0:
            errors.append(f"{entry_path} must map a non-empty list of control strings")
            continue
        mapped_controls = set(keys)
        if len(keys) != len(mapped_controls):
            errors.append(f"{entry_path} has duplicate controls")
        if known_controls is None:
            continue
        unknown = sorted(mapped_controls - known_controls)
        if len(unknown) > 0:
            errors.append(f"{entry_path} maps unknown controls {unknown}")
    return errors


@pytest.fixture
def kb_root(tmp_path: pathlib.Path) -> pathlib.Path:
    entry = tmp_path / XSS_ENTRY
    entry.mkdir(parents=True)
    (entry / "meta.json").write_text("{}", encoding="utf-8")
    return tmp_path


def testMappingErrors_withValidFile_returnsNoError(kb_root: pathlib.Path) -> None:
    data = {
        "key": "NIST_CSF_2_0",
        "controls": ["PR_AA_01", "PR_DS_02"],
        "mappings": {XSS_ENTRY: ["PR_DS_02"]},
    }

    assert _mapping_errors(data, "NIST_CSF_2_0", kb_root) == []


def testMappingErrors_withUnknownEntryAndControl_returnsEveryError(
    kb_root: pathlib.Path,
) -> None:
    data = {
        "key": "OTHER_KEY",
        "controls": ["PR_AA_01"],
        "mappings": {
            XSS_ENTRY: ["PR_DS_02"],
            "WEB_SERVICE/WEB/_LOW/REMOVED": ["PR_AA_01"],
        },
    }

    assert _mapping_errors(data, "NIST_CSF_2_0", kb_root) == [
        "key OTHER_KEY does not match the file name",
        f"{XSS_ENTRY} maps unknown controls ['PR_DS_02']",
        "WEB_SERVICE/WEB/_LOW/REMOVED is not a KB entry",
    ]


@pytest.mark.parametrize(
    ("data", "expected_errors"),
    [
        (
            ["NIST_CSF_2_0"],
            ["the file must hold exactly the keys: controls, key, mappings"],
        ),
        (
            {"key": "NIST_CSF_2_0", "controls": ["PR_DS_02"]},
            ["the file must hold exactly the keys: controls, key, mappings"],
        ),
        (
            {"key": 1, "controls": ["PR_DS_02"], "mappings": {}},
            ["key must be a string"],
        ),
        (
            {"key": "NIST_CSF_2_0", "controls": "PR_DS_02", "mappings": {}},
            ["controls must be a non-empty list of strings"],
        ),
        (
            {"key": "NIST_CSF_2_0", "controls": [], "mappings": {}},
            ["controls must be a non-empty list of strings"],
        ),
        (
            {"key": "NIST_CSF_2_0", "controls": ["PR_DS_02", 2], "mappings": {}},
            ["controls must be a non-empty list of strings"],
        ),
        (
            {"key": "NIST_CSF_2_0", "controls": [["PR_DS_02"]], "mappings": {}},
            ["controls must be a non-empty list of strings"],
        ),
        (
            {"key": "NIST_CSF_2_0", "controls": [], "mappings": []},
            [
                "controls must be a non-empty list of strings",
                "mappings must be an object",
            ],
        ),
        (
            {
                "key": "NIST_CSF_2_0",
                "controls": [["PR_DS_02"]],
                "mappings": {
                    "WEB_SERVICE/WEB/_LOW/REMOVED": "PR_DS_02",
                    XSS_ENTRY: ["PR_DS_02", "PR_DS_02"],
                },
            },
            [
                "controls must be a non-empty list of strings",
                "WEB_SERVICE/WEB/_LOW/REMOVED is not a KB entry",
                "WEB_SERVICE/WEB/_LOW/REMOVED must map a non-empty list of control strings",
                f"{XSS_ENTRY} has duplicate controls",
            ],
        ),
        (
            {"key": "NIST_CSF_2_0", "controls": ["PR_DS_02"], "mappings": []},
            ["mappings must be an object"],
        ),
        (
            {"key": "NIST_CSF_2_0", "controls": ["PR_DS_02"], "mappings": "x"},
            ["mappings must be an object"],
        ),
        (
            {
                "key": "NIST_CSF_2_0",
                "controls": ["PR_DS_02"],
                "mappings": {XSS_ENTRY: "PR_DS_02"},
            },
            [f"{XSS_ENTRY} must map a non-empty list of control strings"],
        ),
        (
            {
                "key": "NIST_CSF_2_0",
                "controls": ["PR_DS_02"],
                "mappings": {XSS_ENTRY: []},
            },
            [f"{XSS_ENTRY} must map a non-empty list of control strings"],
        ),
        (
            {
                "key": "NIST_CSF_2_0",
                "controls": ["PR_DS_02"],
                "mappings": {XSS_ENTRY: ["PR_DS_02", 2]},
            },
            [f"{XSS_ENTRY} must map a non-empty list of control strings"],
        ),
        (
            {
                "key": "NIST_CSF_2_0",
                "controls": ["PR_DS_02"],
                "mappings": {XSS_ENTRY: [{"control": "PR_DS_02"}]},
            },
            [f"{XSS_ENTRY} must map a non-empty list of control strings"],
        ),
        (
            {
                "key": "NIST_CSF_2_0",
                "controls": ["PR_DS_02", "PR_DS_02"],
                "mappings": {XSS_ENTRY: ["PR_DS_02", "PR_DS_02"]},
            },
            ["controls has duplicates", f"{XSS_ENTRY} has duplicate controls"],
        ),
    ],
    ids=[
        "notAnObject",
        "missingMappings",
        "keyNotAString",
        "controlsNotAList",
        "controlsEmpty",
        "controlsMixedTypes",
        "controlsUnhashable",
        "controlsAndMappingsMalformed",
        "controlsAndMappingEntriesMalformed",
        "mappingsList",
        "mappingsString",
        "mappingValueNotAList",
        "mappingValueEmpty",
        "mappingValueMixedTypes",
        "mappingValueUnhashable",
        "duplicates",
    ],
)
def testMappingErrors_withMalformedData_returnsClearError(
    kb_root: pathlib.Path, data: object, expected_errors: list[str]
) -> None:
    assert _mapping_errors(data, "NIST_CSF_2_0", kb_root) == expected_errors


def testMappingFiles_always_folderHoldsAtLeastOneFile() -> None:
    assert len(MAPPING_FILES) > 0


@pytest.mark.parametrize("mapping_path", MAPPING_FILES, ids=lambda path: path.stem)
def testCategoryMappingFile_eachFile_hasNoError(mapping_path: pathlib.Path) -> None:
    data = json.loads(mapping_path.read_text(encoding="utf-8"))

    assert _mapping_errors(data, mapping_path.stem, KB_ROOT) == []


def testCisControls81_outdatedComponent_doesNotAssessPatchingOrInventory() -> None:
    data = json.loads((KB_ROOT / "CATEGORIES/CIS_CONTROLS_8_1.json").read_text())
    entry = "MOBILE_CLIENT/COMMON/_LOW/OUTDATED_VULNERABLE_COMPONENT"

    assert {"7_4", "16_4"} <= set(data["controls"])
    assert {"7_4", "16_4"}.isdisjoint(data["mappings"].get(entry, []))


def testNist800171R3_transportFindings_doNotAssessStoredData() -> None:
    data = json.loads((KB_ROOT / "CATEGORIES/NIST_SP_800_171_R3.json").read_text())

    assert {"03_13_08", "03_13_08_STORAGE"} <= set(data["controls"])
    transport = [ids for ids in data["mappings"].values() if "03_13_08" in ids]
    assert len(transport) > 0
    assert all("03_13_08_STORAGE" not in ids for ids in transport)
