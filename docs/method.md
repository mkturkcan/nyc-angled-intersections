# Method

This page describes how the three parts of the repository were produced: the fork screen with its crashes, the
aerial inventory of reshaped corners, and the turn normalization design shown in the figures. The papers give the
statistical analysis; this page gives the definitions and constants needed to read the tables.

## Terms

| Term | Meaning |
|---|---|
| Fork | An intersection of three legs in which two branches leave a stem 10° to 50° apart |
| Leg | One street segment meeting an intersection |
| Obtuse turn | A turn whose intersection angle, between the approach and the receiving street, is 105° or more |
| Throat | The opening of a receiving leg, where turning vehicles enter it |
| Obtuse corner, acute corner | The two corners of a throat; the turning vehicle passes the obtuse corner |
| Turn normalization | Reshaping a throat so that an obtuse turn is driven as a turn near 90° |

## Forks

Forks are found in the NYC Street Centerline file among built streets open to vehicles.

- Street ends within 1 m of each other form an intersection when they are at the same level.
- The direction of a leg is measured along its first 20 m. Legs less than 8° apart count as one.
- A fork has three legs: a stem and two branches with different street names. The branches leave the stem 10° to
  50° apart, and each continues within 45° of the direction of the stem. The stem lies at least 140° from the line
  halfway between the branches. Intersections with four or more legs are left out.
- Forks within 25 m of each other that share a street name and a level count as one fork, placed at the sharpest.
- The fork type (split, merge, or both) comes from the direction of travel recorded for each leg.

The screen finds 1,502 forks.

## Crashes at forks

Crashes are police reports in the NYC Motor Vehicle Collisions tables dated 2021 to 2025.

- A report is placed only when it has coordinates inside the city.
- Each crash is assigned to the nearest intersection of the street network. It is counted at a fork when that
  intersection is the fork and the crash lies within 30, 50 or 75 m (50 m in the tables of this repository).
- Two kinds of report are left out because of the streets they name: a report that names an expressway, parkway,
  highway, bridge or ramp that is not a street of the fork, and a report that names two streets meeting at another
  intersection within 100 m.
- People and their injuries come from the person table. Severity follows the KABCO scale.
- 252 forks lie within 50 m of a highway, ramp, bridge or tunnel. A crash on the highway can be recorded on the
  street beside or beneath it, so these forks are counted and shown without a rank.

Counts are numbers of people or crashes over five years. They are not divided by traffic volume.

## Aerial inventory

The inventory covers every throat entered by an obtuse turn: 14,534 throats at 8,590 intersections.

### Images

Each throat has an early flight (2008, or 2010 where 2008 is in shadow) and a late flight (2024, or 2022) at 0.11 m
per pixel, north up, 40 to 70 m across. The roadway edge of the city's 2008 base map is drawn in cyan and that of
the 2022 base map in magenta, so that a curb moved into the roadway stands out. The letters `B` and `S` on the
images mark the obtuse and the acute corner, and an inset draws the turn.

### Readings

- Every throat was read once.
- An independent second reader read every throat that the first reader found changed, every throat where the base
  map lost roadway, and 300 throats drawn at random from the first reader's negatives.
- Throats on which the two readings disagreed were read a third time.

### Decision

A throat is reshaped (`treated` in the tables) when two readings report a new feature. The feature is the code the
readings agree on. Where they differ, it is the built code when the base map lost at least 8 m² of roadway and
the painted code otherwise.

| Code | Feature | Material | Throats |
|---|---|---|---:|
| C | Curb extension | built | 643 |
| I | Raised island | built | 408 |
| X | Street leg closed | built | 22 |
| H | Hatching | paint | 406 |
| P | Painted area | paint | 72 |

### Dating

The first flight that shows the feature comes from three sources: the changed patch turning from asphalt to
pavement across the ten flights of 2006 to 2024 (computed), a reader of the ten-flight strip, and for built
features the base-map capture that first draws them. The column `date_source` records which sources agree. 145
reshaped throats could not be dated.

### Records

City records (turn calming installations, street improvement projects, the Pedestrian Space Added list) decided
only which throats were read first. They are reported beside the readings and never decide a label.

### Agreement and misses

| Quantity | Value |
|---|---:|
| Throats read by two readers | 2,628 |
| Throats read by three readers | 644 |
| First-reader positives confirmed by the second reader | 72% |
| Agreement on the kind of feature, both positive | 85% |
| Cohen's kappa, reshaped or not | 0.52 |
| First-reading negatives read again | 300 |
| Of them reshaped | 11 (3.7%) |
| Throats with one positive and one negative reading, unresolved | 5 |

Applied to the 4,272 negatives of the first tranche that were read once, the miss rate implies about 157 reshaped
throats missing from the list.

## Turn normalization design

The design places two painted islands in the throat, one at each corner, so that a passenger car can drive the
turn only on a path of small radius. Between two-way streets a hardened centerline divides the throat.

### Design vehicle and speed

| Quantity | Value | Source |
|---|---:|---|
| Design vehicle | AASHTO passenger car (P) | AASHTO Green Book |
| Width, wheelbase | 2.134 m, 3.353 m | AASHTO Green Book |
| Minimum centerline turning radius | 6.40 m | AASHTO Green Book |
| Offset of the fastest path from curbs and centerlines | 1.5 m | NCHRP Report 672 |
| Speed on a path of radius R | V = 8.618 R^0.3673 km/h, R in m | NCHRP Report 672, Eq. 6-2 |

### Islands

Each island has straight edges and one curve, so that it can be set out with a tape from the corner.

| Element | Dimension |
|---|---:|
| Entry curve at the obtuse corner, radius | 3.95 m |
| Edge beside the entering path, offset from the path of the design vehicle | 2.45 m |
| Edge beside the departing path, offset from the path of the design vehicle | 1.82 m |
| Roadway between the islands on the tangent | 3.00 m |
| Roadway between the islands on the curve | 4.27 m |

### Search

For each street configuration the normalized angle N is searched from 90° upward in steps of 1° at the largest
shift of the turning point that the streets allow. For each plan the fastest path is computed numerically: the
largest radius of an arc, tangent and arc from the approach lane to the receiving lane that stays 1.5 m from every
curb, island and centerline. The plan with the lowest speed on that path is kept. A plan is rejected when the body
of the design vehicle comes within its clearance of an island.

### Predicted effect

The change in pedestrian casualties is predicted from the change in turning speed, (V1 / V0)^0.954, where the
exponent 0.954 (95% interval 0.61 to 1.30) is estimated from the city's left-turn treatments.

| Example | N | Fastest path | Turning speed | Crossing | Predicted change |
|---|---:|---:|---:|---:|---:|
| Left turn at 135°, one-way streets of 30 ft, as built | | 45.5 m | 35.0 km/h | 12.9 m | |
| The same turn, normalized | 96° | 10.0 m | 20.0 km/h | 4.3 m | −41% (−29 to −52) |
| Left turn at 135°, two-way streets of 30 ft, as built | | 67.5 m | 40.2 km/h | 12.9 m | |
| The same turn, normalized | 98° | 12.6 m | 21.9 km/h | 8.9 m | −44% (−31 to −55) |

## Sources

- NYC Street Centerline, NYC Borough Boundaries and the NYC planimetric base map of 2008, 2012, 2016 and 2022.
- Motor Vehicle Collisions: crashes, persons and vehicles (NYC Open Data).
- Orthoimagery of 2006 to 2024 (New York State Orthoimagery Program, served by the NYC Office of Technology and
  Innovation).
- NYC DOT turn calming locations, street improvement projects and the Pedestrian Space Added list.
