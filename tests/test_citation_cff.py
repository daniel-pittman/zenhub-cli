"""CITATION.cff stays in step with the release it describes.

Zenodo reads CITATION.cff when a GitHub release is published and copies its
metadata into the archived record, so a stale `version` here would mint a DOI
whose record names the previous release. The release flow bumps VERSION;
these tests fail until CITATION.cff is bumped with it.

Standard library only: CI installs just pytest and numpy, so the file is read
line by line rather than with a YAML parser.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _top_level_scalar(text, key):
    """Return the value of a top-level `key: value` line, unquoted."""
    match = re.search(rf"^{re.escape(key)}:[ \t]*(.+?)[ \t]*$", text, re.MULTILINE)
    assert match, f"CITATION.cff has no top-level `{key}:` line"
    return match.group(1).strip().strip("\"'")


def test_citation_version_matches_version_file():
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    assert _top_level_scalar(cff, "version") == version, (
        "CITATION.cff `version` must match VERSION; bump both together"
    )


def test_citation_date_released_is_iso_date():
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", _top_level_scalar(cff, "date-released"))


def test_citation_license_matches_license_file():
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert _top_level_scalar(cff, "license") == "MIT"
    assert license_text.startswith("MIT License")


def test_citation_declares_cff_1_2_0():
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert _top_level_scalar(cff, "cff-version") == "1.2.0"
