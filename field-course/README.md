# A Jamaican field looks less green. What did the satellite measure?

By Adrian Dunkley · [Eyes in the Sky](../README.md) · [Lab sheet](lab-sheet.md)

A class receives two views of a farm in St Elizabeth. A caption says half the crop was destroyed. The class has no field inspection, planting record or measured yield. It does have two bands of light and a quality flag for each pixel. What can the class put on the map?

The example uses invented Landsat-style values. It describes no actual farm, storm or claim. Students can work with a calculator. For a reproducible calculation open the [practice notebook](practice.ipynb) or run [practice.py](practice.py) with Python 3.10 or later using `python3 field-course/practice.py` from the repository root.

## Contents

1. [Convert the stored values](#1-convert-the-stored-values)
2. [Keep the same area on both dates](#2-compare-like-with-like)
3. [Challenge the map caption](#3-write-a-caption-that-survives-a-field-visit)
4. [Investigation sheet, prompts and marking guide](lab-sheet.md)

![Convert reflectance, match the valid pixels on the two dates and flag changes for field review.](decision.svg)

## 1. Convert the stored values

A satellite product may store a physical measurement as an integer. Read the product guide before doing arithmetic. For Landsat Collection 2 Level-2 **surface reflectance**, the [USGS scale and offset](https://www.usgs.gov/faqs/how-do-i-use-a-scale-factor-landsat-level-2-science-products) give reflectance = stored value × 0.0000275 − 0.2. Check fill and quality first. These constants belong to this product. Do not transfer them to another sensor or to a ready-made vegetation index.

The normalized difference vegetation index, or NDVI, compares near-infrared and red reflectance. For [Landsat 8 and 9](https://www.usgs.gov/landsat-missions/landsat-normalized-difference-vegetation-index), use band 5 for near-infrared and band 4 for red. Subtract red from near-infrared, then divide by their sum. If the denominator is zero, keep the result missing.

**Try pixel A.** The stored red value is 12,000 and near-infrared is 20,000. The reflectances are 0.13 and 0.35. The index is 0.22 ÷ 0.48, about 0.4583. Divide the unscaled difference by the unscaled sum instead and you get 0.25. The offset cancels from the subtraction but appears twice in the denominator. The same scene can cross a decision threshold solely because of this mistake.

## 2. Compare like with like

The following table uses reflectances after conversion. Rows B to D are rounded teaching values. Assume equal-area pixels aligned on a common grid. Each cell in this exercise covers 30 m by 30 m. We define a candidate change as an NDVI drop of **at least 0.20**. That threshold is a classroom choice.

| Pixel | Earlier red, near-infrared | Later red, near-infrared | Quality |
| --- | --- | --- | --- |
| A | 0.13, 0.35 | 0.20, 0.30 | Clear twice |
| B | 0.10, 0.40 | 0.12, 0.38 | Clear twice |
| C | 0.12, 0.48 | 0.20, 0.20 | Cloud on later date |
| D | Missing | 0.18, 0.30 | Fill on earlier date |

Compute the earlier index minus the later index for A and B. A falls by about 0.2583. B falls by 0.08. C could make the apparent change look larger, but its later observation is unreliable. D cannot support a comparison. The [USGS quality band tables](https://www.usgs.gov/landsat-missions/landsat-collection-2-quality-assessment-bands) explain which flags to inspect for a real scene.

Each teaching cell covers 900 square metres, or 0.09 hectares. We compared 0.18 hectares out of 0.36. One cell meets the rule. That is 50% of the observed area, 25% of the whole grid, with half the grid unknown. Write all three quantities beside the map.

## 3. Write a caption that survives a field visit

> One of the two comparable pixels shows an NDVI decrease of at least 0.20. Cloud or missing observations prevent comparison across the other two pixels. We need field evidence before attributing the change to damage.

Raise the threshold to 0.30. Neither observed cell meets it. Now lower it to 0.05. Both meet it. The dependence on the threshold belongs in the results. Examine the planting calendar, a later clear image and independent observations on comparable fields. A harvest, a change in ground cover or a shift in alignment can change what the pixel represents.

**Challenge.** The farmer confirms that pixel A was harvested between dates. Does the measured index change disappear? No. The explanation changes. Keep the original measurement and update the interpretation, identifying the source of the new evidence.

For more practice use the [quality lab](../extension-4-weeks/notebooks/05_quality_and_measurement.ipynb), the [change lab](../extension-4-weeks/notebooks/06_change_and_uncertainty.ipynb) and the [product source register](../extension-4-weeks/SOURCES.md).
