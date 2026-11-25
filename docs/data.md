# Data

All tables are CSV with a header row, UTF-8, coordinates in WGS 84. GeoJSON files hold the same rows as points.

## Files

| File | Rows | Contents |
|---|---:|---|
| `data/candidates.csv`, `data/candidates.geojson` | 1,502 | One row per fork, with its geometry and crash counts |
| `data/linked_crashes.csv` | 6,351 | One row per crash report near a fork, with how it was attributed |
| `data/borough_outlines.geojson` | 5 | Simplified borough outlines for the maps of the figures |
| `gallery/treated_throats.csv`, `gallery/treated_throats.geojson` | 1,551 | One row per reshaped throat |
| `gallery/treated_intersections.csv` | 1,245 | Reshaped throats grouped by intersection |
| `gallery/inventory.json` | | Counts by feature, side, date and borough; reader agreement |
| `gallery/throats.csv` (Hugging Face) | 14,534 | Every throat: readings, decision, base-map change, records |
| `gallery/chips/U<unit>.jpg` (Hugging Face) | | Early and late aerial pair of each reshaped throat |
| `gallery/strips/S<unit>.jpg` (Hugging Face) | | The ten flights of 2006 to 2024 for each reshaped throat |

The images and the full reading table (345 MB) are in the Hugging Face dataset
[mehmetkeremturkcan/nyc-angled-intersections](https://huggingface.co/datasets/mehmetkeremturkcan/nyc-angled-intersections).

## Forks: `data/candidates.csv`

| Column | Meaning |
|---|---|
| `id` | Fork identifier, `NYC-` and the node of the street network |
| `name`, `borough`, `lon`, `lat` | Streets of the fork and its position |
| `angle` | Angle between the two branches, degrees |
| `degree`, `kind` | Number of legs (3) and the fork class |
| `direction`, `movement_type` | Whether the recorded directions of travel allow a split, a merge or both |
| `approach_street`, `approach_lanes_recorded` | Street of the stem and its recorded number of lanes |
| `speed_limit`, `width_ft`, `lanes` | Posted speed limit (mph), street width (ft) and lanes from the centerline file |
| `level`, `node_count` | Level code of the centerline file, and the number of network nodes merged into the fork |
| `grade_separation_review`, `ranking_eligible`, `attribution_status` | Whether a highway, ramp, bridge or tunnel lies within 50 m; such forks are not ranked |
| `radius_stable` | Whether the fork keeps its burden band at 30, 50 and 75 m |
| `crashes`, `injury_crashes`, `speeding_crashes` | Crash reports within 50 m, 2021 to 2025; those with an injury; those citing unsafe speed |
| `injured`, `killed` | People injured and killed |
| `ped_injured`, `ped_killed`, `cyclist_injured`, `cyclist_killed`, `motorist_injured`, `motorist_killed` | The same by road user |
| `annual_injury_crashes`, `annual_ci95` | Injury crashes per year and an exact Poisson 95% interval |
| `band`, `percentile`, `high_threshold_injured` | Burden band among ranked forks of the borough, the percentile, and the threshold of the high band |
| `has_calming`, `treatment_types` | Entries of city treatment inventories within 40 m |
| `peer_ids` | Forks of the same type and borough closest in angle, width, lanes and speed limit |
| `lane_connectivity_verified`, `volume` | Not measured; `False` and empty in every row |

## Crashes: `data/linked_crashes.csv`

The first fifteen columns are those of the NYC Motor Vehicle Collisions crash table. The others:

| Column | Meaning |
|---|---|
| `candidate_id`, `node_id`, `site_index` | The fork the report lies near |
| `distance_m` | Distance from the report's coordinates to the fork, meters |
| `year` | Year of the crash |
| `attribution_class` | `supported_named_junction`, `supported_road_level_only` or `unresolved` |
| `attribution_reason` | Why the report received that class |
| `recorded_pair`, `matched_reference_distance_m`, `matched_reference_level` | The intersection named by the report's streets, its distance and level |

## Reshaped throats: `gallery/treated_throats.csv`

| Column | Meaning |
|---|---|
| `unit` | Throat identifier; names the image files `U<unit>.jpg` and `S<unit>.jpg` |
| `intersection`, `borough`, `lon`, `lat` | Streets of the intersection and the middle of the throat |
| `a_name`, `b_name` | Approach street and receiving street of the obtuse turn |
| `turn_direction`, `angle` | Left (L) or right (R) turn, and its intersection angle in degrees |
| `feature`, `kind` | Curb extension (C), raised island (I), street leg closed (X), painted area (P), hatching (H) |
| `material` | `built` (C, I, X) or `paint` (P, H) |
| `side` | Where the feature sits: `obtuse` corner, `acute` corner, `both`, `middle` (detached from the corners), `across` (the whole throat) |
| `share` | Share of the 2008 opening taken from vehicles: 1 under a quarter, 2 a quarter to a half, 3 over half, 4 all |
| `takes_turn` | `Y` when the feature takes roadway from the obtuse turn, `N` when the path of the turn is unchanged, `?` when the readers could not tell or disagreed |
| `first_flight`, `last_flight_before` | The change lies between these two flights; 0 when not dated |
| `date_source` | Which sources agree on the date |
| `raised_flight` | First flight in which the feature is visibly built; 0 when paint only or not read |
| `lost_2008_2022`, `lost_first` | Roadway (m²) that the base map lost at the throat, and the capture that first shows the loss |
| `opening_2008`, `opening_2022` | Width of the throat on the base map, meters |
| `readings`, `positive_readings`, `same_kind` | Number of readings, how many found a new feature, and whether they agree on its kind |
| `stratum` | `flagged` (a record or the base map pointed to the throat), `sample` (random draw of the unflagged), `rest` |
| `turn_calming_date`, `projects`, `project_first_date`, `project_psa` | City records at the same intersection and turn direction |
| `iid`, `site_id`, `turn` | Keys into the street network of the papers |

## All throats: `gallery/throats.csv`

The table on Hugging Face has the columns above for all 14,534 throats and, in addition:

| Column | Meaning |
|---|---|
| `status` | `negative`, `confirmed` (two positive readings), `refuted` or `split` |
| `r1`, `r2`, `r3`, `note1`, `note2`, `note3` | The coded readings and the readers' notes, verbatim; the notes say "blunt" and "sharp" for the obtuse and the acute corner |
| `before` | Feature already present in the early flight |
| `lost_2008_2012`, `lost_2012_2016`, `lost_2016_2022`, `gained_2008_2022` | Roadway change on the base map by interval, m² |
| `narrowed`, `marked`, `plaza`, `psa`, `calmed`, `detected` | Flags from records and the base map that ordered the reading |
| `automatic_first`, `strip_firsts` | First flight from the computed pavement change and from the strip readers |

## Counts

| Quantity | Value |
|---|---:|
| Forks | 1,502 |
| Forks ranked (no highway within 50 m) | 1,250 |
| People killed or injured within 50 m of a fork, 2021 to 2025 | 2,869 |
| Throats entered by an obtuse turn | 14,534 |
| Reshaped throats | 1,551 at 1,245 intersections |
| Built, painted | 1,073, 478 |
| Take roadway from the turn | 989 at 810 intersections |
| Leave the path of the turn unchanged, unclear | 320, 242 |
| On a street improvement project | 980 |
| In no project record | 571 |
