# HRV Data Report — Computational Demonstrations

## Purpose and scope

This directory contains three independent, reproducible notebooks illustrating the analytical reuse of the curated heart rate variability (HRV) and physiological dataset from older adults in southern Chile. The demonstrations cover exploratory data analysis (EDA), unsupervised learning, and supervised prediction. They are intended to establish that the released data support different computational workflows, **not** to benchmark algorithms exhaustively, discover validated clinical phenotypes, or establish diagnostic models.

The demonstrations operate on the **same curated dataset** and preserve its original numerical measurements, source-record identifiers, and categorical definitions. The accepted analytical resource contains **402 records** and **25 columns** following the documented preprocessing and quality-control workflow. The identifier `source_excel_row` preserves workbook-level traceability; it is **not** an independently verified participant identifier.

| Order | Notebook | Primary demonstration | Models or estimators | Expected figures | Expected CSV tables |
|---|---|---|---|---:|---:|
| 01 | `01_eda_demonstration.ipynb` | Descriptive characterization and cross-domain exploration | Descriptive statistics, Spearman correlation | 5 | 8 |
| 02 | `02_kmeans_demonstration.ipynb` | Alternative HRV-based partitions and contextual profiling | K-means, PCA, internal clustering metrics | 5 | 9 |
| 03 | `03_supervised_learning_demonstration.ipynb` | Prediction across physiological domains | Four algorithms plus a baseline for each task | 7 | 10 |
| **Total** | **3 notebooks** | | | **17** | **27** |

These graphics are **demonstration and diagnostic outputs**, not the assembled figures for the manuscript. A separate figure-construction notebook may reuse the exported tables and predictions without rerunning the analyses.

## Repository layout

The notebooks belong in `notebooks/`. Their input is produced by `src/data_preprocessing/`, and their outputs are written under the release directory.

```text
HRV_data_report/
├── HRV_data_release/
│   ├── raw_data/
│   ├── HRV_data/
│   │   └── dataset_final.csv
│   ├── HRV_inspected_data/
│   └── HRV_demonstrations/
│       ├── 01_eda_demonstration/
│       │   ├── tables/
│       │   ├── figures/
│       │   └── EDA_demonstration_summary.md
│       ├── 02_kmeans_demonstration/
│       │   ├── tables/
│       │   ├── figures/
│       │   ├── 02_kmeans_demonstration_results.md
│       │   └── 02_kmeans_demonstration_summary.json
│       └── 03_supervised_learning_demonstration/
│           ├── tables/
│           ├── figures/
│           ├── 03_supervised_learning_demonstration_results.md
│           └── 03_supervised_learning_demonstration_summary.json
├── notebooks/
│   ├── README.md                        # This document
│   ├── 01_eda_demonstration.ipynb
│   ├── 02_kmeans_demonstration.ipynb
│   └── 03_supervised_learning_demonstration.ipynb
├── src/
│   ├── data_preprocessing/
│   └── data_inspection/
└── README.md                            # Repository-level documentation
```

All three notebooks locate `HRV_data_release/HRV_data/dataset_final.csv` automatically when started from the repository root or `notebooks/` directory. They provide `INPUT_FILE_OVERRIDE` and `PROJECT_ROOT_OVERRIDE` settings for intentional alternative locations. Output folders are created automatically. The source CSV is read without modification; analyses do **not** remove, impute, recategorize, or overwrite source records.

## Requirements and execution

A Python environment with Jupyter, NumPy, pandas, Matplotlib, Seaborn, SciPy, scikit-learn, and IPython is required. The notebooks do not specify or require a particular pinned package version in this document. The source preprocessor's dependency requirements are documented separately.

1. Complete preprocessing and confirm the presence of `HRV_data_release/HRV_data/dataset_final.csv`.
2. From the repository root, start Jupyter with `jupyter lab` (or `jupyter notebook`).
3. Open and execute `notebooks/01_eda_demonstration.ipynb`, then `02_kmeans_demonstration.ipynb`, and finally `03_supervised_learning_demonstration.ipynb`.
4. Review the notebook outputs and the corresponding `tables/`, `figures/`, and generated summary files in the release directory.

The notebooks are **independent** after the shared input dataset is available. The listed order supports a progressive interpretation of the dataset and does not imply a computational dependency between demonstrations.

Every run records source-file provenance, including a SHA-256 checksum. The source is checked for inadvertent modification during execution. Re-executing a notebook refreshes its designated generated outputs, so preserve or version previous releases when comparisons across runs are required. The documented scripts only remove specifically named obsolete supervised-demonstration outputs from the older distance-aware implementation.

---

## 01 — Exploratory Data Analysis

**Notebook:** `01_eda_demonstration.ipynb`  
**Output folder:** `HRV_data_release/HRV_demonstrations/01_eda_demonstration/`

### Analytical questions and methods

The EDA demonstration documents what the resource contains and illustrates its ability to support comparisons of numerical representations and exploratory relationships across physiological domains. It includes the seven cardiac measurements (SDNN, RMSSD, HF, LF, VLF, mean RR, mean HR) and eight non-HRV continuous measurements (age, weight, height, BMI, SBP, DBP, mean arterial pressure, and pulse pressure).

Numerical profiles describe valid and missing observations, mean, median, standard deviation, selected quantiles, minimum, maximum, skewness, excess kurtosis, and counts beyond 1.5 × IQR fences. These fences describe distributional tails **without excluding or changing observations**. Histograms with density estimates focus on SDNN, RMSSD, HF, LF, and VLF. The spectral components may use `log1p` **only for visualization**; recorded-scale statistics remain unchanged.

Categorical coverage is summarized for age groups, sex, BMI-based nutritional status, and independent SBP and DBP categories. The notebook additionally computes a **predefined 4 × 5 matrix of 20 Spearman rank correlations** between age, BMI, SBP, and DBP and the five primary HRV measurements. Four prespecified pairs are illustrated using scatterplots and quantile-binned medians/interquartile ranges. Finally, an age-group × BMI-category count table illustrates subgroup availability. These operations are descriptive and introduce no hypothesis tests, inferential comparisons, or factorial models.

### Figure inventory

| File in `figures/` | Description |
|---|---|
| `01_population_composition.png` | Five marginal categorical distributions and cohort summary |
| `02_hrv_distributions.png` | Distribution profiles of five primary HRV measurements |
| `03_cross_domain_spearman.png` | Heatmap of the 20 predefined cross-domain Spearman coefficients |
| `04_selected_relationships.png` | Four cross-domain scatterplots with descriptive binned profiles |
| `05_age_bmi_support.png` | Age-group × BMI-category cell counts |

### Principal data exports

The eight CSV tables are `eda_variable_coverage.csv`, `eda_category_composition.csv`, `eda_numerical_profiles.csv`, `eda_cross_domain_spearman_long.csv`, `eda_cross_domain_spearman_matrix.csv`, `eda_age_bmi_support.csv`, `figure_manifest.csv`, and `run_information.csv`. The notebook also writes `EDA_demonstration_summary.md`.

**Interpretation boundary:** The correlation coefficients and plotted patterns are observational descriptions, not evidence of causality or clinical group effects. Full univariable and two-factor HRV analyses are deliberately left to a separate research manuscript.

---

## 02 — K-means Clustering Demonstration

**Notebook:** `02_kmeans_demonstration.ipynb`  
**Output folder:** `HRV_data_release/HRV_demonstrations/02_kmeans_demonstration/`

### Clustering design

K-means is fitted **exclusively to five HRV input variables**, namely SDNN, RMSSD, HF, LF, and VLF. No demographic, anthropometric, or blood-pressure measurement contributes to cluster formation. HF, LF, and VLF are transformed using `log1p` because of their nonnegative values and asymmetric distributions, after which all five transformed/input variables are standardized to unit variance.

The notebook evaluates four predefined configurations, **k = 2, 3, 4, and 5**, using `n_init=50`, `max_iter=500`, and random state `42`. This is a fixed demonstration, not a broad hyperparameter search. Each partition is described using **Silhouette**, **Davies–Bouldin**, and **Calinski–Harabasz** internal criteria, along with cluster sizes and proportions. A common two-component PCA projection is used to illustrate the assignments for each value of k; PCA is for visualization, not an alternative clustering input.

For concise contextual description, a **reference partition** is chosen by combining the rankings of the three internal metrics, favoring higher Silhouette and Calinski–Harabasz and lower Davies–Bouldin values. This reference supports deeper description; it is not interpreted as a universally optimal or biologically validated number of clusters.

HRV profiles are described with original-scale medians and interquartile ranges, together with standardized clustering-space centroids. **After cluster formation**, the groups are described using age, BMI, SBP, DBP, and the categorical factors for sex, age, nutritional status, SBP, and DBP. These contextual variables are not retroactively included in the cluster definition. Categorical tables report within-cluster proportions and verify that category counts reconcile with cluster sizes.

### Figure inventory

| File in `figures/` | Description |
|---|---|
| `01_partition_metric_overview.png` | Internal metrics and smallest-cluster proportion across k values |
| `02_pca_partition_grid.png` | Four K-means partitions on the same PCA axes |
| `03_centroid_heatmaps_by_k.png` | Standardized HRV centroid profiles for all four partitions |
| `04_reference_partition_context_profiles.png` | Age, BMI, SBP, DBP, sex composition, and group sizes |
| `05_reference_partition_profile_heatmaps.png` | HRV and non-HRV cluster-level descriptive summaries |

### Data exports

Nine CSV tables are generated: `01_cluster_input_manifest.csv`, `02_partition_metrics.csv`, `03_cluster_sizes_by_k.csv`, `04_cluster_assignments_by_k.csv`, `05_centroid_profiles_standardized.csv`, `06_reference_cluster_context_summary.csv`, `07_reference_cluster_hrv_summary.csv`, `08_reference_cluster_category_composition.csv`, and `09_figure_manifest.csv`. Additional summaries are written as `02_kmeans_demonstration_results.md` and `02_kmeans_demonstration_summary.json`.

**Interpretation boundary:** K-means constructs geometric partitions of the selected HRV representation. Cluster identifiers are analytical labels, not inferred disease states or validated autonomic phenotypes. The contextual summaries are descriptive and do not involve formal between-cluster inference.

---

## 03 — Supervised Learning Demonstration

**Notebook:** `03_supervised_learning_demonstration.ipynb`  
**Output folder:** `HRV_data_release/HRV_demonstrations/03_supervised_learning_demonstration/`

### Predictive task definitions

This notebook illustrates **two complementary directions of prediction** using the same curated resource.

| Direction | Task | Input variables | Target |
|---|---|---|---|
| Non-HRV → HRV | Regression 1 | Age, sex, weight, height, SBP, DBP | SDNN |
| Non-HRV → HRV | Regression 2 | Age, sex, weight, height, SBP, DBP | RMSSD |
| HRV → non-HRV | Classification 1 | SDNN, RMSSD, HF, LF, VLF | Obesity (BMI ≥ 32) |
| HRV → non-HRV | Classification 2 | SDNN, RMSSD, HF, LF, VLF | Elevated SBP (≥ 140 mmHg) |
| HRV → non-HRV | Classification 3 | SDNN, RMSSD, HF, LF, VLF | Elevated DBP (≥ 90 mmHg) |

The binary outcomes are derived from the previously established dataset categories. BMI, mean arterial pressure, and pulse pressure are not added as redundant regression predictors. Mean RR and mean HR are not used in the classifier feature set.

### Models and evaluation protocol

Each regression task compares a default **Dummy Regressor** with **Linear Regression, Random Forest Regressor, Support Vector Regression (SVR), and K-Nearest Neighbors Regressor**. Each classification task compares a default **Dummy Classifier** with **Logistic Regression, Random Forest Classifier, Support Vector Classification (SVC), and K-Nearest Neighbors Classifier**.

All tasks use **five-fold randomized stratified cross-validation**, with `shuffle=True` and random state `42`. Regression splits are stratified using **up to ten quantile bins of the respective continuous target**, reduced automatically if repeated values prevent suitable strata. Classification splits are stratified independently using the binary outcome for each task. Thus, each task has its own reproducible fold assignments, and each record receives exactly one out-of-fold prediction per model and task.

Numerical transformations and categorical encodings used by supervised models are fitted **within each training fold only**. Continuous non-HRV predictors are standardized and sex is encoded for regression. The classification pipelines standardize SDNN/RMSSD and use `log1p` followed by standardization for HF/LF/VLF. Preprocessing learned from a held-out fold is never used in model fitting. The baseline models do not require these transformations.

No hyperparameter optimization is performed. Algorithms use fixed default settings except for the random seed used where relevant and a prespecified `class_weight="balanced"` for Logistic Regression, Random Forest Classifier, and SVC. Dummy and KNN classifiers retain their defaults. Class weights are determined within training folds; there is no oversampling, synthetic-data generation, or class-based exclusion.

**Regression metrics** are MAE, RMSE, and R². **Classification metrics** are balanced accuracy, positive-class F1-score, ROC-AUC, and average precision. Primary metrics are calculated on the held-out portion of each fold and reported as **mean and sample standard deviation across folds**. ROC-AUC and average precision are **not** calculated by pooling scores across different held-out models. Out-of-fold predictions remain available for record-level error inspection and pooled confusion matrices. The classification curves summarize fold-wise ROC/precision–recall behavior.

### Figure inventory

| File in `figures/` | Description |
|---|---|
| `01_stratified_split_diagnostics.png` | Fold sizes, regression-target bins, and classification balance |
| `02_regression_oof_scatter.png` | Observed-versus-predicted values for SDNN and RMSSD |
| `03_regression_residuals.png` | Regression error patterns |
| `04_regression_model_comparison.png` | Regression model/baseline summaries |
| `05_classification_roc_pr_curves.png` | Fold-wise ROC and precision–recall curves |
| `06_classification_confusion_matrices.png` | Pooled out-of-fold confusion matrices |
| `07_classification_metric_summary.png` | Comparative classification metric summaries |

### Data exports

The ten CSV tables are `01_class_balance.csv`, `02_stratified_fold_diagnostics.csv`, `03_stratified_fold_assignments.csv`, `04_regression_oof_predictions.csv`, `05_regression_metrics_by_fold.csv`, `06_regression_metrics_fold_summary.csv`, `07_classification_oof_predictions.csv`, `08_classification_metrics_by_fold.csv`, `09_classification_metrics_fold_summary.csv`, and `10_figure_manifest.csv`. The notebook also generates `03_supervised_learning_demonstration_results.md` and `03_supervised_learning_demonstration_summary.json`.

### Interpretation of the demonstrated performance

The completed 402-record evaluation shows **limited predictive performance overall**, with several models performing close to their baselines. This is a valid outcome for a data-reuse demonstration. The intended contribution is the transparent formulation, execution, and evaluation of distinct supervised tasks using a common resource, **not** a claim of strong predictive utility, clinical classification performance, or generalizability. All five tasks and their baselines are retained regardless of observed performance.

---

## Data integrity and interpretation boundaries

1. **Fixed analytical cohort.** All demonstrations use the accepted 402-record dataset. The 123 records set aside during integrity review and the five subsequently excluded for age eligibility are not silently reintroduced.
2. **No mutation of the release data.** The notebooks read the source CSV, generate independent results, and check its checksum; distributional outliers are not deleted and HRV values are not repaired or imputed.
3. **No verified participant identity.** `source_excel_row` identifies workbook observations; neither the demonstrations nor the source field alone verifies that every record is a different individual.
4. **No inferential claims from descriptive views.** Cross-domain EDA and post-clustering profiles are observational descriptions. The predictive demonstration evaluates held-out performance but does not support clinical deployment or causal claims.
5. **No exhaustive benchmarking.** K-means explores a small fixed set of partitions, and supervised methods use fixed configurations without HPO. Models and tasks were not selected on the basis of favorable results.
6. **No replacement for the HRV analysis manuscript.** Unifactorial effects, confidence intervals, multiple-testing corrections, conditional associations, and factorial interpretations are outside the demonstrations' scope.
7. **Source provenance and public release.** Any distribution of participant-level records or audit traces must remain consistent with the project's data-sharing permissions and ethics approvals; local computational reproducibility does not itself establish permission for public redistribution.

## Reproducibility checks before a release

- Confirm that the input path and recorded SHA-256 correspond to the intended dataset revision.
- Confirm that the demographic, anthropometric, HRV, and category columns required by each notebook exist and use the accepted definitions.
- Verify that all output files and `figure_manifest.csv` entries were generated in the corresponding demonstration directory.
- For K-means, check that categorical group counts sum to their respective cluster sizes and that non-HRV data were used only for contextual description.
- For supervised learning, verify the independence of training and evaluation partitions, complete out-of-fold coverage, and fold-level aggregation of ROC-AUC/average precision.
- Keep the notebook files, original accepted dataset, generated metadata, and the repository-level preprocessing/inspection documentation consistent within each versioned release.

**Stage status:** The three demonstration notebooks are implemented and form the Data Report's illustrative analytical component. Their exported numeric values and figures should be generated or verified against the dataset version being released. Manuscript figure assembly remains a separate downstream task.
