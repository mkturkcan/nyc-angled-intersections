<img src="docs/assets/figures/hero.jpg" alt="NYC Angled Intersections: a map of New York City with one dot per shallow-angle fork, sized by the people killed or injured there from 2021 to 2025" width="100%">

Data and browsable pages on New York City's angled intersections: the 1,502 forks where streets split or merge at
a shallow angle, with the crashes recorded at them; the 1,551 obtuse corners that the city reshaped between 2008
and 2024, read from aerial photographs; and a painted-island design that squares the turn.

[![Tests](https://github.com/mkturkcan/nyc-angled-intersections/actions/workflows/ci.yml/badge.svg)](https://github.com/mkturkcan/nyc-angled-intersections/actions/workflows/ci.yml)
[![Dataset](https://img.shields.io/badge/Hugging%20Face-nyc--angled--intersections-FFD21E)](https://huggingface.co/datasets/mehmetkeremturkcan/nyc-angled-intersections)
[![License](https://img.shields.io/badge/code-AGPL--3.0--or--later-2a78d6)](LICENSE)
[![Data license](https://img.shields.io/badge/data-CC%20BY--NC%204.0-2a78d6)](#license)

**[Project page](docs/index.html)** &emsp; **[Method](docs/method.md)** &emsp; **[Data](docs/data.md)** &emsp;
**[Dataset](https://huggingface.co/datasets/mehmetkeremturkcan/nyc-angled-intersections)** &emsp; **[Citation](#citation)**

## Quickstart

```bash
git clone https://github.com/mkturkcan/nyc-angled-intersections.git && cd nyc-angled-intersections
hf download mehmetkeremturkcan/nyc-angled-intersections --repo-type dataset \
   --include "gallery/chips/*" "gallery/strips/*" "gallery/throats.csv" --local-dir .
python -m http.server 8000     # then open http://localhost:8000/docs/
```

The fork viewer needs no download: open
[`fork_viewer/nyc_angled_intersections_standalone.html`](fork_viewer/nyc_angled_intersections_standalone.html) in a
browser. The gallery needs the 345 MB of images that the second command places in `gallery/`.

```python
import pandas as pd
forks = pd.read_csv("data/candidates.csv")                 # 1,502 forks with their crash counts
throats = pd.read_csv("gallery/treated_throats.csv")       # 1,551 reshaped throats
built = throats[(throats["material"] == "built") & (throats["takes_turn"] == "Y")]
```

## The two pages

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/pages-dark.jpg">
  <img src="docs/assets/figures/pages.jpg" alt="The fork viewer, with filters, a map and a ranking of forks, and the aerial gallery, with pairs of aerial photographs of reshaped corners" width="100%">
</picture>

The fork viewer is one self-contained page that ranks the forks by the people hurt there and filters them by road
user, severity, borough, fork type and distance. The gallery shows each reshaped corner in an early and a late
flight; selecting a picture shows the same place in the ten flights of 2006 to 2024.

## In numbers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/numbers-dark.png">
  <img src="docs/assets/figures/numbers.png" alt="Six figures: 1,502 forks, 14,534 obtuse corners read, 1,551 corners reshaped, 28 percent fewer pedestrians struck after left-turn treatments, no change at reshaped obtuse corners, and turning speed from 35 to 20 km/h with the normalized turn" width="100%">
</picture>

A fork is an intersection of three legs in which two branches leave a stem 10° to 50° apart. Crashes are police
reports of 2021 to 2025 within 50 m. The effects in the lower row are the results of the paper on turn
normalization; the design outcome is a prediction.

## Aerial inventory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/inventory-dark.png">
  <img src="docs/assets/figures/inventory.png" alt="Map of the 1,551 reshaped corners by feature, with counts by feature (curb extension 643, raised island 408, hatching 406, painted area 72, closed leg 22) and by the first flight that shows the feature" width="100%">
</picture>

All 14,534 throats entered by an obtuse turn (105° or more) were compared between the flights of 2008 and 2024.
A throat is the opening of a receiving leg.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/reading-dark.png">
  <img src="docs/assets/figures/reading.png" alt="Four steps: images of an early and a late flight, readings by independent readers, the decision when two readings report a new feature, and dating from ten flights" width="100%">
</picture>

Of the 1,551 reshaped throats, 989 take roadway from the turn and 571 appear in no project record. A second
reader confirmed 72% of the first reader's positives (kappa 0.52), and 11 of 300 negatives read again were
reshaped. [docs/method.md](docs/method.md#aerial-inventory) gives the protocol.

## Turn normalization

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/geometry-dark.png">
  <img src="docs/assets/figures/geometry.png" alt="Three plans to scale: a left turn at 135 degrees as built with a fastest path of 45.5 m radius and 35 km/h; the same turn with two painted islands, 10.0 m and 20 km/h; and the design between two-way streets with a hardened centerline, 12.6 m and 22 km/h" width="100%">
</picture>

Two straight-edged painted islands make a passenger car drive an obtuse turn as a turn near 90°. The plans are
drawn to scale from the design computed for each street configuration.
[docs/method.md](docs/method.md#turn-normalization-design) lists the design vehicle, the island dimensions and
the speed relation.

## Documentation

| Page | Contents |
|---|---|
| [Project page](docs/index.html) | Figures, tables and the quickstart; open it from a clone, or serve `docs/` with GitHub Pages |
| [Method](docs/method.md) | The fork screen, the attribution of crashes, the reading of the photographs, the design constants |
| [Data](docs/data.md) | Every file and the meaning of every column |

<details>
<summary>Repository layout</summary>

```
nyc-angled-intersections/
├── fork_viewer/              the fork viewer, one self-contained page
├── gallery/                  the aerial gallery and the inventory of reshaped throats
│   ├── gallery.html
│   ├── treated_throats.csv   one row per reshaped throat (also as GeoJSON)
│   ├── treated_intersections.csv
│   └── inventory.json        counts and reader agreement
├── data/                     forks, the crashes linked to them, borough outlines
├── docs/                     project page, method, data formats, figures
├── tools/
│   ├── figures/              HTML slides of the figures and their renderer
│   ├── pages.py              builds docs/method.html and docs/data.html from Markdown
│   └── validate.py           checks that tables, pages and figures agree
└── tests/
```

</details>

<details>
<summary>Rebuilding the figures and pages</summary>

```bash
pip install playwright pillow && playwright install chromium
python tools/figures/build_data.py      # tools/figures/slides/data.js from the tables
python tools/figures/render.py          # docs/assets/figures, light and dark
python tools/pages.py                   # docs/method.html and docs/data.html
```

The renderer reports text that leaves a slide and labels that overlap.

</details>

## Tests

```bash
python tools/validate.py
```

The check uses the standard library only. It compares the row counts and category counts of the tables with
`gallery/inventory.json`, the ranges of angles and coordinates, and the files that the README and the pages
reference.

## License

- **Code:** GNU Affero General Public License v3.0 or later ([LICENSE](LICENSE)).
- **Tables and pages:** CC BY-NC 4.0.
- **Source data:** NYC Open Data (street centerlines, Motor Vehicle Collisions, planimetric base map, borough
  boundaries) and NYC DOT (turn calming locations, street improvement projects).
- **Imagery:** the aerial photographs are New York State and New York City orthoimagery and remain under the terms
  of their publishers. This repository holds none; the images of the gallery are in the dataset.
- **Fonts** of the figures and the project page: Inter and JetBrains Mono, SIL Open Font License
  ([docs/assets/fonts](docs/assets/fonts)).

## Acknowledgments

This research is supported by the ERC for Smart Streetscapes, funded through NSF award EEC-2133516.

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
