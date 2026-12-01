# 03 Category counts — Descriptive results

**Input:** `dataset_final.csv` · **Analyzed records:** 402 · **Factors:** 5 · **Two-factor comparisons:** 10

## 1. Individual category counts

**Percentages** are calculated among nonmissing category labels for each factor. Every reported `n` refers to an actual source record, not a unique verified participant ID.

| factor_label | category | n | pct_valid |
| --- | --- | --- | --- |
| Age group | 60-69 | 184 | 45.8 |
| Age group | 70-79 | 190 | 47.3 |
| Age group | 80+ | 28 | 7.0 |
| Sex | Female | 294 | 73.1 |
| Sex | Male | 108 | 26.9 |
| BMI category | Underweight | 17 | 4.2 |
| BMI category | Normal | 118 | 29.4 |
| BMI category | Overweight | 117 | 29.1 |
| BMI category | Obesity | 150 | 37.3 |
| SBP category | <140 mmHg | 298 | 74.1 |
| SBP category | >=140 mmHg | 104 | 25.9 |
| DBP category | <90 mmHg | 354 | 88.1 |
| DBP category | >=90 mmHg | 48 | 11.9 |

All factors have the following missing-category counts:

| factor_label | n | pct_of_all_records |
| --- | --- | --- |
| Age group | 0 | 0.0 |
| Sex | 0 | 0.0 |
| BMI category | 0 | 0.0 |
| SBP category | 0 | 0.0 |
| DBP category | 0 | 0.0 |

BMI classification-reference metadata:

| bmi_reference | n | pct_of_all_records |
| --- | --- | --- |
| MINSAL older person (>=60) | 402 | 100.0 |

## 2. Two-factor cell availability (10 pairs)

| comparison | n_pair_complete | n_possible_cells | n_occupied_cells | n_empty_cells | n_occupied_cells_below_5 | min_occupied_n | median_occupied_n | max_occupied_n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Age group × Sex | 402 | 6 | 6 | 0 | 0 | 6 | 51.0 | 141 |
| Age group × BMI category | 402 | 12 | 12 | 0 | 2 | 1 | 29.5 | 80 |
| Sex × BMI category | 402 | 8 | 8 | 0 | 1 | 2 | 40.5 | 112 |
| SBP category × DBP category | 402 | 4 | 4 | 0 | 0 | 15 | 52.0 | 283 |
| BMI category × SBP category | 402 | 8 | 8 | 0 | 1 | 3 | 36.5 | 105 |
| BMI category × DBP category | 402 | 8 | 7 | 1 | 0 | 9 | 24.0 | 126 |
| Age group × SBP category | 402 | 6 | 6 | 0 | 0 | 7 | 48.5 | 143 |
| Age group × DBP category | 402 | 6 | 5 | 1 | 0 | 17 | 31.0 | 173 |
| Sex × SBP category | 402 | 4 | 4 | 0 | 0 | 31 | 75.0 | 221 |
| Sex × DBP category | 402 | 4 | 4 | 0 | 0 | 18 | 60.0 | 264 |

The complete cell-level table, including **n=0** combinations, `joint_pct`, `row_pct` and `column_pct`, is stored in `tables/categorical_pairwise_cell_counts.csv`.

## 3. Examples of occupied small cells (n = 1–4)

The table below lists up to 25 small cells, in increasing order of n. A small cell is **not** an exclusion criterion or evidence of non-estimability.

| comparison | category_a | category_b | n | row_pct |
| --- | --- | --- | --- | --- |
| Age group × BMI category | 80+ | Underweight | 1 | 3.6 |
| Sex × BMI category | Male | Underweight | 2 | 1.9 |
| BMI category × SBP category | Underweight | >=140 mmHg | 3 | 17.6 |
| Age group × BMI category | 80+ | Obesity | 4 | 14.3 |

## 4. Examples of empty cells

| comparison | category_a | category_b | n |
| --- | --- | --- | --- |
| BMI category × DBP category | Underweight | >=90 mmHg | 0 |
| Age group × DBP category | 80+ | >=90 mmHg | 0 |

## 5. Figure index

| figure | description |
| --- | --- |
| figures/multipanels/01_category_marginal_counts.png | Five individual category counts and percentages, plus least-represented levels |
| figures/multipanels/02_demography_anthropometry_crosstabs.png | 3 category cross-tabulations (n and row percentage; no inference) |
| figures/multipanels/03_blood_pressure_bmi_crosstabs.png | 3 category cross-tabulations (n and row percentage; no inference) |
| figures/multipanels/04_demographic_bp_crosstabs.png | 4 category cross-tabulations (n and row percentage; no inference) |
| figures/multipanels/05_pairwise_cell_support.png | Occupied vs empty cells and descriptive sizes across the ten factor pairs |

## 6. Interpretation boundaries

- All **402** records are retained unchanged in every tabulation.
- Results summarize **sample composition and subgroup availability**, not HRV measurements or group differences.
- The 10 pairs were counted explicitly, but no 3+ factor combinations were constructed.
- The sample contains multiple measures or categories that share physiological or mathematical information. The tables are descriptive only and do not prescribe later models.
- Figures and tables can inform later *unifactorial* HRV questions and identify logical two-factor profiles worth considering, without evaluating them here.
