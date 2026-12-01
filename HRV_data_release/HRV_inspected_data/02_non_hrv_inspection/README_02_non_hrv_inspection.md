# Data inspection — 02 Non-HRV inspection

## Purpose and scope

This stage examines **continuous non-HRV variables**, not categorical groups or HRV outcomes. It is the second script in the three-part `data_inspection` stage:

1. `01_hrv_inspection.py` — seven HRV and cardiac measures.
2. `02_non_hrv_inspection.py` — age, anthropometry and continuous blood pressure (**this script**).
3. `03_category_counts.py` — category distributions, marginal and joint counts (**separate future script**).

## Input and provenance

- Source: `HRV_data_release/HRV_data/dataset_final.csv` after preprocessing `01 → 01b → 02 → 03 → 04`.
- Records analyzed in this run: **402**, documented current release: 402.
- Unique source key: `source_excel_row`.
- Source file SHA-256: `60454988ea9e35c440990c135352a4855cccd5487a31b49a33085fdbde543392`.
- Main continuous measures: `age`, `weight_kg`, `height_cm`, `imc`, `bp_systolic`, `bp_diastolic`, `bp_pam`, `bp_pp`.
- `height_m` is summarized and checked but not separately plotted because it reproduces the same height as `height_cm` in a different unit.
- `sex` and all `_category`, `_group`, and `_reference` factors are **reserved for 03**, with no frequency or subgroup analyses here.

## Methods

- Descriptive univariate summaries: completeness, central tendency, percentiles P01–P99, spread, sample skewness and excess kurtosis, and CV when the mean is nonzero.
- Tukey 1.5×IQR and 3×IQR fences: **descriptive tail counts only**, not error diagnosis, exclusion or clinical classification.
- Two original-scale multipanel distribution sheets (age/anthropometry and pressure): histogram + KDE, violin/quartiles, and ECDF.
- Optional consolidated Q–Q sheet, one IQR-tail summary sheet, Spearman correlation heatmap, two within-domain pair grids, and one selected cross-domain scatter sheet.
- Spearman coefficients describe rank association; **no p-values, models, hypothesis tests or clinical thresholds** are used.
- Algebraically linked variables are not independent: BMI relates weight and height; MAP and PP relate SBP and DBP. These dependencies are recorded as context for later factor analyses.
- One source-representation table documents differences in height units, PP and MAP computations; **no recomputation of inputs and no changes to source values**.
- All plots use original measurement scales; none is automatically log-transformed or standardized.

## Output contract

Root: `HRV_data_release/HRV_inspected_data/02_non_hrv_inspection/`

- `tables/non_hrv_descriptive_statistics.csv`
- `tables/height_m_alternative_summary.csv`
- `tables/non_hrv_tukey_tail_summary.csv`
- `tables/non_hrv_spearman_pairs.csv`
- `tables/non_hrv_spearman_matrix.csv`
- `tables/non_hrv_representation_checks.csv`
- `tables/figure_manifest.csv`
- `figures/multipanels/` — **8 consolidated figures**
- `README_02_non_hrv_inspection.md` — generated methodological record
- `02_non_hrv_inspection_results.md` — generated descriptive result record

Old generated PNG files are removed **only when listed** in the prior `figure_manifest.csv` and only inside the multipanel directory; unrelated files are not changed.

## Interpretation safeguards

Descriptive shapes, tail observations, ranks and differences in scale do not prove source errors. No participant is removed. No claim is made about HRV relationships, gender differences, age-group patterns or category frequencies. Those questions belong to other scripts. The observational sample is not interpreted causally.

## Execution and dependencies

Run `python src/data_inspection/02_non_hrv_inspection.py` from any working directory; use `--input` and `--output-dir` to override the release paths. Dependencies include Python, pandas, NumPy, matplotlib, seaborn and SciPy.

- Python: 3.10.22
- pandas: 2.3.3
- numpy: 2.2.6
- matplotlib: 3.10.9
- seaborn: 0.13.2
- scipy: 1.15.2
