# 01 HRV inspection — Descriptive results

**Dataset:** `dataset_final.csv` · **Source records:** 402 · **Analyzed variables:** 7  
**Scope:** distributions and relationships among HRV measures only. **No statistical tests or HRV-versus-factor comparisons.**

## 1. Data completeness

All seven variables complete: **Yes**. No records are filtered in this stage. Missing values (if any) are omitted only for the corresponding descriptive statistic or pairwise plot and are reported below.

| label | n_valid | n_missing | missing_pct |
| --- | --- | --- | --- |
| SDNN | 402 | 0 | 0.00 |
| RMSSD | 402 | 0 | 0.00 |
| HF | 402 | 0 | 0.00 |
| LF | 402 | 0 | 0.00 |
| VLF | 402 | 0 | 0.00 |
| Mean RR | 402 | 0 | 0.00 |
| Mean HR | 402 | 0 | 0.00 |

## 2. Descriptive statistics

Values are displayed in their original source scales. These summaries are not clinical reference ranges.

| label | n_valid | mean | median | std | q25 | q75 | p95 | skewness | n_outside_1_5_iqr |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SDNN | 402 | 151.19 | 151.00 | 78.32 | 96.25 | 202.50 | 287.85 | 0.23 | 1 |
| RMSSD | 402 | 14.48 | 13.70 | 7.70 | 9.83 | 17.98 | 26.76 | 2.17 | 11 |
| HF | 402 | 429.05 | 110.50 | 1256.99 | 40.00 | 270.75 | 1634.80 | 6.72 | 53 |
| LF | 402 | 509.14 | 125.00 | 1288.61 | 60.00 | 281.00 | 2355.00 | 4.83 | 58 |
| VLF | 402 | 117.81 | 30.50 | 280.90 | 15.00 | 82.00 | 560.00 | 4.69 | 54 |
| Mean RR | 402 | 854.90 | 846.50 | 124.43 | 773.50 | 942.75 | 1057.00 | 0.13 | 3 |
| Mean HR | 402 | 71.75 | 71.00 | 11.04 | 64.00 | 77.75 | 90.95 | 0.98 | 9 |

## 3. Distribution shape and Tukey tail counts

**Descending sample skewness** (descriptive; positive values reflect longer right tails):

| label | skewness |
| --- | --- |
| HF | 6.72 |
| LF | 4.83 |
| VLF | 4.69 |
| RMSSD | 2.17 |
| Mean HR | 0.98 |
| SDNN | 0.23 |
| Mean RR | 0.13 |

**Descending proportion outside the 1.5×IQR fences** (not a deletion criterion):

| label | n_outside_1_5_iqr | pct_outside_1_5_iqr |
| --- | --- | --- |
| LF | 58 | 14.43 |
| VLF | 54 | 13.43 |
| HF | 53 | 13.18 |
| RMSSD | 11 | 2.74 |
| Mean HR | 9 | 2.24 |
| Mean RR | 3 | 0.75 |
| SDNN | 1 | 0.25 |

The 3×IQR counts and all fences are available in `tables/hrv_tukey_tail_summary.csv`. Distribution and log1p views are saved under `figures/` for visual inspection. No measurements were corrected or excluded based on distribution shape.

## 4. Descriptive relationships among variables

Largest absolute Spearman coefficients among the 21 possible pairs (rank correlation; no inferential testing):

| measure_a | measure_b | n_pair | spearman_rho |
| --- | --- | --- | --- |
| Mean RR | Mean HR | 402 | -0.999 |
| LF | VLF | 402 | 0.830 |
| SDNN | RMSSD | 402 | 0.655 |
| HF | LF | 402 | 0.638 |
| RMSSD | HF | 402 | 0.632 |
| SDNN | LF | 402 | 0.608 |
| HF | VLF | 402 | 0.528 |
| SDNN | VLF | 402 | 0.520 |

For full pairwise results consult `tables/hrv_spearman_pairs.csv`, the correlation matrix and `figures/multipanels/`.

**Interpretation boundary:** Correlation does not establish a physiological mechanism or a causal effect. Mean HR and mean RR are intrinsically related; correlations between them should not be treated as independent associations.

## 5. Figure index

| figure | description |
| --- | --- |
| figures/multipanels/01_primary_hrv_distribution_profiles.png | 5 variables × 3 views: histogram/KDE, violin/quartiles, ECDF |
| figures/multipanels/02_cardiac_interval_rate_profiles.png | 2 variables × 3 views: histogram/KDE, violin/quartiles, ECDF |
| figures/multipanels/03_original_vs_log1p_distributions.png | Seven HRV/interval measures, original and visualization-only log1p histograms |
| figures/multipanels/04_normal_qq_grid.png | Normal-reference Q–Q plots for the seven observed measures |
| figures/multipanels/05_iqr_tail_summary.png | Side-by-side percentages outside 1.5× and 3× IQR fences |
| figures/multipanels/06_hrv_spearman_heatmap.png | Seven-variable Spearman coefficient matrix |
| figures/multipanels/07_primary_hrv_log1p_pairplot.png | Five main HRV measures: diagonal distributions and all 10 unique scatterplots |
| figures/multipanels/08_selected_hrv_relationships.png | Four key pairs: SDNN–RMSSD, HF–LF, LF–VLF and mean RR–mean HR |
| figures/multipanels/09_primary_hrv_vs_cardiac_measures.png | Five main HRV measures crossed with mean RR and mean HR |

## 6. Closing observations

- The original values and final cohort membership remain unchanged (**n=402**).
- Descriptive tables, **9 multipanel figures**, and correlation summaries were generated.
- Extreme values shown on plots remain part of the cohort; IQR labels are descriptions of tails only.
- This stage does not indicate which factors predict or explain HRV. Comparisons with sex, age, anthropometry, BMI, or blood pressure are outside its scope and will be addressed separately.
- Multipanel figures and summaries may guide how results are presented later, without imposing data transformations on subsequent analyses.
    