# Integrated Heart Rate Variability and Physiological Dataset of Older Adults from Southern Chile

**Resource type:** Research dataset and accompanying analysis outputs  
**Release:** v1.0.0 (initial Zenodo deposit)  
**Geographical setting:** Magallanes and Chilean Antarctic Region, Chile  
**Study design:** Cross-sectional, observational; convenience sampling  
**Main analytical dataset:** `HRV_data/dataset_final.csv` — 402 records × 25 columns  
**Zenodo DOI:** To be added after publication  
**Associated manuscript:** *An Integrated Heart Rate Variability and Physiological Dataset of Older Adults from Southern Chile for Reproducible Biomedical Data Analysis*

## Overview

This release provides an integrated resource of heart rate variability (HRV), demographic, anthropometric, and cardiovascular measurements collected from older adults in southern Chile. It preserves the original tabular source workbook, intermediate datasets, quality-control findings, the final analytical cohort, descriptive inspection results, computational demonstration outputs, and the manuscript's multipanel characterization figure.

The initial source contains **530 records**. A documented integrity-screening stage placed **123 records in a separate review cohort** without asserting that those records are confirmed errors or duplicate participants. Five additional records did not satisfy the minimum age of 60 years. The **402-record final analytical dataset** retains seven cardiac measurements and complementary physiological descriptors. Original HRV values were not imputed or modified during curatorial processing.

The release includes intermediate and review-stage data to support inspection of decisions made during dataset construction. **The archive is a data-and-results package; it does not contain executable preprocessing scripts or demonstration notebooks.** Those are separate computational materials and are required for an end-to-end rerun of the published processing and analyses. Likewise, the original beat-to-beat RR recordings and individual Kubios project files are not included in this archive.

## Data acquisition and scope

Physiological assessments were performed at the Centro Asistencial Docente y de Investigación of the Universidad de Magallanes (CADI-UMAG), Punta Arenas. The source protocol describes a quiet environment at approximately 20 °C, morning assessments, demographic and anthropometric measurements, seated blood pressure assessment, and short-term resting HRV recording. RR intervals were acquired using the Polar Team2 system with Polar H10 transmitters; short-term HRV measures were extracted using Kubios HRV from a visually selected five-minute segment after an initial stabilization period. Further details and the scientific rationale are provided in the associated manuscript.

The collection is **not a representative sample of the entire regional older-adult population**. The archived tables contain summary HRV indices, not raw electrocardiograms or continuous RR time series. Respiratory rate was not paced or recorded, and VLF values derived from five-minute segments have limited physiological interpretability. Clinical diagnosis, causal inference, and prospective predictive utility are outside the scope of the computational demonstrations.

## Archive structure

```text
HRV_data_release/
├── README.md
├── DATA_DICTIONARY.md
├── raw_data/
│   └── Basal v2.xlsx
├── HRV_data/
│   ├── dataset_clean.csv
│   ├── dataset_review_clear.csv
│   ├── dataset_review_suspected.csv
│   ├── dataset_categorized.csv
│   ├── dataset_final.csv
│   ├── dataset_excluded.csv
│   ├── data_errors.csv
│   ├── error_examples.csv
│   └── preprocessing_summary.md
├── HRV_inspected_data/
│   ├── 01_hrv_inspection/
│   │   ├── README_01_hrv_inspection.md
│   │   ├── 01_hrv_inspection_results.md
│   │   ├── tables/
│   │   └── figures/multipanels/
│   ├── 02_non_hrv_inspection/
│   │   ├── README_02_non_hrv_inspection.md
│   │   ├── 02_non_hrv_inspection_results.md
│   │   ├── tables/
│   │   └── figures/multipanels/
│   └── 03_category_counts/
│       ├── README_03_category_counts.md
│       ├── 03_category_counts_results.md
│       ├── tables/
│       └── figures/multipanels/
├── HRV_demonstrations/
│   ├── 01_eda_demonstration/
│   │   ├── EDA_demonstration_summary.md
│   │   ├── tables/
│   │   └── figures/
│   ├── 02_kmeans_demonstration/
│   │   ├── 02_kmeans_demonstration_results.md
│   │   ├── 02_kmeans_demonstration_summary.json
│   │   ├── tables/
│   │   └── figures/
│   └── 03_supervised_learning_demonstration/
│       ├── 03_supervised_learning_demonstration_results.md
│       ├── 03_supervised_learning_demonstration_summary.json
│       ├── tables/
│       └── figures/
└── HRV_manuscript_figures/
    └── Figure_2/
        ├── Figure_2_dataset_characteristics_and_computational_reuse.pdf
        ├── Figure_2_dataset_characteristics_and_computational_reuse.png
        └── Figure_2_dataset_characteristics_and_computational_reuse.svg
```

The archive contains the full set of data, tables, figures, reports, and metadata listed above. The figure manifests under each inspection and demonstration folder identify exported figures. **Figure 1 of the manuscript is not included in this release.**

## Data processing and record disposition

Processing was organized into four dataset-construction stages followed by independent descriptive inspection and computational demonstrations.

| Stage | Principal artifact | Records | Description |
| --- | --- | ---: | --- |
| Original source | `raw_data/Basal v2.xlsx` | 530 | Unmodified source spreadsheet, one sheet with 20 physical columns, including two empty unnamed columns. |
| 01 — Harmonization | `HRV_data/dataset_clean.csv` | 530 | Standardized numerics and derived measurements; original cardiac measurements preserved. |
| 01b — Integrity screening | `HRV_data/dataset_review_clear.csv` | 407 | Records accepted for subsequent analytical processing. |
| 01b — Integrity review | `HRV_data/dataset_review_suspected.csv` | 123 | Records held apart because of unresolved review flags; includes explanations and grouping evidence. |
| 02 — Categorization | `HRV_data/dataset_categorized.csv` | 407 | Continuous measurements supplemented with demographic, BMI, and blood-pressure categories. |
| 03 — Age eligibility | `HRV_data/dataset_final.csv` | **402** | Final analytical sample, aged 60 years or older. |
| 03 — Eligibility exclusions | `HRV_data/dataset_excluded.csv` | 5 | Records excluded because age was below 60 years; includes exclusion reasons. |
| 04 — Summary | `HRV_data/preprocessing_summary.md` | — | Processing-flow counts, overlapping review-reason frequencies, category distributions, and verification summaries. |

**Final retention:** 402/530 (75.8%). The 123 records flagged for integrity review and the five age-ineligible records are distinct dispositions in this workflow. A review flag does **not** prove an invalid physiological measurement or repeated participant. The integrity review included exact or partial agreement in cardiac profiles, near-matches, potential HF/VLF exchanges, missing measurements, and numerical review findings. Review reasons can overlap across records and must not be added as mutually exclusive totals.

Additional audit materials:

- `HRV_data/data_errors.csv`: 183 documented issue/action entries associated with source-row references.
- `HRV_data/error_examples.csv`: 155 original-row examples with processing context.
- `HRV_data/dataset_review_suspected.csv`: source-level details and reasons for all 123 review-stage records.
- `HRV_data/preprocessing_summary.md`: authoritative stage counts, categorical summaries, and detailed review breakdowns.

The `source_excel_row` field links derived datasets and audit records back to the row number in the original Excel worksheet (including the header-row offset); **it is not a verified participant identifier**. Record-level files across stages must not be concatenated and interpreted as independent participants.

## Final dataset variables

The main dataset contains **25 columns**. The following descriptions reflect the column names and documented processing conventions in the archive and manuscript.

| Column | Description | Unit / values |
| --- | --- | --- |
| `source_excel_row` | Original Excel worksheet row used for provenance | Row number; not a participant ID |
| `redcap_repeat_instrument` | Retained source metadata field; empty in all final records | Missing |
| `sex` | Source sex code | `1` = Female; `2` = Male |
| `age` | Age at assessment | Years |
| `t2m_pre_mean_rr` | Mean RR interval | ms |
| `t2m_pre_mean_hr` | Mean heart rate | beats/min |
| `t2m_pre_sdnn` | Standard deviation of normal-to-normal RR intervals | ms |
| `t2m_pre_rmssd` | Root mean square of successive normal-to-normal interval differences | ms |
| `t2m_pre_hf` | High-frequency HRV spectral power (0.15–0.40 Hz) | ms² |
| `t2m_pre_lf` | Low-frequency HRV spectral power (0.04–0.15 Hz) | ms² |
| `t2m_pre_vlf` | Very-low-frequency HRV spectral power (0.0033–0.04 Hz) | ms² |
| `bp_systolic` | Systolic blood pressure | mmHg |
| `bp_diastolic` | Diastolic blood pressure | mmHg |
| `bp_pam` | Mean arterial pressure | mmHg |
| `bp_pp` | Pulse pressure | mmHg |
| `imc` | Body mass index (BMI) | kg/m² |
| `weight_kg` | Body weight | kg |
| `height_cm` | Height | cm |
| `height_m` | Height represented in meters | m |
| `age_group` | Age category | `60-69`, `70-79`, `80+` in final dataset |
| `sex_category` | Readable sex category derived from `sex` | `Female`, `Male` |
| `sbp_category` | Systolic blood-pressure threshold category | `<140 mmHg`, `>=140 mmHg` |
| `dbp_category` | Diastolic blood-pressure threshold category | `<90 mmHg`, `>=90 mmHg` |
| `bmi_category` | Nutritional-status category for older adults | `Underweight`, `Normal`, `Overweight`, `Obesity` |
| `bmi_reference` | Reference used to assign BMI category | `MINSAL older person (>=60)` in final dataset |

Older-adult BMI categories use the operational thresholds <23 (underweight), 23–<28 (normal), 28–<32 (overweight), and ≥32 kg/m² (obesity). Systolic and diastolic threshold categories are assigned independently using 140 and 90 mmHg, respectively. These categories are descriptive operational labels and **do not establish clinical diagnoses**. The height fields are alternative representations of the same measurement. Mean arterial pressure, pulse pressure, and BMI are mathematically related to other recorded fields and should not be treated as independent measurements when interpreting analyses.

The seven cardiac measures and the principal demographic, anthropometric, blood-pressure, and categorical analytical fields are complete in the final 402 records. The retained metadata field `redcap_repeat_instrument` is entirely empty and should not be treated as an analytical variable.

## Inspection outputs

All inspection outputs were generated from the same **402-record** `dataset_final.csv`, without changing its values.

| Directory | Coverage | Key artifacts |
| --- | --- | --- |
| `HRV_inspected_data/01_hrv_inspection/` | Seven cardiac measures: distributions, descriptive statistics, rank correlations, review-tail counts, and scale diagnostics | `01_hrv_inspection_results.md`, tabular summaries, nine multipanel figures |
| `HRV_inspected_data/02_non_hrv_inspection/` | Age, anthropometry, blood pressure, numerical-representation checks, and descriptive correlations | `02_non_hrv_inspection_results.md`, tabular summaries, eight multipanel figures |
| `HRV_inspected_data/03_category_counts/` | Marginal categories and two-factor cross-tabulations, including empty cells and sparse group support | `03_category_counts_results.md`, tabular summaries, five multipanel figures |

Inspection outputs are descriptive. Unusual observations, distributional tails, and sparse categories were documented, not automatically treated as errors or grounds for exclusion. The stage-specific README files specify the exact outputs and counting conventions.

## Computational demonstration outputs

Three independent demonstration folders use the curated sample to illustrate reuse. They are **examples**, not clinically validated diagnostic models.

**01 — Exploratory data analysis** (`HRV_demonstrations/01_eda_demonstration/`): Descriptive coverage, five primary HRV distributions, demographic and BMI/blood-pressure composition, 20 predefined cross-domain Spearman correlations, and sample-support visualizations. Includes five figures and associated CSV tables.

**02 — K-means clustering** (`HRV_demonstrations/02_kmeans_demonstration/`): Five primary HRV inputs (SDNN, RMSSD, HF, LF, VLF), log(1+x) transformations for spectral variables, standardization, and partitions at k = 2, 3, 4, and 5. Cluster validity is described using Silhouette, Davies–Bouldin, and Calinski–Harabasz indices. The reference partition is **k = 2**, while **k = 3** is displayed in the manuscript figure as an illustrative alternative. The directory preserves membership assignments, metrics, centroid profiles, contextual summaries, figures, and a machine-readable run summary.

**03 — Supervised learning** (`HRV_demonstrations/03_supervised_learning_demonstration/`): Regression of SDNN and RMSSD from non-HRV variables and binary classification of obesity, elevated systolic blood pressure, and elevated diastolic blood pressure from HRV variables. Baseline, linear, random-forest, support-vector, and k-nearest-neighbor models are evaluated with five-fold cross-validation; preprocessing is applied within training folds. The directory includes fold assignments, out-of-fold predictions, metrics, diagnostic figures, and machine-readable summaries. Models are illustrative and do not establish clinical prediction performance.

The preserved outputs provide a record of the published calculations. A reproducible computational rerun requires the separate source code and notebooks used to generate them.

## Manuscript figure

`HRV_manuscript_figures/Figure_2/` contains the multipanel figure accompanying the manuscript in **PDF**, **PNG**, and **SVG** formats. Panels summarize (A) population composition, (B) primary HRV distributions, (C) HRV–physiology correlations, (D) an illustrative k = 3 PCA cluster display, (E) regression performance, and (F) classification ROC-AUC. The included figure is a presentation of outputs archived in the inspection and demonstration directories; the visualization does not replace the underlying tabular results.

## Accessing the files

Extract the deposited archive and work from its top-level `HRV_data_release/` directory. For example:

```bash
tar -xzf HRV_data_release_v1.0.0.tar.gz
cd HRV_data_release
```

If the deposited archive has another filename, substitute that filename in the command above. Read the main analytical dataset with Python and pandas:

```python
import pandas as pd

records = pd.read_csv("HRV_data/dataset_final.csv")
assert records.shape == (402, 25)
print(records[["age", "t2m_pre_sdnn", "t2m_pre_rmssd"]].describe())
```

To inspect the decision path for an original record, use `source_excel_row` across the intermediate CSVs, `data_errors.csv`, and, where applicable, the review or eligibility-exclusion files. Do not equate repeated representations of one source row across files with independent observations.

## Provenance and computational reproducibility

**Final dataset SHA-256:**

```text
60454988ea9e35c440990c135352a4855cccd5487a31b49a33085fdbde543392
```

Verify the distributed CSV against the checksum above:

```bash
sha256sum HRV_data/dataset_final.csv
```

The stage-specific reports and figure manifests provide additional provenance. Some generated report files contain filesystem paths from the original execution environment; those paths are historical run metadata and **are not paths that must exist on another computer**. Use the relative paths documented in this README to locate archived artifacts.

**Reproducibility boundary:** The deposited archive enables direct inspection of the original table, curated/intermediate datasets, QC decisions, numerical outputs, and exported figures. It does **not**, by itself, enable a fresh execution of every preprocessing, inspection, or modeling step, because executable scripts and notebooks are not part of this archive. Nor does it permit recomputing HRV indices from raw beat-to-beat recordings that are not included. The separate code repository and its execution instructions should be linked from the Zenodo metadata when available; the archive should not be described as containing code that it does not contain.

## Data interpretation and responsible reuse

- **Observational sampling:** Associations are descriptive and cannot establish causation or regional population representativeness.
- **Quality-control flags:** Quarantined observations are preserved for review; a flag is not an adjudicated recording error or independently confirmed duplicate participant.
- **Short-term HRV:** Interpretation of HF should account for unmeasured spontaneous respiration; five-minute VLF estimates have limited physiological interpretability.
- **Classification targets:** Operational BMI and blood-pressure thresholds are not equivalent to clinical diagnoses.
- **Computational demonstrations:** Modest classification and regression performance should not be presented as evidence of clinical utility or external validation.
- **Record-level access:** This release intentionally includes original and review-stage physiological records. Public redistribution and reuse must remain consistent with the applicable participant-consent, ethics, and data-protection permissions; a source-row reference is not an anonymization guarantee.

## Citation, license, and correspondence

When citing the dataset, use the **final Zenodo citation generated upon publication**, including its DOI and version. Cite the associated Data Report as applicable. A DOI and public code URL are not asserted in this README because they have not yet been assigned or finalized.

**License:** Specify the approved dataset license in the Zenodo metadata and, if desired, include a matching `LICENSE` file before publication. No license is presumed solely from the presence of files in this archive.

**Manuscript correspondence:** Cristián Núñez-Espinosa, Universidad de Magallanes. See the accompanying manuscript for the complete author list, affiliations, ethics statements, acknowledgments, and funding information.
