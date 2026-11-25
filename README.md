# NYC angled intersections

Two browsable pages on New York City's angled intersections, with their data.

- `fork_viewer/nyc_angled_intersections_standalone.html`: a single self-contained page with a map of the city's shallow-angle forks and the crashes recorded at them. Open it in a browser; it needs nothing else.
- `gallery/gallery.html`: every obtuse corner where the city's aerial photographs show a new feature between 2008 and 2024 (1,551 corners), each with its before-and-after aerial pair. The page loads its images from `gallery/chips/` and `gallery/strips/`, which must sit next to it.
- `gallery/treated_mouths.csv`, `treated_mouths.geojson`, `treated_intersections.csv`, `inventory.json`: the inventory behind the gallery; `gallery/README.md` describes the columns and how the photographs were read.
- `data/candidates.csv`, `candidates.geojson`, `linked_crashes.csv`: the fork screen and the crashes linked to it, the data behind the fork viewer.

The gallery and its README were written before the paper settled on the term "throat" and say "mouth" for the opening of a receiving leg.

Sources are public New York City data (crash reports, street centerlines, planimetric base map, orthoimagery). Related papers: *Slightly Angled: What Makes New York City's 42,378 Intersections Dangerous* and *Squaring the Turn: Effect and Design of Turn Normalization at New York City Intersections* (M. K. Turkcan, 2026).

The image chips and strips for the gallery (345 MB) and the full reading table are in the Hugging Face dataset `mehmetkeremturkcan/nyc-angled-intersections` (private). To use the gallery from this repository, download `gallery/chips/` and `gallery/strips/` from there into `gallery/`.
