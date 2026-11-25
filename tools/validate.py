#!/usr/bin/env python
"""Validate internal consistency across released tables, documentation pages, and figures.

    python tools/validate.py

Uses the Python standard library only. Exits with status 1 and prints one line per failed check.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOX = (-74.27, 40.48, -73.68, 40.93)  # New York City, lon/lat


def rows(path: str) -> list[dict]:
    with (ROOT / path).open(newline="") as f:
        return list(csv.DictReader(f))


def check() -> list[str]:
    bad: list[str] = []

    def expect(ok: bool, message: str) -> None:
        if not ok:
            bad.append(message)

    forks = rows("data/candidates.csv")
    expect(len(forks) == 1502, f"forks: {len(forks)} rows, expected 1502")
    expect(len({r["id"] for r in forks}) == len(forks), "forks: duplicate id")
    expect(all(10 <= float(r["angle"]) <= 50 for r in forks), "forks: angle outside 10 to 50 degrees")
    hurt = sum(int(r["injured"]) + int(r["killed"]) for r in forks)
    expect(hurt == 2869, f"forks: {hurt} people killed or injured, expected 2869")

    crashes = rows("data/linked_crashes.csv")
    ids = {r["id"] for r in forks}
    expect(all(r["candidate_id"] in ids for r in crashes), "crashes: candidate_id not among the forks")

    throats = rows("gallery/treated_throats.csv")
    inv = json.loads((ROOT / "gallery/inventory.json").read_text())
    expect(len(throats) == inv["treated_throats"] == 1551, "throats: row count differs from inventory.json")
    expect(len({r["unit"] for r in throats}) == len(throats), "throats: duplicate unit")
    expect(dict(Counter(r["kind"] for r in throats)) == inv["by_kind"], "throats: counts by kind differ from inventory.json")
    expect(dict(Counter(r["takes_turn"] for r in throats)) == inv["takes_turn"], "throats: takes_turn differs from inventory.json")
    expect({r["side"] for r in throats} <= {"obtuse", "acute", "both", "middle", "across"}, "throats: unknown side")
    expect(all(float(r["angle"]) >= 105 for r in throats), "throats: turn below 105 degrees")
    groups = rows("gallery/treated_intersections.csv")
    expect(len(groups) == inv["treated_intersections"], "intersections: row count differs from inventory.json")
    expect(sum(int(r["throats"]) for r in groups) == len(throats), "intersections: throats do not add up")

    for name, table in (("forks", forks), ("throats", throats)):
        inside = all(BOX[0] < float(r["lon"]) < BOX[2] and BOX[1] < float(r["lat"]) < BOX[3] for r in table)
        expect(inside, f"{name}: coordinates outside New York City")
    for path, n in (("data/candidates.geojson", len(forks)), ("gallery/treated_throats.geojson", len(throats))):
        expect(len(json.loads((ROOT / path).read_text())["features"]) == n, f"{path}: feature count differs from the table")

    for doc in ("README.md", "docs/index.html", "docs/method.html", "docs/data.html"):
        text = (ROOT / doc).read_text()
        base = (ROOT / doc).parent
        for ref in re.findall(r'(?:src|srcset|href)="([^"#:]+\.(?:png|jpg|svg|css|js|html|md|woff2))"', text):
            expect((base / ref).exists(), f"{doc}: missing {ref}")
    return bad


if __name__ == "__main__":
    failures = check()
    for line in failures:
        print(f"[validate] {line}")
    print(f"[validate] {'failed' if failures else 'ok'}")
    sys.exit(1 if failures else 0)
