"""Verify consistency across released tables, documentation pages, and figures."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import validate  # noqa: E402


def test_release_is_consistent():
    assert validate.check() == []
