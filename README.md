<div align="center">

# HRV Data Report

### An integrated and reproducible heart rate variability resource from older adults in southern Chile

**Physiological data · Documented curation · Population characterization · Computational reuse**

[![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)](environment.yml)
[![License](https://img.shields.io/badge/Code%20license-MIT-2F6F64)](LICENSE)
[![Curated records](https://img.shields.io/badge/Curated%20records-402-557EA5)](#resource-at-a-glance)
[![Zenodo](https://img.shields.io/badge/Zenodo-DOI%20pending-B6A38F)](#data-availability-and-release-status)

**[Overview](#overview) · [Data resource](#data-resource) · [Quick start](#quick-start) · [Workflows](#reconstructing-the-curated-resource) · [Demonstrations](#computational-demonstrations) · [Citation](#citation)**

</div>

---

## Overview

**HRV Data Report** documents the construction, characterization, and computational reuse of an integrated heart rate variability (HRV) and physiological dataset collected from community-dwelling older adults in the **Magallanes and Chilean Antarctic Region, Chile**. The resource brings together short-term cardiac measurements and complementary demographic, anthropometric, and cardiovascular information in a common tabular representation.

The original collection comprised **530 source records**. A documented harmonization, integrity-screening, and eligibility workflow produced **402 curated observations and 25 columns**. The project includes the processing scripts, audit outputs, descriptive inspections, and executable examples required to understand and reproduce the analytical resource.

This is a **physiological data resource**, not a diagnostic system, an autonomic phenotype reference standard, or a clinically validated prediction model. Its contribution is the combination of integrated measurements, explicit quality-control decisions, source-row traceability, and reproducible analytical workflows for subsequent research on physiological variability in later life.

### Why this resource matters

- **Population context** — observations from older adults in the geographically distinctive Magallanes region of southern Chile.
- **Integrated physiology** — HRV measurements coexist with age, sex, anthropometry, body mass index, and blood pressure in the same records.
- **Transparent curation** — accepted, review-suspected, and age-ineligible records are distinguished and accounted for rather than silently discarded.
- **Reproducible characterization** — complementary inspection scripts document distributions, coverage, internal consistency, and categorical subgroup support.
- **Executable reuse** — independent Jupyter notebooks illustrate exploratory analysis, HRV-based clustering, and supervised prediction across physiological domains.

## Resource at a glance

| Characteristic | Curated resource |
|---|---|
| Study setting | Magallanes and Chilean Antarctic Region, southern Chile |
| Study design | Observational, cross-sectional; convenience sample |
| Source collection | 530 records |
| Integrity-review quarantine | 123 records retained separately for review |
| Age-ineligible exclusions | 5 records, following integrity screening |
| **Final analytical dataset** | **402 records × 25 columns** |
| Retention from source | 75.8% |
| Age range | 60–89 years |
| Sex distribution | 294 female; 108 male records |
| Main HRV measurements | SDNN, RMSSD, HF, LF, VLF |
| Complementary cardiac measurements | Mean RR interval, mean heart rate |
| Other physiological domains | Demographics, anthropometry, blood pressure, derived measures and categorical annotations |
| Demonstration notebooks | 3 |
| Demonstration outputs | 17 figures and 27 CSV tables across the three notebooks |

**Data-quality scope.** The seven cardiac variables and the physiological variables used in the published analyses are complete for all 402 curated observations. The file also preserves `redcap_repeat_instrument`, an entirely empty source metadata field; therefore **not every one of the 25 columns is populated**. This distinction matters when interpreting completeness claims.

## Contents

- [Data resource](#data-resource)
- [Data construction and quality control](#data-construction-and-quality-control)
- [Repository structure](#repository-structure)
- [Data availability and release status](#data-availability-and-release-status)
- [Software requirements](#software-requirements)
- [Installation](#installation)
- [Quick start](#quick-start)
- [Reconstructing the curated resource](#reconstructing-the-curated-resource)
- [Descriptive inspection](#descriptive-inspection)
- [Computational demonstrations](#computational-demonstrations)
- [Outputs and provenance](#outputs-and-provenance)
- [Interpretation and limitations](#interpretation-and-limitations)
- [Reproducibility and traceability](#reproducibility-and-traceability)
- [Citation](#citation)
- [License and responsible sharing](#license-and-responsible-sharing)
- [Contact](#contact)

---

## Data resource

### Primary data file

The main entry point for analysis is

```text
HRV_data_release/HRV_data/dataset_final.csv
```

This file holds **402 curated observations × 25 columns**. It is the common input used by all three demonstration notebooks and by the descriptive inspection scripts.

### Variable groups

| Domain | Columns | Description |
|---|---|---|
| Source traceability | `source_excel_row` | Original workbook row reference; **not** a verified person identifier |
| Source metadata | `redcap_repeat_instrument` | Retained, entirely empty field from the source export |
| Demographics | `age`, `sex` | Age and original coded sex measurement |
| HRV — time domain | `t2m_pre_sdnn`, `t2m_pre_rmssd` | Short-term HRV indices |
| HRV — frequency domain | `t2m_pre_hf`, `t2m_pre_lf`, `t2m_pre_vlf` | HF, LF, and VLF spectral measures |
| Complementary cardiac | `t2m_pre_mean_rr`, `t2m_pre_mean_hr` | Mean RR interval and mean heart rate |
| Anthropometry | `weight_kg`, `height_cm`, `height_m`, `imc` | Weight, height, and BMI |
| Cardiovascular | `bp_systolic`, `bp_diastolic`, `bp_pam`, `bp_pp` | SBP, DBP, mean arterial pressure, and pulse pressure |
| Derived categorical annotations | `age_group`, `sex_category`, `bmi_category`, `bmi_reference`, `sbp_category`, `dbp_category` | Analytical labels, including the applicable BMI reference |

**Note on the 25 columns.** The table includes derived quantities, alternate representations (such as centimeters and meters), categorical annotations, and source metadata. It should not be interpreted as 25 independent physiological measurements.

### Categorical definitions

| Factor | Operational categories |
|---|---|
| Age | `60-69`, `70-79`, `80+` in the final dataset |
| Sex | `Female`, `Male` |
| BMI for older adults | Underweight `<23`; Normal `23–<28`; Overweight `28–<32`; Obesity `≥32` |
| Systolic blood pressure | `<140 mmHg`, `>=140 mmHg` |
| Diastolic blood pressure | `<90 mmHg`, `>=90 mmHg` |

The BMI thresholds follow the older-adult operational categories used by the preprocessing workflow. SBP and DBP categories are **defined independently**. These measurements and derived categories do not by themselves establish medical diagnoses.

### Population composition

| Group | Counts |
|---|---|
| Age 60–69 / 70–79 / 80+ | 184 / 190 / 28 |
| Female / Male | 294 / 108 |
| Underweight / Normal / Overweight / Obesity | 17 / 118 / 117 / 150 |
| SBP `>=140 mmHg` | 104 |
| DBP `>=90 mmHg` | 48 |

An example of the population characterization generated by the EDA notebook is shown below. This image is part of the current working-tree results and will display on GitHub **only if the corresponding results folder is included in the repository**.

![Population composition from the curated HRV dataset](HRV_data_release/HRV_demonstrations/01_eda_demonstration/figures/01_population_composition.png)

*Population composition generated from the 402 curated records. The project also provides HRV distribution and cross-domain correlation figures under the same demonstration folder.*

---

## Data construction and quality control

The processing pipeline deliberately separates **numerical harmonization**, **record-integrity review**, **categorical construction**, **eligibility filtering**, and **cross-stage verification**.

```mermaid
flowchart TD
    A[Source workbook — 530 records] --> B[01 — Harmonize and validate]
    B --> C[01b — Integrity and profile screening]
    C --> D[407 review-clear records]
    C --> Q[123 review-suspected records]
    D --> E[02 — Derive physiological categories]
    E --> F[03 — Apply age eligibility]
    F --> G[402 curated records]
    F --> H[5 age-ineligible records]
    G --> I[04 — Cross-stage audit]
    I --> J[Descriptive inspections]
    I --> K[EDA · K-means · Supervised learning]
```

### Processing principles

1. **Preserve the source.** The input workbook is not overwritten; original cardiac measurements are not altered to force expected physiological patterns.
2. **Document findings.** Parsing events, numerical inconsistencies, and record-level review reasons are exported into audit files.
3. **Flag possible overlap without asserting identity.** Exact, near-matching, partially matching, and selected HF/VLF-swapped cardiac profiles prompt integrity review. Similarity does not prove that records belong to the same person.
4. **Separate review from eligibility.** The 123 review-suspected records are placed in a separate file before the five age-ineligible records are excluded.
5. **Verify the final cohort.** The final stage checks record partitions, variable preservation, and consistency of derived fields.

The **402-record dataset is an analytical cohort**, not a population-representative sample or a guaranteed set of independently verified unique participants.

---

## Repository structure

The following layout reflects the supplied project snapshot. `HRV_data_release/` currently exists in the working tree; whether every asset should be published directly to GitHub or archived separately on Zenodo must be finalized before public distribution.

```text
HRV_data_report/
├── README.md
├── LICENSE
├── environment.yml
├── .gitignore
│
├── src/
│   ├── data_preprocessing/
│   │   ├── 01_cleaning_and_validation.py
│   │   ├── 01b_integrity_and_duplicate_review.py
│   │   ├── 02_variable_categorization.py
│   │   ├── 03_final_cohort_construction.py
│   │   └── 04_preprocessing_summary.py
│   └── data_inspection/
│       ├── 01_hrv_inspection.py
│       ├── 02_non_hrv_inspection.py
│       └── 03_category_counts.py
│
├── notebooks/
│   ├── README_HRV_demonstrations.md
│   ├── 01_eda_demonstration.ipynb
│   ├── 02_kmeans_demonstration.ipynb
│   └── 03_supervised_learning_demonstration.ipynb
│
└── HRV_data_release/
    ├── raw_data/
    │   └── Basal v2.xlsx
    ├── HRV_data/
    │   ├── dataset_clean.csv
    │   ├── data_errors.csv
    │   ├── error_examples.csv
    │   ├── dataset_review_clear.csv
    │   ├── dataset_review_suspected.csv
    │   ├── dataset_categorized.csv
    │   ├── dataset_final.csv
    │   ├── dataset_excluded.csv
    │   └── preprocessing_summary.md
    ├── HRV_inspected_data/
    │   ├── 01_hrv_inspection/
    │   ├── 02_non_hrv_inspection/
    │   └── 03_category_counts/
    └── HRV_demonstrations/
        ├── 01_eda_demonstration/
        ├── 02_kmeans_demonstration/
        └── 03_supervised_learning_demonstration/
```

Each inspection and demonstration directory contains its own generated tables, figures, and/or machine-readable or Markdown summaries. The separate manuscript Figure 2 notebook developed during manuscript preparation is **not included in this source ZIP**; it should be added to the public repository explicitly if publication-figure reproduction is in scope.

## Data availability and release status

> **Release status — publication links pending.** The project currently has a complete local working-tree release. A public Zenodo record, dataset DOI, manuscript DOI, and confirmed final GitHub location have **not** been provided for this project. The references below are intentional placeholders, not active publication claims.

| Asset | Planned location | Status |
|---|---|---|
| Source code and notebooks | `https://github.com/OWNER/HRV_data_report` | **Replace** with final public repository URL |
| Curated dataset and approved release artifacts | `https://doi.org/10.5281/zenodo.REPLACE_WITH_ID` | **Pending Zenodo deposit and data-sharing review** |
| Associated manuscript | `https://doi.org/REPLACE_WITH_MANUSCRIPT_DOI` | **Pending publication** |
| Versioned release | `v1.0` or final version selected at deposit | **Not yet frozen** |

**Recommended distribution model.** GitHub can host the documented scripts, notebooks, environment, and approved small examples. Zenodo can hold the frozen, approved version of the curated resource, audit outputs, figures, and other data assets. The release manifest, checksums, data license, and final list of distributable files should be finalized together with the archive.

**Important.** The current local snapshot contains `raw_data/Basal v2.xlsx` and record-level audit tables. **Do not assume these files are cleared for unrestricted public redistribution.** Review the study consent, ethics approvals, applicable data-protection requirements, and potential direct or indirect identifiers before publishing either the workbook or a row-level dataset. A public repository should not expose source records merely because they exist in the working directory.

---

## Software requirements

The repository supplies an [`environment.yml`](environment.yml) configuration using **Python 3.10** and Conda. It includes the scientific Python, visualization, statistics, and Jupyter packages used throughout the workflows.

| Software | Purpose |
|---|---|
| Python 3.10 | Main execution environment |
| pandas, NumPy, SciPy | Tabular processing and numerical analysis |
| scikit-learn, statsmodels, scikit-posthocs | Statistical analysis and machine learning |
| Matplotlib, Seaborn | Graphics and inspection panels |
| JupyterLab, Notebook, IPython | Interactive demonstrations |
| openpyxl, xlsxwriter | Spreadsheet input/output |
| PyYAML, tqdm, tabulate, joblib | Supporting utilities |

The environment also includes `umap-learn`, `python-igraph`, and `leidenalg` for compatibility with related analysis workflows. **A GPU is not required** for the three published demonstration notebooks.

## Installation

### 1. Obtain the project

Clone the public repository **after its final location has been confirmed**:

```bash
# Replace this placeholder with the actual repository Git URL.
git clone <REPOSITORY_GIT_URL>
cd HRV_data_report
```

Alternatively, work directly from a downloaded project archive.

### 2. Create the Conda environment

```bash
conda env create -f environment.yml
conda activate hrv_data_report
```

For notebook execution, launch Jupyter from the project root:

```bash
jupyter lab
```

### 3. Confirm the approved data input

The demonstrations expect:

```text
HRV_data_release/HRV_data/dataset_final.csv
```

If the published GitHub repository does not distribute the dataset, first download and place the **approved curated release** from Zenodo at this location (link pending).

---

## Quick start

### Explore the curated dataset

```python
from pathlib import Path
import pandas as pd

path = Path("HRV_data_release/HRV_data/dataset_final.csv")
df = pd.read_csv(path)

print(df.shape)  # Expected published cohort: (402, 25)
print(df[["age", "sex_category", "t2m_pre_sdnn", "t2m_pre_rmssd"]].head())

hrv = [
    "t2m_pre_sdnn", "t2m_pre_rmssd", "t2m_pre_hf",
    "t2m_pre_lf", "t2m_pre_vlf",
]
print(df[hrv].describe())
```

### Run the demonstrations

Start Jupyter and execute the three notebooks from `notebooks/` in order:

```text
01_eda_demonstration.ipynb
02_kmeans_demonstration.ipynb
03_supervised_learning_demonstration.ipynb
```

Each notebook reads the same curated dataset, validates expected inputs, and writes its results to a dedicated directory under `HRV_data_release/HRV_demonstrations/`. The notebooks do **not** depend on one another's outputs and can also be run independently.

For methodology, model settings, output inventories, and notebook-specific interpretation guidance, consult [`notebooks/README_HRV_demonstrations.md`](notebooks/README_HRV_demonstrations.md).

---

## Reconstructing the curated resource

Run the five preprocessing scripts **in the order shown**, from the repository root. This requires access to the authorized source workbook at `HRV_data_release/raw_data/Basal v2.xlsx`.

```bash
python src/data_preprocessing/01_cleaning_and_validation.py
python src/data_preprocessing/01b_integrity_and_duplicate_review.py
python src/data_preprocessing/02_variable_categorization.py
python src/data_preprocessing/03_final_cohort_construction.py
python src/data_preprocessing/04_preprocessing_summary.py
```

| Stage | Script | Principal output |
|---|---|---|
| 01 | `01_cleaning_and_validation.py` | `dataset_clean.csv`, `data_errors.csv`, `error_examples.csv` |
| 01b | `01b_integrity_and_duplicate_review.py` | `dataset_review_clear.csv`, `dataset_review_suspected.csv` |
| 02 | `02_variable_categorization.py` | `dataset_categorized.csv` |
| 03 | `03_final_cohort_construction.py` | `dataset_final.csv`, `dataset_excluded.csv` |
| 04 | `04_preprocessing_summary.py` | `preprocessing_summary.md` and cross-stage verification |

All default paths are resolved relative to the project directory by the scripts themselves. Command-line options are available for supplying alternative input and output locations; use `--help` on an individual script to see its supported parameters.

### Expected cohort accounting

```text
530 source records
 ├── 123 review-suspected records
 └── 407 review-clear records
      ├── 5 age-ineligible records (<60 years)
      └── 402 final curated records
```

The 123 review-suspected records are **quarantined, not declared to be definitively erroneous or duplicated individuals**. Reconstruction from a different source snapshot may produce different counts; the pipeline does not simply hard-code the observed 123/407 partition.

---

## Descriptive inspection

After creating or obtaining `dataset_final.csv`, execute the three complementary inspection scripts:

```bash
python src/data_inspection/01_hrv_inspection.py
python src/data_inspection/02_non_hrv_inspection.py
python src/data_inspection/03_category_counts.py
```

| Inspection | Scope | Output directory |
|---|---|---|
| HRV and cardiac measures | Completeness, distributions, dispersion, outliers, relationships | `HRV_inspected_data/01_hrv_inspection/` |
| Non-HRV measurements | Demographic, anthropometric and cardiovascular numerical profiles | `HRV_inspected_data/02_non_hrv_inspection/` |
| Categorical coverage | Marginal categories, cross-tabulations, sparse combinations and consistency | `HRV_inspected_data/03_category_counts/` |

The outputs include CSV summary tables, multipanel figures, and narrative or methodological documentation. These scripts are **descriptive** and do not alter the accepted dataset.

---

## Computational demonstrations

The repository includes three standalone worked examples. They illustrate analytical **feasibility and reproducibility**, not optimized algorithmic performance or validated clinical inference.

| Notebook | Inputs and task | Main outputs |
|---|---|---|
| [`01_eda_demonstration.ipynb`](notebooks/01_eda_demonstration.ipynb) | Population coverage, distributional characterization, 20 HRV–context Spearman comparisons | **5 figures**, **8 CSV tables** |
| [`02_kmeans_demonstration.ipynb`](notebooks/02_kmeans_demonstration.ipynb) | HRV-only K-means for `k = 2, 3, 4, 5`, internal validation, shared PCA visualization, contextual characterization | **5 figures**, **9 CSV tables** |
| [`03_supervised_learning_demonstration.ipynb`](notebooks/03_supervised_learning_demonstration.ipynb) | Two non-HRV → HRV regressions and three HRV → physiological-category classifications | **7 figures**, **10 CSV tables** |

### 01 — Exploratory data analysis

Characterizes the analytical cohort, presents the five primary HRV distributions, and explores their relationships with age, BMI, systolic blood pressure, and diastolic blood pressure. It also examines coverage and sparsity across categorical combinations. The predefined 20 cross-domain comparisons are descriptive; no hypothesis tests are introduced by this notebook.

### 02 — Unsupervised learning

Constructs K-means partitions from SDNN, RMSSD, HF, LF, and VLF. HF, LF, and VLF are `log1p`-transformed for the clustering representation, then all five features are standardized. Four cluster counts are compared using Silhouette, Davies–Bouldin, and Calinski–Harabasz indices. Age, BMI, blood pressure, and categories are used **only for contextual characterization**, not to build the clusters. The clusters should not be interpreted as established autonomic phenotypes.

### 03 — Supervised regression and classification

Five tasks demonstrate prediction in **both directions across physiological domains**:

| Task family | Predictors | Targets |
|---|---|---|
| Regression | Age, sex, weight, height, SBP, DBP | SDNN; RMSSD |
| Classification | SDNN, RMSSD, HF, LF, VLF | Obesity; elevated SBP; elevated DBP |

The implementation compares four standard algorithms against a corresponding dummy baseline for each task. It uses **five-fold randomized stratified evaluation** — target-quantile bins for regression and binary-class labels for classification — with preprocessing fitted within training folds. Classification uses a fixed balanced-class-weight policy where supported. Hyperparameter optimization is not performed. Results are reported transparently, including weak or negative out-of-sample predictive performance.

### Representative outputs

The HRV-distribution example below is generated directly by notebook 01.

![Primary HRV distributions from the curated dataset](HRV_data_release/HRV_demonstrations/01_eda_demonstration/figures/02_hrv_distributions.png)

*Distributional heterogeneity motivates careful representation and preprocessing choices. These plots describe the released measurements rather than establishing clinical thresholds.*

---

## Outputs and provenance

The processing and demonstration stages produce separate, inspectable artifacts.

| Location | Role |
|---|---|
| `HRV_data_release/HRV_data/` | Curated and intermediate datasets, quarantine files, issues and preprocessing summary |
| `HRV_data_release/HRV_inspected_data/` | Descriptive tables, multipanel figures, methodological inspection reports |
| `HRV_data_release/HRV_demonstrations/01_eda_demonstration/` | Cohort characterization, correlation tables, figures and run summary |
| `HRV_data_release/HRV_demonstrations/02_kmeans_demonstration/` | Partition assignments, validation metrics, cluster profiles and figures |
| `HRV_data_release/HRV_demonstrations/03_supervised_learning_demonstration/` | Fold assignments, out-of-fold predictions, model metrics, figures and run summaries |

Source-record references are retained across the processing stages. The notebooks also include reproducibility settings and generate metadata or summaries appropriate to their workflows. The original workbook must not be modified as part of a reproduction run.

When distributing a frozen release, preserve the same correspondence among **dataset version, code revision, generated outputs, and documented parameters**. A checksums file and manifest are recommended for the final Zenodo archive, but are **not claimed to be present in this snapshot**.

---

## Interpretation and limitations

This resource was collected from an observational, cross-sectional, non-probabilistic convenience sample in one regional setting. Its composition is uneven across sex, older age bands, and some nutritional and blood pressure categories. Accordingly, the observations do **not** establish regional or national prevalence estimates, representative clinical reference ranges, or causal relationships.

The public-facing analytical dataset contains **derived HRV measurements**, not the original beat-to-beat recordings. Users cannot reconstruct raw ECG/RR signals or independently repeat signal-level artifact correction from this CSV alone. HRV indices also differ in units, ranges, and distributional skewness; subsequent analyses should account for those properties.

No computational demonstration is intended as a validated clinical classifier. Particularly for small or imbalanced groups, predictive findings require independent cohorts and external validation before any generalization. The provenance and review metadata describe **source rows**, not independently verified individual identities.

## Reproducibility and traceability

Reproduction is supported through:

- deterministic, ordered preprocessing stages with source-row tracking;
- explicit separation of review-suspected and age-ineligible records;
- documented categorical thresholds and numerical validation rules;
- cross-stage consistency checks and exported audit records;
- fixed seeds and declared evaluation procedures in model demonstrations;
- preprocessing fitted on training subsets for supervised prediction;
- preserved prediction-level and fold-level outputs, not only summary figures.

**Recommended verification after running the pipeline**

```bash
python src/data_preprocessing/04_preprocessing_summary.py
```

**Recommended verification before publication** — confirm that the uploaded dataset and its accompanying outputs belong to the same frozen revision; record the final file-level checksums and verify that row-level release assets comply with the applicable human-subjects data-sharing conditions.

---

## Citation

A public dataset DOI and manuscript DOI have **not yet been assigned in the project materials**. Replace the following fields after the release is finalized.

**Dataset citation — pending**

> **[DATASET AUTHORS — TO BE CONFIRMED]** (2026). *HRV Data Report — An integrated physiological and heart rate variability resource from older adults in southern Chile* (Version **[VERSION]**) [Data set]. Zenodo. **https://doi.org/10.5281/zenodo.REPLACE_WITH_ID**

**Associated Data Report — pending**

> **[MANUSCRIPT AUTHORS — TO BE CONFIRMED]**. *[FINAL MANUSCRIPT TITLE]*. **[JOURNAL / PREPRINT]**. **https://doi.org/REPLACE_WITH_MANUSCRIPT_DOI**

Once an archive exists, provide its exact title, author order, final version, DOI, and preferably machine-readable `CITATION.cff` metadata. Avoid citing an unissued Zenodo record as a completed deposit.

## License and responsible sharing

The repository snapshot includes an **MIT License** in [`LICENSE`](LICENSE) for the software, with a copyright notice identifying **NIM-ACh**. Confirm that the copyright attribution remains appropriate for the final GitHub organization and contributing institutions.

**A code license is not automatically a data-sharing authorization.** Before public release, confirm the legal and ethical basis for distributing the source workbook, curated participant-level records, quarantined records, and audit exports. Specify an explicit data license (or applicable access restrictions) with the archived dataset. Do not assign a CC license to participant-level data merely by analogy with other lab repositories.

The study manuscript reports ethics approvals from the University of Chile (**ACTA No. 029-18/05/2022**) and the University of Magallanes (**No. 008/SH/2022**). The permitted scope of downstream disclosure and redistribution must be checked against the relevant approval and informed-consent documents.

## Contact

For research questions, documentation issues, and reproducibility reports, use the issue tracker associated with the **final public repository** once confirmed.

- **Research group** — [NIM-ACh](https://github.com/nim-ach)
- **Corresponding author / project contact** — **Cristian Núñez | cristian.nunez@umag.cl**

---

<div align="center">

**An integrated, documented, and reusable resource for computational research on HRV and physiological variability in later life.**

*Southern Chile · Transparent curation · Reproducible analysis*

</div>
