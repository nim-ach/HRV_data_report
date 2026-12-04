# Data Dictionary

**Resource:** An Integrated Heart Rate Variability and Physiological Dataset of Older Adults from Southern Chile  
**Release:** v1.0.0  
**Primary file:** `HRV_data/dataset_final.csv`  
**Dataset dimensions:** 402 observations × 25 columns  
**Population:** Adults aged 60–89 years assessed in the Magallanes and Chilean Antarctic Region, Chile

## Scope and conventions

This dictionary describes the **25 columns in their exact order** in `HRV_data/dataset_final.csv`. Each row represents one retained source observation; distinct source rows should not be interpreted as independently verified participant identities. Variables retain their exported column names to preserve compatibility with the archived processing outputs.

- **Source** indicates a value carried from the original dataset after numerical format harmonization, without alteration of original HRV measurements.
- **Derived / checked** indicates an arithmetic variable or alternative unit representation that was checked against source measurements and corrected where documented discrepancies occurred.
- **Categorical** indicates a label assigned during the categorization stage from a retained continuous variable or source sex code.
- **Metadata** indicates a provenance or reference field, not a physiological measurement.
- **Numeric** means an integer- or decimal-valued CSV field. Units refer to the measurement as archived; no additional normalization has been applied to the final CSV.

## Variable definitions

| # | Column name | Data type | Role | Definition and units / allowed values |
| ---: | --- | --- | --- | --- |
| 1 | `source_excel_row` | Integer | Metadata | Row number in the original Excel worksheet (`raw_data/Basal v2.xlsx`), used to trace observations across release files. This is **not** a verified participant identifier. |
| 2 | `redcap_repeat_instrument` | Text / missing | Source metadata | Source metadata field retained for column-level provenance. **Empty in all 402 final records**; not an analytical variable. |
| 3 | `sex` | Integer code | Source | Recorded sex code: `1` = Female; `2` = Male. |
| 4 | `age` | Integer | Source | Age at assessment, in years. Final cohort: 60–89 years. |
| 5 | `t2m_pre_mean_rr` | Numeric | Source cardiac | Mean RR interval, in **milliseconds (ms)**, from processed resting HRV measurements. |
| 6 | `t2m_pre_mean_hr` | Numeric | Source cardiac | Mean heart rate, in **beats per minute (beats/min)**. |
| 7 | `t2m_pre_sdnn` | Numeric | Source cardiac | Standard deviation of normal-to-normal (NN) intervals (**SDNN**), in **ms**. |
| 8 | `t2m_pre_rmssd` | Numeric | Source cardiac | Root mean square of successive NN-interval differences (**RMSSD**), in **ms**. |
| 9 | `t2m_pre_hf` | Numeric | Source cardiac | Absolute high-frequency HRV spectral power (**HF**), **0.15–0.40 Hz**, in **ms²**. |
| 10 | `t2m_pre_lf` | Numeric | Source cardiac | Absolute low-frequency HRV spectral power (**LF**), **0.04–0.15 Hz**, in **ms²**. |
| 11 | `t2m_pre_vlf` | Numeric | Source cardiac | Absolute very-low-frequency HRV spectral power (**VLF**), **0.0033–0.04 Hz**, in **ms²**. |
| 12 | `bp_systolic` | Numeric | Source physiological | Systolic blood pressure (**SBP**), in **mmHg**. |
| 13 | `bp_diastolic` | Numeric | Source physiological | Diastolic blood pressure (**DBP**), in **mmHg**. |
| 14 | `bp_pam` | Numeric | Derived / checked | Mean arterial pressure (**MAP**; *presión arterial media*), in **mmHg**; checked using `bp_diastolic + (bp_systolic - bp_diastolic) / 3`. |
| 15 | `bp_pp` | Numeric | Derived / checked | Pulse pressure (**PP**), in **mmHg**; checked as `bp_systolic - bp_diastolic`. |
| 16 | `imc` | Numeric | Derived / checked | Body mass index (**BMI**; *índice de masa corporal*), in **kg/m²**; checked against `weight_kg / (height_m ** 2)` and corrected where documented discrepancies occurred. |
| 17 | `weight_kg` | Numeric | Source physiological | Body weight, in **kilograms (kg)**. |
| 18 | `height_cm` | Numeric | Source physiological | Height, in **centimeters (cm)**. |
| 19 | `height_m` | Numeric | Derived / checked | Height, in **meters (m)**; checked against `height_cm / 100` and corrected where documented discrepancies occurred. |
| 20 | `age_group` | Text category | Categorical | Age band: `60-69`, `70-79`, or `80+` in the final dataset. The intermediate categorized dataset also contains `<60`, excluded from the final cohort. |
| 21 | `sex_category` | Text category | Categorical | Human-readable mapping of `sex`: `Female` or `Male`. |
| 22 | `sbp_category` | Text category | Categorical | Independent systolic blood-pressure threshold: `<140 mmHg` when SBP < 140; `>=140 mmHg` when SBP ≥ 140. |
| 23 | `dbp_category` | Text category | Categorical | Independent diastolic blood-pressure threshold: `<90 mmHg` when DBP < 90; `>=90 mmHg` when DBP ≥ 90. |
| 24 | `bmi_category` | Text category | Categorical | Older-adult BMI group: `Underweight`, `Normal`, `Overweight`, or `Obesity`; operational thresholds are provided below. |
| 25 | `bmi_reference` | Text metadata | Categorical reference | Reference associated with the assigned BMI group. All final records contain exactly `MINSAL older person (>=60)`. Not a sixth analytical grouping factor. |

## Operational category rules

These labels are **descriptive classification rules** applied to archived measurements. They are not independent medical diagnoses.

### Age

| Stored `age_group` | Age rule |
| --- | --- |
| `60-69` | 60 ≤ age < 70 years |
| `70-79` | 70 ≤ age < 80 years |
| `80+` | Age ≥ 80 years |

The preceding `dataset_categorized.csv` also includes `<60` for five source observations subsequently excluded by the final age-eligibility step.

### Body mass index

For the final cohort, `bmi_reference` is `MINSAL older person (>=60)` for every observation.

| Stored `bmi_category` | BMI rule, kg/m² |
| --- | --- |
| `Underweight` | BMI < 23 |
| `Normal` | 23 ≤ BMI < 28 |
| `Overweight` | 28 ≤ BMI < 32 |
| `Obesity` | BMI ≥ 32 |

The labels follow the older-adult classification used in the release and should not be substituted with general-adult BMI cutoffs.

### Blood pressure

| Field | Below-threshold value | Elevated-threshold value |
| --- | --- | --- |
| `sbp_category` | `<140 mmHg` for SBP < 140 mmHg | `>=140 mmHg` for SBP ≥ 140 mmHg |
| `dbp_category` | `<90 mmHg` for DBP < 90 mmHg | `>=90 mmHg` for DBP ≥ 90 mmHg |

The SBP and DBP categories are defined **independently**. They encode single-measurement thresholds, not a diagnosis of hypertension.

## Missingness and measurement interpretation

- The final CSV contains no missing values in the seven cardiac measurements, the complementary numerical measurements, the five categorical factors, or `source_excel_row`.
- `redcap_repeat_instrument` is empty in all 402 final records; retain its column name when reading the original release, but exclude it from physiological analyses.
- The seven cardiac variables (`t2m_pre_mean_rr` through `t2m_pre_vlf`) preserve the original recorded HRV values. No HRV imputation or distribution-based correction was applied during dataset curation.
- Spectral power variables (`t2m_pre_hf`, `t2m_pre_lf`, `t2m_pre_vlf`) are stored on their **original absolute-power scale**. Any `log(1+x)` transformation in archived figures or computational demonstrations is analysis-specific and is **not** a transformation of `dataset_final.csv`.
- HRV summaries were obtained from resting five-minute RR segments. Breathing frequency was not recorded or paced, which limits HF interpretation. VLF power from five-minute segments has limited physiological interpretability.
- `t2m_pre_mean_hr` is not guaranteed to equal `60000 / t2m_pre_mean_rr` exactly, because the mean of instantaneous heart rates differs from the reciprocal of the mean RR interval.
- The source field prefix `t2m_pre_` has been retained as archived; this dictionary does not assign an additional longitudinal or intervention interpretation to that naming convention.

## Relationship to other released files

| File | Records | How its schema relates to this dictionary |
| --- | ---: | --- |
| `raw_data/Basal v2.xlsx` | 530 | Original workbook. Column names and formats may differ from the standardized CSVs. |
| `HRV_data/dataset_clean.csv` | 530 | Harmonized dataset with 19 columns, preceding categorization. |
| `HRV_data/dataset_review_clear.csv` | 407 | Harmonized records carried forward after integrity screening. |
| `HRV_data/dataset_review_suspected.csv` | 123 | Review-stage records with additional quality-control and grouping fields. Review flags do **not** prove errors or duplicated participants. |
| `HRV_data/dataset_categorized.csv` | 407 | Same 25 columns as `dataset_final.csv`, before the age-eligibility exclusion. |
| `HRV_data/dataset_excluded.csv` | 5 | Age-ineligible records with the same core 25 columns and additional exclusion fields. |
| `HRV_data/dataset_final.csv` | **402** | **Canonical analytical dataset described by this dictionary.** |

The additional audit files (`data_errors.csv`, `error_examples.csv`), inspection tables, and demonstration outputs have stage-specific schemas not enumerated here. See `README.md`, `HRV_data/preprocessing_summary.md`, and the stage-level documentation for their definitions and context. Use `source_excel_row` to trace a record across relevant stages; do not concatenate stage files as if they were independent observations.

## Provenance and reproducibility

This dictionary was prepared against the **actual column headers and stored category values** in `HRV_data/dataset_final.csv` from the v1.0.0 release package, using the methods and definitions documented in the accompanying manuscript, release README, and preprocessing summary.

**SHA-256 of `HRV_data/dataset_final.csv`:**

```text
60454988ea9e35c440990c135352a4855cccd5487a31b49a33085fdbde543392
```

This checksum identifies the documented final analytical CSV. Neither this dictionary nor its publication changes the original data.
