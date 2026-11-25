# Imagery inventory of treated mouths

Every place in New York City where the mouth of a slanted street was narrowed, squared, closed, painted or hatched between 2008 and 2024, read from the city's aerial photographs.

## What a row is

A **mouth** is one intersection and one receiving street entered by an obtuse turn (a turn of 105 degrees or more between approach and receiving street). The network has 14,534 mouths at 8,590 intersections. Each mouth is identified by `unit`; `iid` is the intersection of the street network used in the paper, `turn` the most obtuse turn into the mouth, `hand` its hand (L or R), `angle` its intersection angle, `a_name` the approach street and `b_name` the receiving street.

## How it was read

1. **Images.** For each mouth, an early flight (2008, or 2010 where 2008 is in shadow) and a late flight (2024, or 2022) at 0.11 m per pixel, north up, 40 to 70 m across. The mouth region is ticked in yellow; the roadway edge of the city's 2008 base map is drawn in cyan and that of the 2022 base map in magenta, so that a curb moved into the roadway stands out. `B` and `S` mark the blunt-corner and sharp-corner sides; an inset draws the turn.
2. **First reading.** Every mouth was read once (`review/GUIDEP.md` is the reading guide).
3. **Second reading.** An independent reader read every mouth that the first reader found changed, every mouth where the base map lost roadway, and 300 mouths drawn at random from the first reader's negatives.
4. **Third reading.** Mouths on which the first two disagreed were read a third time by a stronger reader.
5. **Decision.** A mouth is **treated** when two readings report a new feature. The feature is the code they agree on; where they differ, the built code when the base map lost at least 8 m2 of roadway, otherwise the painted code.
6. **Dating.** The first flight that shows the feature, from three sources: the changed patch turning from asphalt to pavement across the ten flights of 2006 to 2024 (computed), a reader of the ten-flight strip (`strips/`), and for built features the base-map capture that first draws them. `date_source` says which agreed.

Records (turn calming installations, street improvement projects, Pedestrian Space Added) were used only to decide which mouths to read first and are reported beside the readings for comparison; they never decide a label. Six mouths (units 8535, 6320, 12492, 7912, 5721, 2883) are the worked examples of the reading guide and were checked by hand.

## Files

| File | Content |
|---|---|
| `treated_mouths.csv`, `treated_mouths.geojson` | one line per treated mouth |
| `treated_intersections.csv` | treated mouths grouped by intersection |
| `mouths.csv` | every mouth: readings, decision, base-map change, records |
| `inventory.json` | counts by feature, side, date, borough; reader agreement |
| `gallery.html` | every treated mouth before and after; select a picture for the ten-flight strip |
| `chips/U<unit>.jpg`, `strips/S<unit>.jpg` | the images of the gallery |

## Columns of `treated_mouths.csv`

| Column | Meaning |
|---|---|
| `feature`, `kind` | curb extension (C), raised island (I), street arm closed (X), painted area (P), hatching (H) |
| `material` | built (C, I, X) or paint (P, H) |
| `side` | where the feature sits: `blunt` (where the turning vehicle arrives), `sharp` (where the streets meet at a point), `both`, `middle` (detached from the corners), `across` (the whole mouth) |
| `share` | share of the 2008 opening taken from vehicles: 1 under a quarter, 2 a quarter to a half, 3 over half, 4 all |
| `takes_turn` | Y when the feature takes roadway from the obtuse turn, so that it must enter later, narrower or squarer; N when the turn's path is unchanged; ? when the readers could not tell or disagreed |
| `first_flight`, `last_flight_before` | the change lies between these two flights; 0 when it could not be dated |
| `date_source` | which sources agree on the date |
| `raised_flight` | first flight in which the feature is visibly built, from the strip reader; 0 when paint only or not read |
| `lost_2008_2022`, `lost_first` | roadway in square meters that the base map lost at the mouth between 2008 and 2022, and the capture that first shows the loss |
| `opening_2008`, `opening_2022` | width of the mouth opening on the base map, meters |
| `readings`, `positive_readings`, `same_kind` | number of readings, how many found a new feature, and whether they agree on its kind |
| `stratum` | `flagged` (a record or the base map pointed to the mouth), `sample` (random draw of the unflagged), `rest` |
| `turn_calming_date`, `projects`, `project_first_date`, `project_psa` | the city's records at the same intersection and turn hand |
| `lon`, `lat` | middle of the mouth (WGS 84) |
| `iid`, `site_id`, `turn` | keys into the network of the paper |

## Sources

Orthoimagery of 2006 to 2024 (New York State Orthoimagery Program, served by the NYC Office of Technology and Innovation; tile manifests with hashes are kept beside the cached tiles in `data/raw/turn_normalization/imagery/`), the NYC planimetric base map of 2008, 2012, 2016 and 2022 (roadbed layers), and the NYC Open Data tables listed in the paper's appendix.

## Counts (13 November 2026)

- **Read:** all 14,534 mouths at least once; 2,628 by two readers and 644 of those by a third.
- **Treated:** 1,551 mouths at 1,245 intersections. Built: 1,073 (curb extension 643, raised island 408, street arm closed 22). Paint: 478 (hatching 406, painted area 72). Right-turn mouths 890, left-turn mouths 661.
- **Takes roadway from the turn:** 989 mouths at 810 intersections (curb extension 587, raised island 213, hatching 113, painted area 54, closed 22); 320 leave the turn's path as it was (mostly hatching and islands along the other street); 242 are unclear.
- **First flight:** 2008: 67, 2010: 178, 2012: 126, 2014: 158, 2016: 129, 2018: 135, 2020: 168, 2022: 332, 2024: 113; 145 not dated.
- **Records:** 980 treated mouths lie on a street improvement project (408 on one of the Pedestrian Space Added list), 48 at a turn calming installation of the same hand; 571 have no project record at all. The base map shows lost roadway at 868.
- **By how the mouth was found:** 1,195 of the 4,373 mouths that a record or the base map pointed to; 27 of the 801 drawn at random from the unflagged; 329 of the remaining 9,360.
- **Agreement:** the second reader confirmed 72% of the first reader's positives and agreed on the kind of feature in 85% of the mouths both found treated (kappa 0.52 on treated or not).
- **Misses:** of 300 first-reading negatives drawn at random and read again, 11 were found treated (3.7%). Applied to the 4,272 negatives of the first tranche that were read once, about 157 treated mouths are missing from the list; the 7,609 negatives of the second tranche (no record, no base-map change, no new light surface) were read once.
- **Unresolved:** 5 mouths with one positive and one negative reading.
