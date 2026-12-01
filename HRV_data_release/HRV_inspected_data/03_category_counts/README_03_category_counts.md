# Data inspection — 03 Categorical counts

## Objective and scientific boundary

This script inventories category frequencies and two-factor combinations in the **already selected analytical sample**. It does **not** analyze HRV values, compare HRV between groups, run statistical tests, fit models, assess interactions, build three-/four-factor strata, or modify records.

## Position within the inspection stage

1. `01_hrv_inspection.py` — seven HRV and cardiac measures.
2. `02_non_hrv_inspection.py` — continuous age, anthropometry and blood-pressure variables.
3. `03_category_counts.py` — categorical counts and pairwise cross-tabulations (**this script**).

## Data, traceability, and reproducibility

- Input: `HRV_data_release/HRV_data/dataset_final.csv` from preprocessing `01 → 01b → 02 → 03 → 04`.
- Number of records analyzed: **402** (documented release: 402).
- Identifier: `source_excel_row`; duplicates and missing IDs are rejected.
- Source SHA-256: `60454988ea9e35c440990c135352a4855cccd5487a31b49a33085fdbde543392`.
- BMI classification reference: MINSAL older person (>=60) (all rows verified).
- Original source columns are **never changed, recoded, or written back**.
- The script resolves the release input relative to its own location. Set `--input` to override it.

## Recorded categories and order

| Factor | Ordered levels |
| --- | --- |
| `age_group` | 60-69, 70-79, 80+ |
| `sex_category` | Female, Male |
| `bmi_category` | Underweight, Normal, Overweight, Obesity |
| `sbp_category` | <140 mmHg, >=140 mmHg |
| `dbp_category` | <90 mmHg, >=90 mmHg |

Sex code mapping in the source is **1 = Female**, **2 = Male**. Recorded categories are checked against the numeric source fields from preprocessing, with older-adult BMI thresholds **23, 28, 32**, and independent systolic and diastolic thresholds **140 and 90 mmHg**. The `bmi_reference` field is metadata, not a sixth modeled factor.

## Counting conventions

- Marginal `n`: records in a category; `pct_valid`: percentage among nonmissing labels for that factor; `pct_of_all_records`: percentage of all 402 records. A separate `(missing)` row is included for every factor.
- Pairwise `n`: records with both listed category labels. Zero cells are explicitly included using the full Cartesian product of **documented levels**, not omitted by default cross-tabulation behavior.
- Pairwise `joint_pct`: percentage of records with both factors observed; `row_pct`: within the first category (vertical heatmap axis); `column_pct`: within the second category.
- Cross-tabulation rows and columns are the two levels being compared. Each 2-way cross-tabulation sums to its *own* complete-pair denominator. Counts from different pairs are not independent and cannot be summed.
- A cell of n=0 or n=1–4 is a **descriptive statement about sample support**, not a diagnosis of bad data, a mandatory exclusion, or a test of statistical estimability.
- No chi-square test, p-value, multivariable model, arbitrary group merging, imputation, or subgroup filtering occurs.
- Only **two-factor** combinations are examined. Three/four/five-factor intersections are intentionally outside this script.

## Files generated in this run

Root: `HRV_data_release/HRV_inspected_data/03_category_counts/`

- `tables/categorical_marginal_counts.csv` — all categories and a separate missing row per factor.
- `tables/bmi_reference_metadata_counts.csv` — classification-reference metadata only.
- `tables/categorical_source_consistency_checks.csv` — original-label validation.
- `tables/categorical_pairwise_cell_counts.csv` — all 10 pairs, including empty cells, with absolute and conditional percentages.
- `tables/categorical_pairwise_support_summary.csv` — cell support and small/empty cell counts.
- `tables/figure_manifest.csv` — exact generated figure filenames.
- `figures/multipanels/` — 5 consolidated figures.
- `README_03_category_counts.md` — this methods document.
- `03_category_counts_results.md` — generated counts and evidence tables.

On reruns, only previously generated PNGs **listed in this script's own manifest** are replaced inside the stage multipanel directory. Unrelated files are preserved.

## Environment

- Python: 3.10.22
- pandas: 2.3.3
- NumPy: 2.2.6
- matplotlib: 3.10.9
- seaborn: 0.13.2
