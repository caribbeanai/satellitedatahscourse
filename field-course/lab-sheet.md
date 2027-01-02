# A map caption under review

By Adrian Dunkley · [Return to the St Elizabeth case](README.md)

## Draw the grid

Put A and B on the first row, C and D on the second. Mark each comparable pixel with its drop in NDVI. Use a distinct pattern for “cloud” and “no earlier observation”. Leave both out of the denominator for the observed fraction. A blank cell could be mistaken for a zero.

| Threshold | Comparable cells | Candidate cells | Candidate hectares | Hectares unknown |
| --- | ---: | ---: | ---: | ---: |
| 0.05 | | | | |
| 0.20 | | | | |
| 0.30 | | | | |

## Give an assistant a narrow job

> Review this caption against the table only. List the earlier and later observation required for each claim. Flag any conclusion about cause, crop yield or compensation that the measurements cannot establish. Preserve unknowns. Suggest one field observation that could change the interpretation.

> Rebuild the table from the supplied reflectances. Show each denominator. Exclude a row when either quality check fails. Report the count of comparable cells alongside the affected area. Explain how you handled the equality at the threshold.

## Mark the report

- [ ] The calculation applies the correct product scale and offset before the ratio.
- [ ] The map distinguishes cloud and fill from unchanged land.
- [ ] The caption gives both the observed area and the missing area.
- [ ] The student explains a competing explanation and how to investigate it.
- [ ] The threshold test changes the conclusion without changing the pixels.

**Key.** Each row has two comparable cells and 0.18 hectares unknown. From the lowest to the highest threshold, the counts are 2, 1 and 0. The corresponding candidate areas are 0.18, 0.09 and 0 hectares. If a team reports that no change occurred at 0.30, ask it to distinguish a measured decrease from a decrease that crosses the chosen threshold.

**Extension.** Before using a real scene, record its product ID, acquisition time, coordinate reference system, pixel size, alignment, quality bits and resampling method. [USGS product documentation](https://www.usgs.gov/landsat-missions/landsat-collection-2-quality-assessment-bands) explains quality flags. Ask a classmate to try to reproduce the selection from those notes alone.
