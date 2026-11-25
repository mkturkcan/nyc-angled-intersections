<img src="docs/assets/figures/hero.jpg" alt="NYC Angled Intersections: map of New York City showing 1,502 shallow-angle forks scaled by total casualties (killed or injured) from 2021 to 2025" width="100%">

Datasets, documentation, and interactive tools accompanying statistical research on skewed and angled intersections in New York City. The repository provides: (1) an inventory of all 1,502 shallow-angle street forks with linked police crash records (2021–2025); (2) a citywide aerial-imagery inventory of 1,551 obtuse-turn throats modified between 2008 and 2024; and (3) specifications for a painted-island turn normalization design that brings oblique turns close to 90°.

[![Tests](https://github.com/mkturkcan/nyc-angled-intersections/actions/workflows/ci.yml/badge.svg)](https://github.com/mkturkcan/nyc-angled-intersections/actions/workflows/ci.yml)
[![Dataset](https://img.shields.io/badge/Hugging%20Face-nyc--angled--intersections-FFD21E)](https://huggingface.co/datasets/mehmetkeremturkcan/nyc-angled-intersections)
[![License](https://img.shields.io/badge/code-AGPL--3.0--or--later-2a78d6)](LICENSE)
[![Data license](https://img.shields.io/badge/data-CC%20BY--NC%204.0-2a78d6)](#license)

**[Project page](docs/index.html)** &emsp; **[Methodology](docs/method.md)** &emsp; **[Data dictionary](docs/data.md)** &emsp;
**[Hugging Face dataset](https://huggingface.co/datasets/mehmetkeremturkcan/nyc-angled-intersections)** &emsp; **[Citation](#citation)**

## Quickstart

```bash
git clone https://github.com/mkturkcan/nyc-angled-intersections.git && cd nyc-angled-intersections
hf download mehmetkeremturkcan/nyc-angled-intersections --repo-type dataset \
   --include "gallery/chips/*" "gallery/strips/*" "gallery/throats.csv" --local-dir .
python -m http.server 8000     # open http://localhost:8000/docs/
```

The fork viewer is fully self-contained and requires no additional download: open [`fork_viewer/nyc_angled_intersections_standalone.html`](fork_viewer/nyc_angled_intersections_standalone.html) directly in a browser. The aerial gallery requires the 345 MB imagery bundle downloaded into `gallery/` by the second command above.

```python
import pandas as pd

forks = pd.read_csv("data/candidates.csv")              # 1,502 shallow-angle forks and crash counts
throats = pd.read_csv("gallery/treated_throats.csv")    # 1,551 modified obtuse-turn throats
built = throats[(throats["material"] == "built") & (throats["takes_turn"] == "Y")]
```

## Interactive tools

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/pages-dark.jpg">
  <img src="docs/assets/figures/pages.jpg" alt="Side-by-side preview of the interactive fork viewer (filters, city map, and ranked list) and the aerial imagery gallery (paired 2008 and 2024 orthophotos of modified throats)" width="100%">
</picture>

The **fork viewer** is a standalone browser application that maps and ranks all 1,502 forks by casualty or crash count, with filters for road user group, KABCO injury severity, borough, fork configuration, and attribution radius. The **aerial gallery** displays paired 2008 and 2024 orthophotos for each of the 1,551 modified throats; selecting any image opens the 10-survey time series (2006–2024) for that location.

## Key findings

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/numbers-dark.png">
  <img src="docs/assets/figures/numbers.png" alt="Summary metrics: 1,502 shallow-angle forks, 14,534 obtuse-turn throats reviewed, 1,551 modified throats, −28% pedestrian left-turn casualties after left-turn treatments, 0% change at modified obtuse corners, and modeled turning speed reduction from 35 to 20 km/h under turn normalization" width="100%">
</picture>

A *fork* is defined as a three-leg intersection where two branches diverge from or merge into a stem at an angle of 10°–50°. Crash counts reflect police-reported collisions from 2021–2025 attributed within 50 m. In the bottom row, the first two values are empirical before–after estimates from the turn normalization study, while the third is a model-based prediction for the proposed geometric design.

## Aerial inventory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/inventory-dark.png">
  <img src="docs/assets/figures/inventory.png" alt="Spatial distribution and summary counts of the 1,551 modified obtuse-turn throats by treatment type (643 curb extensions, 408 raised islands, 406 hatched markings, 72 painted areas, 22 closed street legs) and earliest aerial survey year" width="100%">
</picture>

All 14,534 receiving-leg openings (*throats*) entered via an obtuse turn (intersection angle ≥ 105°) were evaluated by comparing 2008 and 2024 aerial orthoimagery.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/reading-dark.png">
  <img src="docs/assets/figures/reading.png" alt="Four-stage annotation and dating workflow: paired orthoimagery with curb overlays, independent multi-reviewer evaluation, consensus classification, and temporal dating across ten biennial aerial surveys (2006–2024)" width="100%">
</picture>

Among the 1,551 confirmed modified throats, 989 constrict the turning path and 571 (37%) are absent from city street-improvement project records. Inter-rater evaluation showed a 72% second-reviewer confirmation rate for initial positives (Cohen's κ = 0.52). A false-negative audit of 300 randomly sampled negative throats identified 11 modified sites (3.7%). Full annotation and dating protocols are documented in [docs/method.md](docs/method.md#aerial-inventory).

## Turn normalization

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/geometry-dark.png">
  <img src="docs/assets/figures/geometry.png" alt="To-scale plan drawings of a 135-degree left turn: existing configuration (45.5 m fastest-path radius, 35 km/h), normalized one-way design with two painted islands (10.0 m radius, 20 km/h), and normalized two-way design with a hardened centerline (12.6 m radius, 22 km/h)" width="100%">
</picture>

Two straight-edged painted islands guide passenger vehicles to negotiate an obtuse intersection at an effective angle near 90°, reducing both turning speed and pedestrian crossing distance. Each plan is drawn to scale from geometric optimization over the corresponding street configuration. Design vehicle parameters, island offsets, and the speed–casualty elasticity model are detailed in [docs/method.md](docs/method.md#turn-normalization-design).

## Documentation

| Document | Description |
|---|---|
| [Project page](docs/index.html) | Visual overview, summary tables, and quickstart (viewable locally or via GitHub Pages from `docs/`) |
| [Methodology](docs/method.md) | Fork screening criteria, crash attribution rules, aerial annotation protocol, and geometric design parameters |
| [Data dictionary](docs/data.md) | File inventory, column definitions, and reference summary counts |

<details>
<summary>Repository structure</summary>

```
nyc-angled-intersections/
├── fork_viewer/              Standalone browser application for exploring forks and crashes
├── gallery/                  Aerial gallery and tabular inventory of modified throats
│   ├── gallery.html
│   ├── treated_throats.csv   Modified throats table (also provided as GeoJSON)
│   ├── treated_intersections.csv
│   └── inventory.json        Aggregate counts and inter-rater reliability metrics
├── data/                     Fork inventory, linked crash records, and borough outlines
├── docs/                     Project page, methodology, data dictionary, and rendered figures
├── tools/
│   ├── figures/              HTML figure templates, data builder, and Playwright renderer
│   ├── pages.py              Compiles docs/method.md and docs/data.md to HTML
│   └── validate.py           Integrity checks across tables, pages, and figures
└── tests/
```

</details>

<details>
<summary>Rebuilding figures and documentation pages</summary>

```bash
pip install playwright pillow && playwright install chromium
python tools/figures/build_data.py      # Generate tools/figures/slides/data.js from CSV/JSON tables
python tools/figures/render.py          # Render light and dark figures into docs/assets/figures/
python tools/pages.py                   # Compile docs/method.html and docs/data.html
```

The figure renderer automatically checks for overflowing text and overlapping labels before saving images.

</details>

## Validation

```bash
python tools/validate.py
```

The validation script depends only on the Python standard library. It verifies row and category counts against `gallery/inventory.json`, checks coordinate and angle bounds, and confirms that all files referenced in the README and documentation pages exist.

## License

- **Code:** GNU Affero General Public License v3.0 or later ([LICENSE](LICENSE)).
- **Tables and documentation:** CC BY-NC 4.0.
- **Public source data:** NYC Open Data (Street Centerline, Motor Vehicle Collisions, Planimetric Database, Borough Boundaries) and NYC DOT (Turn Calming locations, Street Improvement Projects).
- **Aerial imagery:** New York State and New York City orthoimagery, subject to the publishers' terms of use. No aerial imagery is stored in this repository; gallery image tiles are distributed via the companion Hugging Face dataset.
- **Fonts:** Inter and JetBrains Mono, licensed under the SIL Open Font License ([docs/assets/fonts](docs/assets/fonts)).

## Acknowledgments

This research is supported by the Engineering Research Center for Smart Streetscapes (CS3), funded by the National Science Foundation under award EEC-2133516.

## Citation

```bibtex
@misc{turkcan2026squaring,
  author = {Turkcan, Mehmet Kerem},
  title  = {Squaring the Turn: Effect and Design of Turn Normalization at {New York City} Intersections},
  year   = {2026}
}

@misc{turkcan2026angled,
  author = {Turkcan, Mehmet Kerem},
  title  = {Slightly Angled: What Makes {New York City}'s 42,378 Intersections Dangerous},
  year   = {2026}
}
```
