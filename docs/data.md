# Data dictionary

All tabular files are UTF-8 encoded CSVs with header rows and WGS 84 (`EPSG:4326`) coordinates. Corresponding GeoJSON files contain identical attributes encoded as point features.

## File inventory

| File | Rows | Description |
|---|---:|---|
| `data/candidates.csv`, `data/candidates.geojson` | 1,502 | Shallow-angle forks with geometry, roadway attributes, and 2021–2025 crash summaries |
| `data/linked_crashes.csv` | 6,351 | Police-reported crashes linked to candidate forks, with attribution metadata |
| `data/borough_outlines.geojson` | 5 | Simplified NYC borough boundary polygons used for figure maps |
| `gallery/treated_throats.csv`, `gallery/treated_throats.geojson` | 1,551 | Confirmed modified obtuse-turn throats (one row per throat) |
| `gallery/treated_intersections.csv` | 1,245 | Modified throats aggregated by intersection |
| `gallery/inventory.json` | — | Summary counts by feature type, placement, survey year, and borough; inter-rater reliability statistics |
| `gallery/throats.csv` (Hugging Face) | 14,534 | Complete universe of obtuse-turn throats with individual reviewer codes, base-map changes, and administrative records |
| `gallery/chips/U<unit>.jpg` (Hugging Face) | — | Paired early (2008/2010) and late (2024/2022) aerial image chips for each modified throat |
| `gallery/strips/S<unit>.jpg` (Hugging Face) | — | Ten-survey aerial time series (2006–2024) for each modified throat |

The imagery tiles and complete 14,534-row review table (345 MB total) are hosted on Hugging Face at [mehmetkeremturkcan/nyc-angled-intersections](https://huggingface.co/datasets/mehmetkeremturkcan/nyc-angled-intersections).

## Fork inventory: `data/candidates.csv`

| Column | Description |
|---|---|
| `id` | Unique fork identifier (`NYC-` prefix followed by street network node ID) |
| `name`, `borough`, `lon`, `lat` | Intersecting street names, borough, and WGS 84 coordinates |
| `angle` | Separation angle between the two branch legs (degrees) |
| `degree`, `kind` | Leg count (3) and intersection geometry class |
| `direction`, `movement_type` | Traffic flow configuration inferred from leg travel directions (`Split only`, `Merge only`, or `Both possible`) |
| `approach_street`, `approach_lanes_recorded` | Stem street name and recorded lane count |
| `speed_limit`, `width_ft`, `lanes` | Median posted speed limit (mph), roadway width (ft), and lane count from the NYC Street Centerline file |
| `level`, `node_count` | Centerline grade-level code and number of street network nodes consolidated into the fork |
| `grade_separation_review`, `ranking_eligible`, `attribution_status` | Proximity indicator for limited-access highways, ramps, bridges, or tunnels within 50 m; flagged forks are excluded from rankings |
| `radius_stable` | Indicator of whether the fork remains in the same injury-burden band across 30 m, 50 m, and 75 m radii |
| `crashes`, `injury_crashes`, `speeding_crashes` | Five-year (2021–2025) counts within 50 m: all linked collisions, injury collisions, and collisions citing unsafe speed |
| `injured`, `killed` | Total persons injured and killed |
| `ped_injured`, `ped_killed`, `cyclist_injured`, `cyclist_killed`, `motorist_injured`, `motorist_killed` | Persons injured and killed disaggregated by road user category |
| `annual_injury_crashes`, `annual_ci95` | Mean annual injury crashes and exact Poisson 95% confidence interval |
| `band`, `percentile`, `high_threshold_injured` | Within-borough injury-burden band among ranked forks, percentile rank, and high-burden threshold |
| `has_calming`, `treatment_types` | Presence and types of documented city street treatments within 40 m |
| `peer_ids` | Nearest peer forks of the same movement class and borough matched on angle, width, lane count, and speed limit |
| `lane_connectivity_verified`, `volume` | Unmeasured placeholder fields (`False` and empty in all rows) |

## Linked crashes: `data/linked_crashes.csv`

The first fifteen columns reproduce the standard NYC Motor Vehicle Collisions crash schema. Additional attribution fields are:

| Column | Description |
|---|---|
| `candidate_id`, `node_id`, `site_index` | Linked fork identifier, street network node ID, and internal site index |
| `distance_m` | Euclidean distance from collision coordinates to the fork node (meters) |
| `year` | Calendar year of the collision |
| `attribution_class` | Evidence tier: `supported_named_junction`, `supported_road_level_only`, or `unresolved` |
| `attribution_reason` | Detailed rule explaining the assigned `attribution_class` |
| `recorded_pair`, `matched_reference_distance_m`, `matched_reference_level` | Street pair recorded on the police report, distance to its matched network intersection, and grade level |

## Modified throats: `gallery/treated_throats.csv`

| Column | Description |
|---|---|
| `unit` | Unique throat identifier; corresponds to image files `U<unit>.jpg` and `S<unit>.jpg` |
| `intersection`, `borough`, `lon`, `lat` | Intersecting street names, borough, and throat midpoint coordinates |
| `a_name`, `b_name` | Approach street and receiving street defining the obtuse turn |
| `turn_direction`, `angle` | Turn direction (`L` = left, `R` = right) and intersection angle (degrees) |
| `feature`, `kind` | Feature name and code: curb extension (`C`), raised island (`I`), closed street leg (`X`), painted area (`P`), or hatched markings (`H`) |
| `material` | Construction category: `built` (`C`, `I`, `X`) or `paint` (`P`, `H`) |
| `side` | Placement within the throat: `obtuse` corner, `acute` corner, `both`, `middle` (detached from corners), or `across` (full throat width) |
| `share` | Ordinal share of the 2008 throat opening reclaimed from vehicular traffic: `1` (< 25%), `2` (25%–50%), `3` (> 50%), `4` (100%) |
| `takes_turn` | Turn-path impact: `Y` (constricts the obtuse turning path), `N` (turning path unchanged), or `?` (unclear or reviewer disagreement) |
| `first_flight`, `last_flight_before` | Bounding aerial survey years bracketing feature installation (`0` if undated) |
| `date_source` | Consensus indicator specifying which dating sources agree |
| `raised_flight` | Earliest aerial survey showing raised construction (`0` if paint-only or unobserved) |
| `lost_2008_2022`, `lost_first` | Planimetric roadway area lost at the throat (m²) and earliest base-map capture showing the loss |
| `opening_2008`, `opening_2022` | Planimetric throat width in 2008 and 2022 (meters) |
| `readings`, `positive_readings`, `same_kind` | Total number of independent reviews, number of positive reviews, and indicator of feature-type consensus |
| `stratum` | Review priority stratum: `flagged` (administrative record or base-map roadway loss), `sample` (random unflagged sample), or `rest` |
| `turn_calming_date`, `projects`, `project_first_date`, `project_psa` | Matched NYC DOT turn-calming, Street Improvement Project, and Pedestrian Space Added records for the same intersection and turn direction |
| `iid`, `site_id`, `turn` | Foreign keys linking to the street network tables in the accompanying papers |

## Complete throat table: `gallery/throats.csv`

The full 14,534-row table hosted on Hugging Face includes all columns of `treated_throats.csv` plus:

| Column | Description |
|---|---|
| `status` | Review outcome: `negative`, `confirmed` (≥ 2 positive reviews), `refuted`, or `split` |
| `r1`, `r2`, `r3`, `note1`, `note2`, `note3` | Verbatim reviewer classification codes and free-text notes (notes use "blunt" and "sharp" to refer to the obtuse and acute corners) |
| `before` | Feature already present in the baseline (2008/2010) imagery |
| `lost_2008_2012`, `lost_2012_2016`, `lost_2016_2022`, `gained_2008_2022` | Interval-specific roadway area losses and net gains on the planimetric base map (m²) |
| `narrowed`, `marked`, `plaza`, `psa`, `calmed`, `detected` | Administrative and geometric screening indicators used to order manual review |
| `automatic_first`, `strip_firsts` | Earliest survey years estimated from automated surface-change detection and manual 10-survey strip inspection |

## Reference summary counts

| Quantity | Value |
|---|---:|
| Shallow-angle forks | 1,502 |
| Ranked forks (no highway, ramp, bridge, or tunnel within 50 m) | 1,250 |
| Persons killed or injured within 50 m of a fork (2021–2025) | 2,869 |
| Obtuse-turn throats evaluated | 14,534 |
| Confirmed modified throats | 1,551 (across 1,245 intersections) |
| Built vs. painted modifications | 1,073 built; 478 painted |
| Throats constricting the turning path (`takes_turn == "Y"`) | 989 (across 810 intersections) |
| Turning path unchanged vs. unclear (`N`, `?`) | 320 unchanged; 242 unclear |
| Matched to a city Street Improvement Project record | 980 |
| Absent from city Street Improvement Project records | 571 |
