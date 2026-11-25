# Aerial inventory of modified obtuse-turn throats

This directory contains the interactive aerial gallery and tabular inventory of all 1,551 receiving-leg throats entered by an obtuse turn (≥ 105°) in New York City where aerial orthoimagery confirms a new geometric or pavement-marking modification between 2008 and 2024 (curb extension, raised island, closed street leg, painted area, or hatched markings).

| File | Description |
|---|---|
| `gallery.html` | Interactive gallery of paired 2008 and 2024 orthophotos; selecting a chip opens the 10-survey time series (2006–2024) |
| `treated_throats.csv`, `treated_throats.geojson` | Confirmed modified throats (one row per throat) |
| `treated_intersections.csv` | Modified throats aggregated by intersection |
| `inventory.json` | Aggregate counts by feature type, placement, survey year, and borough; inter-rater reliability metrics |
| `chips/U<unit>.jpg`, `strips/S<unit>.jpg` | Paired chips and 10-survey image strips (downloaded separately from Hugging Face) |
| `throats.csv` | Complete 14,534-throat review table (downloaded separately from Hugging Face) |

```bash
hf download mehmetkeremturkcan/nyc-angled-intersections --repo-type dataset \
   --include "gallery/chips/*" "gallery/strips/*" "gallery/throats.csv" --local-dir .
```

Run the download command from the repository root. Column definitions are documented in [docs/data.md](../docs/data.md), and the annotation and dating protocols are described in [docs/method.md](../docs/method.md#aerial-inventory). Labels `B` and `S` on the aerial chips indicate the obtuse ("blunt") and acute ("sharp") corners, respectively.
