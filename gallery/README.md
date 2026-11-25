# Aerial inventory of reshaped throats

Every throat of New York City entered by an obtuse turn where the aerial photographs show a new feature between
2008 and 2024: a curb extension, a raised island, a closed leg, a painted area or hatching.

| File | Contents |
|---|---|
| `gallery.html` | Every reshaped throat before and after; select a picture for the ten flights of 2006 to 2024 |
| `treated_throats.csv`, `treated_throats.geojson` | One row per reshaped throat |
| `treated_intersections.csv` | Reshaped throats grouped by intersection |
| `inventory.json` | Counts by feature, side, date and borough; reader agreement |
| `chips/U<unit>.jpg`, `strips/S<unit>.jpg` | The images of the gallery, downloaded from the dataset |
| `throats.csv` | All 14,534 throats with their readings, downloaded from the dataset |

```bash
hf download mehmetkeremturkcan/nyc-angled-intersections --repo-type dataset \
   --include "gallery/chips/*" "gallery/strips/*" "gallery/throats.csv" --local-dir .
```

Run the command from the root of the repository. [docs/data.md](../docs/data.md) describes the columns and
[docs/method.md](../docs/method.md#aerial-inventory) how the photographs were read. The letters `B` and `S` on the
images mark the obtuse and the acute corner.
