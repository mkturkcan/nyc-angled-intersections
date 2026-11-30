<img src="docs/assets/figures/hero.jpg" alt="NYC Angled Intersections: map of New York City showing 1,502 shallow-angle forks scaled by total casualties (killed or injured) from 2021 to 2025" width="100%">

Datasets, documentation, and interactive viewers accompanying two empirical studies on intersection geometry and road safety in New York City: [*Squaring the Turn: Effect and Design of Turn Normalization at New York City Intersections*](https://zenodo.org/records/24664830) and [*Slightly Angled: What Makes New York City's Intersections Dangerous*](https://zenodo.org/records/24665068). The repository provides: (1) a citywide inventory of 1,502 shallow-angle street forks linked to police-reported collisions (2021–2025); (2) an aerial-imagery inventory of 1,551 obtuse-turn throats modified between 2008 and 2024; and (3) geometric specifications for a painted-island turn normalization design.

[![Tests](https://github.com/mkturkcan/nyc-angled-intersections/actions/workflows/ci.yml/badge.svg)](https://github.com/mkturkcan/nyc-angled-intersections/actions/workflows/ci.yml)
[![Squaring the Turn DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24664830.svg)](https://doi.org/10.5281/zenodo.24664830)
[![Slightly Angled DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24665068.svg)](https://doi.org/10.5281/zenodo.24665068)
[![Dataset](https://img.shields.io/badge/Hugging%20Face-nyc--angled--intersections-FFD21E)](https://huggingface.co/datasets/mehmetkeremturkcan/nyc-angled-intersections)
[![License](https://img.shields.io/badge/code-AGPL--3.0--or--later-2a78d6)](LICENSE)
[![Data license](https://img.shields.io/badge/data-CC%20BY--NC%204.0-2a78d6)](#license)

**[Squaring the Turn (Preprint)](https://zenodo.org/records/24664830)** &emsp; **[Slightly Angled (Preprint)](https://zenodo.org/records/24665068)** &emsp; **[Project page](docs/index.html)** &emsp; **[Methodology](docs/method.md)** &emsp; **[Data dictionary](docs/data.md)** &emsp;
**[Hugging Face dataset](https://huggingface.co/datasets/mehmetkeremturkcan/nyc-angled-intersections)** &emsp; **[Citation](#citation)**

## Setup and usage

```bash
git clone https://github.com/mkturkcan/nyc-angled-intersections.git && cd nyc-angled-intersections
hf download mehmetkeremturkcan/nyc-angled-intersections --repo-type dataset \
   --include "gallery/chips/*" "gallery/strips/*" "gallery/throats.csv" --local-dir .
python -m http.server 8000     # open http://localhost:8000/docs/
```

The fork viewer is self-contained and requires no additional downloads: open [`fork_viewer/nyc_angled_intersections_standalone.html`](fork_viewer/nyc_angled_intersections_standalone.html) locally in a browser. The aerial gallery requires the 345 MB imagery bundle fetched into `gallery/` by the second command above.

```python
import pandas as pd

forks = pd.read_csv("data/candidates.csv")              # 1,502 shallow-angle forks with crash counts
throats = pd.read_csv("gallery/treated_throats.csv")    # 1,551 modified obtuse-turn throats
built = throats[(throats["material"] == "built") & (throats["takes_turn"] == "Y")]
```

## Interactive viewers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/pages-dark.jpg">
  <img src="docs/assets/figures/pages.jpg" alt="Preview of the interactive fork viewer (filters, map, and ranked site list) and the aerial imagery gallery (paired 2008 and 2024 orthophotos of modified throats)" width="100%">
</picture>

The **fork viewer** maps and ranks all 1,502 shallow-angle forks by attributed casualties or collisions (2021–2025), with interactive filtering by road user group, KABCO severity, borough, movement class, and attribution radius (30 m, 50 m, or 75 m). The **aerial gallery** displays paired 2008 and 2024 orthophotos for all 1,551 confirmed modified throats; selecting any tile opens the 10-survey imagery strip (2006–2024) for that location.

## Shallow-angle forks

A *fork* is defined as a three-leg intersection where two differently named branches diverge from or merge into a stem at an angle of 10°–50°, with each branch continuing within 45° of the stem bearing. Screening the NYC Street Centerline network yields 1,502 forks with 2,869 attributed casualties (persons killed or injured) across 6,351 linked collision reports within 50 m over 2021–2025. A subset of 252 forks lies within 50 m of a limited-access highway, ramp, bridge, or tunnel and is excluded from site rankings to avoid grade-separation misattribution.

## Aerial inventory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/inventory-dark.png">
  <img src="docs/assets/figures/inventory.png" alt="Spatial and temporal distribution of the 1,551 modified obtuse-turn throats by feature type (643 curb extensions, 408 raised islands, 406 hatched markings, 72 painted areas, 22 closed street legs) and earliest aerial survey year" width="100%">
</picture>

All 14,534 receiving-leg openings (*throats*) entered via an obtuse turn (intersection angle ≥ 105°) across 8,590 intersections were evaluated using paired 2008 and 2024 orthoimagery.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/reading-dark.png">
  <img src="docs/assets/figures/reading.png" alt="Four-stage annotation and dating pipeline: paired orthoimagery with planimetric curb overlays, independent multi-reviewer evaluation, consensus classification, and temporal dating across ten biennial aerial surveys (2006–2024)" width="100%">
</picture>

Independent multi-reviewer consensus confirmed 1,551 modified throats across 1,245 intersections, of which 989 constrict the turning path and 571 (37%) do not appear in municipal street-improvement project records. Inter-rater evaluation yielded a 72% second-reviewer confirmation rate for initial positives (Cohen's κ = 0.52), and a random audit of 300 negative throats identified 11 modified sites (3.7% false-negative rate). In the companion before–after evaluation, NYC DOT left-turn calming treatments are associated with a −28% change in left-turn pedestrian casualties relative to the prior year (95% CI: −35% to −19%), whereas existing geometric modifications at obtuse-turn throats show no statistically significant change (0%; 95% CI: −39% to +64%). Full annotation and dating protocols are specified in [docs/method.md](docs/method.md#aerial-inventory).

## Turn normalization

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/geometry-dark.png">
  <img src="docs/assets/figures/geometry.png" alt="To-scale plan drawings of a 135-degree left turn on 30 ft approaches: existing geometry (45.5 m fastest-path radius, 35 km/h), normalized one-way design with two painted islands (9.5 m radius, 20 km/h), and normalized two-way design with a hardened centerline (15.3 m radius, 23 km/h)" width="100%">
</picture>

To reduce fastest-path turning speeds at oblique intersections, the turn normalization design places two simple painted islands (each bounded by at most two or three straight lines with smoothed circular corners) in the throat so that passenger vehicles negotiate the turn at an effective angle near 90° (with a single straight hardened centerline bar between two-way approaches). For a representative 135° left turn between 30 ft one-way streets, numerical optimization reduces the fastest-path radius from 45.5 m to 9.5 m (modeled speed 35.0 → 19.7 km/h) and crossing distance from 12.9 m to 4.3 m; under the empirically estimated speed elasticity of 0.954 (95% CI: 0.61–1.30), this corresponds to a predicted −42% change in pedestrian casualties (95% CI: −53% to −30%). Design vehicle constants, island offsets, and optimization constraints are detailed in [docs/method.md](docs/method.md#turn-normalization-design).

## Documentation

| Document | Contents |
|---|---|
| [Project page](docs/index.html) | Formatted overview, figures, and summary tables (viewable locally or via GitHub Pages from `docs/`) |
| [Methodology](docs/method.md) | Fork screening criteria, crash attribution rules, aerial annotation protocol, and geometric design parameters |
| [Data dictionary](docs/data.md) | File inventory, column definitions, and reference summary counts |

<details>
<summary>Repository structure</summary>

```
nyc-angled-intersections/
├── fork_viewer/              Standalone browser viewer for shallow-angle forks and linked crashes
├── gallery/                  Aerial gallery and tabular inventory of modified obtuse-turn throats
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

The renderer checks for text overflow and overlapping labels prior to saving output images.

</details>

## Validation

```bash
python tools/validate.py
```

The validation script requires only the Python standard library. It verifies row and category counts against `gallery/inventory.json`, checks coordinate and angle bounds, and confirms that all files referenced in the README and documentation pages exist.

## License

- **Code:** GNU Affero General Public License v3.0 or later ([LICENSE](LICENSE)).
- **Tables and documentation:** CC BY-NC 4.0.
- **Public source data:** NYC Open Data (Street Centerline, Motor Vehicle Collisions, Planimetric Database, Borough Boundaries) and NYC DOT (Turn Calming locations, Street Improvement Projects).
- **Aerial imagery:** New York State and New York City orthoimagery, subject to the publishers' terms of use. No aerial imagery is stored in this repository; gallery image tiles are distributed via the companion Hugging Face dataset.
- **Fonts:** Inter and JetBrains Mono, licensed under the SIL Open Font License ([docs/assets/fonts](docs/assets/fonts)).

## Acknowledgments

This research is supported by the Engineering Research Center for Smart Streetscapes (CS3), funded by the National Science Foundation under award EEC-2133516.

## Citation

- **Squaring the Turn:** https://zenodo.org/records/24664830 (DOI: `10.5281/zenodo.24664830`)
- **Slightly Angled:** https://zenodo.org/records/24665068 (DOI: `10.5281/zenodo.24665068`)

```bibtex
@misc{turkcan2026squaring,
  author    = {Turkcan, Mehmet Kerem},
  title     = {Squaring the Turn: Effect and Design of Turn Normalization at {New York City} Intersections},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.24664830},
  url       = {https://zenodo.org/records/24664830}
}

@misc{turkcan2026angled,
  author    = {Turkcan, Mehmet Kerem},
  title     = {Slightly Angled: What Makes {New York City}'s Intersections Dangerous},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.24665068},
  url       = {https://zenodo.org/records/24665068}
}
```
