# 02 Non-HRV inspection — Descriptive results

**Input:** `dataset_final.csv` · **Analyzed records:** 402 · **Plotted continuous measures:** 8  
**Scope:** age, anthropometry and blood-pressure distributions; descriptive relationships within/between these domains. **No HRV, category counts, subgroup comparisons or inference.**

## 1. Completeness and descriptive summary

| label | unit | n_valid | n_missing | mean | median | std | q25 | q75 | p95 | skewness | n_outside_1_5_iqr |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Age | years | 402 | 0 | 70.85 | 70.00 | 5.89 | 66.00 | 75.00 | 82.00 | 0.58 | 1 |
| Weight | kg | 402 | 0 | 75.80 | 74.25 | 14.67 | 65.12 | 84.75 | 107.00 | 0.73 | 8 |
| Height | cm | 402 | 0 | 156.43 | 156.00 | 8.90 | 150.00 | 161.00 | 170.00 | 0.12 | 8 |
| BMI | kg/m² | 402 | 0 | 31.03 | 30.01 | 5.75 | 26.80 | 34.00 | 41.77 | 0.76 | 7 |
| SBP | mmHg | 402 | 0 | 130.57 | 129.00 | 16.70 | 120.00 | 140.00 | 162.95 | 0.24 | 6 |
| DBP | mmHg | 402 | 0 | 77.69 | 77.00 | 10.26 | 71.00 | 84.00 | 94.00 | 0.24 | 5 |
| MAP / PAM | mmHg | 402 | 0 | 95.32 | 94.33 | 11.01 | 88.33 | 102.00 | 114.33 | 0.27 | 5 |
| Pulse pressure | mmHg | 402 | 0 | 52.89 | 51.00 | 13.73 | 43.00 | 61.00 | 76.00 | 0.31 | 3 |

The height-in-meters field is an alternate unit of the same measurement, summarized independently in `tables/height_m_alternative_summary.csv`, and deliberately not counted as another independent variable in the figures.

## 2. Distribution shapes and descriptive tail observations

Skewness (descending):

| label | skewness |
| --- | --- |
| BMI | 0.76 |
| Weight | 0.73 |
| Age | 0.58 |
| Pulse pressure | 0.31 |
| MAP / PAM | 0.27 |
| SBP | 0.24 |
| DBP | 0.24 |
| Height | 0.12 |

Sample observations outside Tukey 1.5×IQR fences (not a QC error label):

| label | n_outside_1_5_iqr | pct_outside_1_5_iqr |
| --- | --- | --- |
| Weight | 8 | 1.99 |
| Height | 8 | 1.99 |
| BMI | 7 | 1.74 |
| SBP | 6 | 1.49 |
| MAP / PAM | 5 | 1.24 |
| DBP | 5 | 1.24 |
| Pulse pressure | 3 | 0.75 |
| Age | 1 | 0.25 |

The 3×IQR tail summary and fences are saved in `tables/non_hrv_tukey_tail_summary.csv`. The plotted data remain in original units and no values were removed or corrected.

## 3. Descriptive relationships

Largest absolute Spearman coefficients among the 28 pairs:

| measure_a | measure_b | n_pair | spearman_rho |
| --- | --- | --- | --- |
| DBP | MAP / PAM | 402 | 0.904 |
| SBP | MAP / PAM | 402 | 0.838 |
| Weight | BMI | 402 | 0.789 |
| SBP | Pulse pressure | 402 | 0.769 |
| SBP | DBP | 402 | 0.548 |
| Weight | Height | 402 | 0.357 |
| MAP / PAM | Pulse pressure | 402 | 0.334 |
| Age | DBP | 402 | -0.246 |
| Height | BMI | 402 | -0.229 |
| Age | Pulse pressure | 402 | 0.180 |

**Important:** Associations involving BMI and weight/height, or MAP/PP and SBP/DBP, partly reflect mathematical definitions. They do not constitute independent observations about causal physiology.

## 4. Source representation checks (documentation only)

| check | description | n_compared | tolerance | max_abs_difference | n_above_tolerance | action |
| --- | --- | --- | --- | --- | --- | --- |
| height_m_vs_height_cm | Height in meters versus centimeters / 100 | 402 | 0.01000 | 0.00000 | 0 | documentation_only_no_changes |
| pulse_pressure_vs_sbp_minus_dbp | Stored PP versus SBP − DBP | 402 | 0.01000 | 0.00000 | 0 | documentation_only_no_changes |
| map_vs_dbp_plus_one_third_pp | Stored MAP versus DBP + (SBP − DBP) / 3 | 402 | 0.10000 | 0.00000 | 0 | documentation_only_no_changes |

The checks do not re-clean, modify, flag for removal, or exclude any record; differences above the stated arithmetic tolerances are simply documented if observed.

## 5. Figure index

| figure | description |
| --- | --- |
| figures/multipanels/01_age_anthropometry_distribution_profiles.png | 4 variables × 3 descriptive views (original units) |
| figures/multipanels/02_blood_pressure_distribution_profiles.png | 4 variables × 3 descriptive views (original units) |
| figures/multipanels/03_non_hrv_qq_diagnostics.png | Eight Q–Q distribution diagnostics, no hypothesis tests |
| figures/multipanels/04_non_hrv_tukey_tails.png | Percentages beyond Tukey sample fences at 1.5× and 3×IQR |
| figures/multipanels/05_non_hrv_spearman_heatmap.png | Rank correlations across eight continuous non-HRV measurements |
| figures/multipanels/06_age_anthropometry_pair_grid.png | Diagonal distributions plus all unique pairwise scatterplots |
| figures/multipanels/07_blood_pressure_pair_grid.png | Diagonal distributions plus all unique pairwise scatterplots |
| figures/multipanels/08_age_anthropometry_pressure_cross_domain.png | Eight age/anthropometry versus pressure relationships |

## 6. Closing notes

- This stage used **402 source records** without modification or exclusion.
- Produced **8 multipanel descriptive figures** and numerical summaries.
- No categorical counts or proportions are generated. Those belong to script **03**.
- No HRV association claims, subgroup comparisons, hypothesis testing or models are included.
