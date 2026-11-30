# Methodology

This document specifies the data construction, annotation protocol, and geometric optimization parameters for the released tables and figures. Statistical models and estimation details are given in the accompanying preprints, [*Squaring the Turn*](https://zenodo.org/records/24664830) (DOI: `10.5281/zenodo.24664830`) and [*Slightly Angled*](https://zenodo.org/records/24665068) (DOI: `10.5281/zenodo.24665068`).

## Terminology

| Term | Definition |
|---|---|
| Fork | A three-leg intersection where two branches diverge from or merge into a stem at an angle of 10°–50° |
| Leg | A street segment terminating at an intersection |
| Obtuse turn | A turning movement whose intersection angle between the approach and receiving legs is ≥ 105° |
| Throat | The opening of a receiving leg where turning vehicles enter |
| Obtuse corner, acute corner | The two curb corners flanking a throat; a vehicle executing an obtuse turn passes the obtuse corner |
| Turn normalization | Geometric modification of a throat so that an obtuse turn is negotiated at an effective angle near 90° |

## Fork identification

Forks are extracted from the NYC Street Centerline dataset, restricted to constructed roadways open to vehicular traffic.

- Street segment endpoints within 1 m of one another at the same grade level are merged into a single intersection node.
- Leg bearings are computed over the first 20 m from the node; legs separated by less than 8° are consolidated.
- An intersection qualifies as a fork if it has exactly three legs—one stem and two differently named branches—such that the branches are separated by 10°–50°, each branch continues within 45° of the stem bearing, and the stem lies at least 140° from the bisector of the branches. Intersections with four or more legs are excluded.
- Candidate forks within 25 m of one another that share a street name and grade level are deduplicated, retaining the sharpest branch angle.
- Movement class (`split`, `merge`, or `both`) is determined from the recorded one-way or two-way travel directions of each leg.

This screening procedure identifies 1,502 forks citywide.

## Crash attribution

Collision records are drawn from the NYC Motor Vehicle Collisions database for the five-year period 2021–2025.

- Only collision reports with valid coordinates inside New York City boundaries are geocoded.
- Each collision is assigned to the nearest node in the street network and attributed to a fork if that node is the fork and the collision lies within the specified distance threshold (30 m, 50 m, or 75 m; the released summary tables use 50 m).
- Two categories of collision reports are excluded based on recorded street names: (1) reports citing a limited-access highway, expressway, parkway, bridge, or ramp that does not belong to the fork; and (2) reports naming two intersecting streets that meet at another intersection within 100 m.
- Casualty counts and injury severities are joined from the NYC Motor Vehicle Collisions person table and classified on the national KABCO scale.
- A total of 252 forks lie within 50 m of a highway, ramp, bridge, or tunnel. Because crashes on grade-separated facilities can geocode onto adjacent or underlying surface streets, these forks are reported with crash counts but excluded from rankings.

Reported counts represent five-year cumulative totals and are not normalized by traffic volume.

## Aerial inventory

The aerial inventory evaluates every receiving-leg throat entered by an obtuse turn (≥ 105°) in New York City: 14,534 throats across 8,590 intersections.

### Imagery preparation

For each throat, a paired image chip compares an early aerial survey (2008, or 2010 where 2008 is obscured by shadow) against a late survey (2024, or 2022) at 0.11 m/pixel resolution, oriented north-up and spanning 40–70 m across. Planimetric curb lines from the city's 2008 base map (cyan) and 2022 base map (magenta) are overlaid on both panels to highlight curb realignments. Labels `B` and `S` mark the obtuse ("blunt") and acute ("sharp") corners, respectively, and a corner inset diagrams the turning movement.

### Review protocol

- Every throat was independently reviewed at least once.
- A second independent reviewer evaluated all throats flagged as positive by the first reviewer, all throats exhibiting roadway area loss in the planimetric base map, and a simple random sample of 300 initial negatives (to estimate the false-negative rate).
- Disagreements between the first two reviewers were adjudicated by a third independent review.

### Classification rule

A throat is classified as modified (`treated` in the released tables) if at least two reviews report a new geometric or pavement-marking feature. Feature type is assigned by reviewer consensus; when positive reviews differ on feature class, a built category is assigned if the planimetric base map records at least 8 m² of roadway loss, and a painted category otherwise.

| Code | Feature | Material | Throats |
|---|---|---|---:|
| `C` | Curb extension | Built | 643 |
| `I` | Raised island | Built | 408 |
| `X` | Closed street leg | Built | 22 |
| `H` | Hatched markings | Paint | 406 |
| `P` | Painted area | Paint | 72 |

### Temporal dating

The earliest aerial survey displaying each feature is determined from three sources: automated surface-change detection (asphalt-to-pavement/marking transition across the 10 biennial surveys from 2006 to 2024), manual inspection of the 10-survey image strip, and—for built features—the planimetric base-map capture in which the geometry first appears. The `date_source` column records which sources agree. Of the 1,551 modified throats, 145 could not be dated reliably.

### Administrative records

Municipal records (NYC DOT turn-calming installations, Street Improvement Projects, and the Pedestrian Space Added dataset) were used solely to prioritize review order. They are included alongside the imagery annotations for comparison and never determine classification labels.

### Inter-rater agreement and false-negative audit

| Metric | Value |
|---|---:|
| Throats evaluated by two reviewers | 2,628 |
| Throats evaluated by three reviewers | 644 |
| Second-reviewer confirmation rate (given initial positive) | 72% |
| Feature-type agreement (given both positive) | 85% |
| Cohen's κ (modified vs. unmodified) | 0.52 |
| Random sample of initial negatives re-evaluated | 300 |
| Confirmed modified in false-negative audit | 11 (3.7%) |
| Unresolved split decisions (one positive, one negative) | 5 |

Applying the 3.7% audit rate to the 4,272 single-reviewed negatives in the first tranche implies approximately 157 unobserved modified throats.

## Turn normalization design

The turn normalization design installs two painted islands—one at each corner of the receiving throat—to constrain passenger-vehicle turning trajectories to a tight, low-speed radius. Between two-way streets, a straight hardened centerline further separates opposing flows across the throat.

### Design vehicle and speed model

| Parameter | Value | Reference |
|---|---|---|
| Design vehicle | AASHTO passenger car (P) | AASHTO Green Book |
| Vehicle width, wheelbase | 2.134 m, 3.353 m | AASHTO Green Book |
| Minimum centerline turning radius | 6.40 m | AASHTO Green Book |
| Fastest-path lateral offset from curbs and centerlines | 1.5 m | NCHRP Report 672 |
| Speed–radius relation | V = 8.618 R^0.3673 km/h (R in m) | NCHRP Report 672, Eq. 6-2 |

### Island geometry

Each island consists of at most two or three straight traffic-facing lines joined by circular corner fillets (radius ≥ 1.5 m) and terminating flush against the existing curbs, so that the layout can be painted cleanly in the field from tape measurements. Between two-way streets, a single straight hardened centerline bar crosses the crosswalk and transitions smoothly into painted double-yellow markings.

| Geometric element | Dimension |
|---|---:|
| Straight traffic-facing lines per island | 2 or 3 (max) |
| Minimum circular corner fillet radius | 1.5 m (widened on obtuse corner as needed for body clearance) |
| Offset along entering path (from intermediate alignment) | 2.45 m |
| Offset along departing path (from intermediate alignment) | 1.82 m |
| Clear throat width on tangent | 3.00 m |
| Clear throat width on curve | 4.27 m |

### Optimization procedure

For each street configuration, the target normalized turn angle *N* is searched upward from 90° in 1° increments at the maximum feasible turning-point shift permitted by the curb geometry. For each candidate layout, the fastest path is solved numerically as the maximum-radius arc–tangent–arc trajectory from the approach lane to the receiving lane that maintains a 1.5 m clearance from all curbs, islands, and centerlines. Layouts violating design-vehicle body clearance are discarded, and the feasible design minimizing fastest-path speed is selected.

### Modeled safety effect

Expected changes in pedestrian casualties are modeled from the relative speed change as (V₁ / V₀)^0.954, where the speed elasticity 0.954 (95% CI: 0.61 to 1.30) is estimated empirically from NYC DOT left-turn calming treatments.

| Configuration | Target angle *N* | Fastest-path radius | Turning speed | Crossing distance | Predicted change (95% CI) |
|---|---:|---:|---:|---:|---:|
| 135° left turn, 30 ft one-way streets (existing) | — | 45.5 m | 35.0 km/h | 12.9 m | — |
| 135° left turn, 30 ft one-way streets (normalized) | 94° | 9.5 m | 19.7 km/h | 4.3 m | −42% (−53% to −30%) |
| 135° left turn, 30 ft two-way streets (existing) | — | 67.5 m | 40.2 km/h | 12.9 m | — |
| 135° left turn, 30 ft two-way streets (normalized) | 93° | 15.3 m | 23.4 km/h | 9.3 m | −40% (−50% to −28%) |

## Data sources

- NYC Street Centerline, NYC Borough Boundaries, and NYC Planimetric Database (2008, 2012, 2016, and 2022 captures).
- NYC Motor Vehicle Collisions: crashes, persons, and vehicles tables (NYC Open Data).
- Biennial aerial orthoimagery, 2006–2024 (New York State Orthoimagery Program, distributed by the NYC Office of Technology and Innovation).
- NYC DOT Turn Calming locations, Street Improvement Projects, and Pedestrian Space Added inventories.
