# HRV Data Report

**Reproducible preprocessing, physiological data inspection, and curated HRV resource from older adults in southern Chile**

**Workflow status (1 December 2026):** Preprocessing and descriptive data inspection have both been migrated from exploratory notebooks to executable Python scripts and executed on the current release data. Five preprocessing scripts (`01`, `01b`, `02`, `03`, and `04`) reproduce the validated source-record accounting and final cohort. Three inspection scripts (`01`, `02`, and `03`, numbered independently within `src/data_inspection/`) reproduce the original descriptive outputs using the same 402-record final dataset. Exploratory association studies, clustering, supervised models, and manuscript-specific figures are separate workstreams and are not claimed as completed here.

## Overview

This repository organizes the construction, validation, descriptive characterization, and eventual computational reuse of an integrated heart rate variability (HRV) and physiological dataset collected in the Magallanes and Chilean Antarctic Region of Chile. The preprocessing workflow integrates demographic, anthropometric, cardiovascular, and short-term HRV measurements; documents numerical harmonization and record-integrity findings; and defines an analytical dataset for adults aged 60 years or older. The inspection workflow then characterizes cardiac measurements, continuous explanatory measurements, and categorical subgroup coverage without changing that analytical dataset.

The preprocessing pipeline does **not** infer clinical diagnoses, alter HRV values to fit reference distributions, impute missing physiological measurements, cluster records, or train prediction models. Its purpose is to deliver a traceable dataset and a complete account of records retained or set aside.

The unit of analysis is a **source record**. The workbook does not supply independently verified unique participant identifiers, so record counts must not automatically be interpreted as counts of distinct people.

## Repository organization

```text
HRV_data_report/
├── HRV_data_release/
│   ├── HRV_data/                         # Preprocessed datasets and audit files
│   │   ├── dataset_final.csv             # Authoritative cohort for inspection
│   │   └── ...                           # Other preprocessing outputs
│   ├── HRV_inspected_data/               # Descriptive inspection results
│   │   ├── 01_hrv_inspection/
│   │   │   ├── tables/
│   │   │   ├── figures/multipanels/
│   │   │   ├── README_01_hrv_inspection.md
│   │   │   └── 01_hrv_inspection_results.md
│   │   ├── 02_non_hrv_inspection/
│   │   │   ├── tables/
│   │   │   ├── figures/multipanels/
│   │   │   ├── README_02_non_hrv_inspection.md
│   │   │   └── 02_non_hrv_inspection_results.md
│   │   └── 03_category_counts/
│   │       ├── tables/
│   │       ├── figures/multipanels/
│   │       ├── README_03_category_counts.md
│   │       └── 03_category_counts_results.md
│   └── raw_data/
│       └── Basal v2.xlsx                 # Original workbook, not overwritten
├── notebooks/                            # Reserved for later experiments/figures
├── src/
│   ├── data_inspection/
│   │   ├── 01_hrv_inspection.py
│   │   ├── 02_non_hrv_inspection.py
│   │   └── 03_category_counts.py
│   └── data_preprocessing/
│       ├── 01_cleaning_and_validation.py
│       ├── 01b_integrity_and_duplicate_review.py
│       ├── 02_variable_categorization.py
│       ├── 03_final_cohort_construction.py
│       └── 04_preprocessing_summary.py
├── LICENSE
└── README.md
```

All eight scripts locate the repository root relative to their own file location, so default paths do not depend on the terminal's current working directory. `HRV_data_release/raw_data/` stores the original source, `HRV_data_release/HRV_data/` stores preprocessing artifacts, and each directory under `HRV_data_release/HRV_inspected_data/` contains the tables, figures, methodology README, and result report for one inspection script. **Inspection is read-only with respect to the curated dataset.**

**Data sharing:** A source workbook inside the local `raw_data/` directory is not automatically authorized for public distribution. Decide which source and audit artifacts can be included in a public release according to the study's ethics, consent, and data-sharing permissions.

## Quick start

Place the original workbook at `HRV_data_release/raw_data/Basal v2.xlsx`. Run the full **preprocessing** pipeline in the documented order:

```bash
python src/data_preprocessing/01_cleaning_and_validation.py
python src/data_preprocessing/01b_integrity_and_duplicate_review.py
python src/data_preprocessing/02_variable_categorization.py
python src/data_preprocessing/03_final_cohort_construction.py
python src/data_preprocessing/04_preprocessing_summary.py
```

After preprocessing, run the three **independent descriptive inspection** scripts. Their numbering starts again at `01` inside `data_inspection` and does not continue as `05_01`, `05_02`, or `05_03`:

```bash
python src/data_inspection/01_hrv_inspection.py
python src/data_inspection/02_non_hrv_inspection.py
python src/data_inspection/03_category_counts.py
```

The three inspection scripts read the same finalized cohort and have no dependency on one another; the listed order is recommended for review. They use Python with `pandas`, `numpy`, `matplotlib`, and `seaborn`; the continuous-variable inspections also use `scipy`. Preprocessing requires a spreadsheet reader such as `openpyxl`, while Stage 04's Markdown tables use `tabulate`. A reproducible environment specification and package versions will be documented separately.

**Authoritative input for all inspection and subsequent analyses:**

```text
HRV_data_release/HRV_data/dataset_final.csv
```

**Do not substitute** `dataset_clean.csv` (all 530 source records), `dataset_review_clear.csv` (407 records before age eligibility), or `dataset_categorized.csv` (407 records before age eligibility) for this final analytical dataset. The inspection scripts do not overwrite, correct, filter, or impute the input CSV.

## Processing flow and verified outputs

The executed workflow reproduces the following progression:

```text
Original workbook                      530 records, 20 columns
          |
          v
01  Cleaning and validation            530 records, 19 columns
          |
          v
01b Integrity and similarity review
          |-------------------------> 123 records set aside for source review
          |
          v
     Quality-screened records          407 records, 19 columns
          |
          v
02  Variable categorization            407 records, 25 columns
          |
          v
03  Eligibility and cohort construction
          |------------------------->   5 records excluded for age <60
          |
          v
     Curated analytical dataset        402 records, 25 columns
          |
          v
04  Cross-stage verification           preprocessing_summary.md
```

| Stage or output | Records or entries | Columns | Role |
|---|---:|---:|---|
| Original workbook, first worksheet | 530 | 20 | Unmodified source observations |
| `dataset_clean.csv` | 530 | 19 | Harmonized source, no record exclusions |
| `data_errors.csv` | 183 log entries | 7 | Individual and dataset-level processing events |
| `error_examples.csv` | 155 records | 25 | Original-source examples linked to logged issues |
| `dataset_review_suspected.csv` | 123 | 29 | Source-integrity review evidence; outside current analysis |
| `dataset_review_clear.csv` | 407 | 19 | Quality-screened input to categorization |
| `dataset_categorized.csv` | 407 | 25 | Continuous measurements plus category descriptors |
| `dataset_excluded.csv` | 5 | 27 | Additional exclusions made at Stage 03 |
| **`dataset_final.csv`** | **402** | **25** | **Authoritative curated analytical dataset** |
| `preprocessing_summary.md` | 1 report | — | Cross-stage checks and descriptive processing summary |

All outputs listed above, except the source workbook, are written into `HRV_data_release/HRV_data/`. Stage 04 reads the eight CSV outputs and **writes only** `preprocessing_summary.md`; it does not modify any input dataset.

The source-record accounting for this release is:

- **530** original records.
- **123** records set aside following integrity review (**23.2%** of source).
- **407** records passing the integrity review (**76.8%** of source).
- **5** further records excluded because age is below 60 (**1.2%** of quality-screened records).
- **402** records retained in the final analytical dataset (**75.8%** of source).

The 123 review records and five age-excluded records are **non-overlapping partitions**. Thus, `530 = 123 + 5 + 402`. Records set aside for review are preserved and remain auditable; a flag is **not** proof of an erroneous measurement or duplicated individual.

## Stage 01 — Cleaning and numerical validation

**Script:** `src/data_preprocessing/01_cleaning_and_validation.py`  
**Input:** `HRV_data_release/raw_data/Basal v2.xlsx` (first worksheet)  
**Outputs:** `dataset_clean.csv`, `data_errors.csv`, `error_examples.csv`  
**Record exclusions:** None.

### Source structure and provenance

The source contains demographic fields (`age`, `sex`), seven HRV and cardiac variables (`t2m_pre_mean_rr`, `t2m_pre_mean_hr`, `t2m_pre_sdnn`, `t2m_pre_rmssd`, `t2m_pre_hf`, `t2m_pre_lf`, `t2m_pre_vlf`), blood-pressure descriptors (`bp_systolic`, `bp_diastolic`, `bp_pam`, `bp_pp`), and anthropometric descriptors (weight, height in two representations, and BMI). Export-related columns are handled separately.

Each original data row receives `source_excel_row` corresponding to its source worksheet row (2–531). The two empty export fields `Unnamed: 0` and `Unnamed: 1` are removed. `redcap_repeat_instrument` is preserved as a nonanalytical metadata field. Anthropometric names are normalized as `weight_kg`, `height_cm`, and `height_m`.

### Harmonization and checks

The script parses 17 expected numeric fields, including values encoded as text, embedded whitespace, and comma decimal separators. Unparseable and missing entries remain missing, are recorded in the audit log, and are **not imputed**.

Deterministic cross-variable checks include:

- Height: `height_m = height_cm / 100`; disagreement tolerance **0.01 m**, with centimeters as the operational reference.
- Body mass index: `BMI = weight_kg / height_m²`; disagreement tolerance **0.10**, recalculated from valid source weight and height.
- Pulse pressure: `PP = SBP − DBP`; numerical correction tolerance **0.01 mmHg**.
- Mean arterial pressure: `MAP = DBP + (SBP − DBP) / 3`; numerical correction tolerance **0.10 mmHg**.
- Mean HR/RR consistency: calculated heart rate `60000 / mean_RR` (assuming milliseconds for the arithmetic check), flagging discrepancies exceeding **2 beats/min** and possible tenfold patterns using a **3% relative tolerance** near ratios 0.1 and 10.

The documented physiological review intervals are **screening warnings**, not exclusion criteria or commands to cap observations. The HRV measurements are never automatically rescaled or reconstructed. Exact agreement across all seven complete HRV measurements is logged for subsequent integrity review.

### Reproduced audit summary

| Event type | Log entries | Treatment |
|---|---:|---|
| Numeric text normalized | 97 | Parsed as numerical data |
| Missing numerical values | 20 | Retained as missing |
| Identical HRV profile notices | 16 | Review only |
| Outside predefined review intervals | 14 | Review only |
| HR/RR factor-ten patterns | 11 | Review only |
| Height discrepancies | 9 | Recomputed from centimeters |
| BMI discrepancies | 9 | Recomputed from weight and height |
| Other HR/RR discrepancies | 4 | Review only |
| Empty source columns | 2 | Removed |
| Empty administrative metadata field | 1 | Retained and documented |
| **Total events** | **183** | **155 source rows with at least one logged issue** |

The 183 entries are **events**, not 183 unique affected records. Nine original height/BMI disagreements were corrected in source rows subsequently set aside in Stage 01b; their correction does not introduce them into the final cohort. Stage 01 keeps all 530 source observations.

## Stage 01b — Integrity and pairwise similarity screening

**Script:** `src/data_preprocessing/01b_integrity_and_duplicate_review.py`  
**Inputs:** `dataset_clean.csv`, `data_errors.csv`  
**Outputs:** `dataset_review_clear.csv`, `dataset_review_suspected.csv`.

The second stage combines individual-record review with pairwise similarity comparisons of seven cardiac variables. Individual criteria include missing essential numerical measurements, invalid sex codes, invalid ages, inconsistent blood-pressure ordering, nonpositive measurements, negative HRV values, numerical review-range warnings, HR/RR discrepancies, and relevant corrected source inconsistencies from Stage 01. Successfully parsed numeric text is not itself a reason to set aside a record.

Pairwise screening requires at least **five exactly matching, jointly observed HRV measurements** for the implemented similarity patterns and assigns the following relationship codes:

| Relationship | Verified pairs | Affected records | Rule |
|---|---:|---:|---|
| `EXACT_SEVEN_HRV` | 8 | 16 | Exact equality across all seven observed cardiac measurements |
| `HF_VLF_SWAPPED` | 33 | 66 | Matching RR, HR, SDNN, RMSSD, LF, with HF/VLF exchanged across paired records |
| `NEAR_HRV_MATCH` | 3 | 6 | Matching core time-domain descriptors and at least five matching measurements |
| `PARTIAL_HRV_MATCH` | 1 | 2 | All comparable measurements match, with at least five observed but fewer than seven |
| **Total** | **45** | **90** | Pair relationships, not confirmed duplicate individuals |

Linked relationships form connected review groups. The observed outputs contain **45 paired groups** and **33 individually flagged singletons**, giving **123 distinct records** requiring review. An individual source record can have multiple flags. Evidence retained per record includes the original row identifier, review group, review-reason codes, affected fields, comparisons, and justifications.

The study team's conservative current-release decision is to **exclude all 123 flagged records from the analytical route** because source-level concerns could not be resolved consistently across the contributing historical projects. This is a release-level inclusion decision, not a declaration that all flagged records are corrupt or that matched pairs are the same participant. No member of a flagged pair is arbitrarily retained, and no numerical HRV measurements are repaired from inferred patterns.

The Stage 01b outputs preserve a complete, non-overlapping partition of the 530 source rows. Both the original workbook and the 123-record review file are retained separately for potential reassessment in a future, explicitly versioned release.

## Stage 02 — Variable categorization

**Script:** `src/data_preprocessing/02_variable_categorization.py`  
**Input:** `dataset_review_clear.csv` only  
**Output:** `dataset_categorized.csv`.

This stage adds the five analytical factors `age_group`, `sex_category`, `sbp_category`, `dbp_category`, and `bmi_category`, plus the `bmi_reference` descriptor. All original 19 fields and continuous measurements remain unchanged. No age or other eligibility filtering occurs at this stage.

| Factor | Encoded categories and rules |
|---|---|
| Age | `<60`, `60-69`, `70-79`, `80+` (study-defined bands) |
| Sex | `Female` for source code 1, `Male` for source code 2 |
| SBP | `<140 mmHg` if `0 < SBP < 140`, otherwise `>=140 mmHg` if `SBP >= 140` |
| DBP | `<90 mmHg` if `0 < DBP < 90`, otherwise `>=90 mmHg` if `DBP >= 90` |
| BMI for age <60 | `Underweight` <18.5; `Normal` 18.5–<25; `Overweight` 25–<30; `Obesity` ≥30 |
| BMI for age ≥60 | `Underweight` <23; `Normal` 23–<28; `Overweight` 28–<32; `Obesity` ≥32 |

The BMI thresholds follow the age-dependent study conventions documented against Chilean Ministry of Health (MINSAL) references, using the older-person thresholds **from age 60** in this workflow. The SBP and DBP groupings are **independent numerical categories**, not a combined hypertension diagnosis. Study-defined age bands must not be described as a prescribed four-band MINSAL classification. Continuous age, BMI, SBP, and DBP remain available for other analytical uses.

The verified output contains **407 rows and 25 columns**, with no unassigned categories for the current inputs.

## Stage 03 — Final cohort construction

**Script:** `src/data_preprocessing/03_final_cohort_construction.py`  
**Inputs:** `dataset_categorized.csv`, `dataset_review_clear.csv`, `dataset_review_suspected.csv`  
**Outputs:** `dataset_final.csv`, `dataset_excluded.csv`.

Stage 03 first confirms that all categorized source identifiers belong to the Stage 01b accepted set and none belongs to its quarantined set. The eligibility rules are applied to all 407 categorized observations and include age below 60 years; missing essential HRV or factor measurements; invalid source codes or ages; nonpositive HR/RR, BMI, or pressure; inconsistent pressure ordering; negative HRV; gross HR/RR inconsistencies (including near-tenfold ratios or discrepancy exceeding 10 beats/min for the final-stage rule); and repeated complete seven-variable HRV profiles. Multiple applicable reasons are recorded individually. The measurements themselves are not rewritten.

**Observed real-data result:** Only the age criterion causes additional exclusion. The five excluded source rows are **45, 113, 119, 342, and 404**, aged 55–59 years. The resulting final cohort contains **402 records and 25 columns**; the exclusion audit contains **five records and 27 columns**, including `exclusion_count` and `exclusion_reasons`.

The 123 upstream quality-review records do not appear in the Stage 03 exclusion CSV because they belong to the earlier, separate Stage 01b partition. Both files together document all records removed from the current analytical route.

## Stage 04 — Preprocessing summary and cross-stage checks

**Script:** `src/data_preprocessing/04_preprocessing_summary.py`  
**Inputs:** Eight CSV artifacts produced by Stages 01, 01b, 02, and 03  
**Output:** `preprocessing_summary.md`.

This stage performs assertions and produces the final Markdown summary. It verifies:

- Uniqueness and conservation of original source-row identifiers across stages.
- Exact disjoint partition of the cleaned observations into reviewed-clear and reviewed-suspected records.
- Identity of the categorized source-ID set with the Stage 01b clear subset.
- Exact disjoint partition of categorized observations into final and newly excluded records.
- Preservation of source measurements in the Stage 01b, 02, and 03 partitions, allowing only for the documented numeric serialization tolerances during comparisons.
- Consistency of pair-group metadata, review-reason multiplicity, and exclusion-reason multiplicity.
- Agreement between log entries and original-source example identifiers.
- Category distributions, cross-tabulations, four-factor cell support, and remaining HRV missingness.

The completed real-data execution loaded all eight inputs successfully, generated the report, and confirmed that the inputs were unchanged.

### Final resource characterization

| Factor | Groups | Final counts |
|---|---|---|
| Sex | Female / Male | 294 / 108 |
| Age | 60–69 / 70–79 / 80+ | 184 / 190 / 28 |
| BMI | Underweight / Normal / Overweight / Obesity | 17 / 118 / 117 / 150 |
| SBP | <140 / ≥140 mmHg | 298 / 104 |
| DBP | <90 / ≥90 mmHg | 354 / 48 |

The final analytical records cover **ages 60–89 years**. All seven HRV and cardiac-interval fields are present for all 402 records, with **zero missing values**. This completeness results from the staged review and eligibility process, **not** from imputation.

The final descriptive audit also records the support for the separate four-factor specifications age × sex × SBP category × BMI and age × sex × DBP category × BMI. Of 48 theoretical category combinations in each specification, **40** are represented for SBP and **33** for DBP. Sparse and empty cells are reported without deleting additional observations, automatically merging factor levels, or treating sparse support as proof of model non-estimability.

## Descriptive data inspection — Migrated and verified

The inspection stage comprises three independent scripts applied to the **402-record, 25-column** curated analytical dataset. It provides descriptive inventories before any group-comparison inference or predictive demonstrations. All outputs are stored under `HRV_data_release/HRV_inspected_data/`; the input is never edited. Each script produces CSV tables, multipanel PNG figures, a generated methodology README, and a generated descriptive results report. Each `tables/figure_manifest.csv` lists the figures produced by that script. On reruns, only previously generated figures listed in that script's manifest are eligible for replacement; unrelated files are preserved.

| Script | Inspection domain | Analysed quantities | CSV tables | Multipanel figures | Markdown reports |
|---|---|---:|---:|---:|---:|
| `01_hrv_inspection.py` | Primary HRV and complementary cardiac measures | 7 measurements | 6 | 9 | 2 |
| `02_non_hrv_inspection.py` | Age, anthropometry and blood pressure | 8 plotted measures; `height_m` additionally checked | 7 | 8 | 2 |
| `03_category_counts.py` | Age, sex, BMI, SBP and DBP categories | 5 factors; 10 two-factor cross-tabulations | 6 | 5 | 2 |
| **Total** | | | **19** | **22** | **6** |

The table counts include one `figure_manifest.csv` in each script's output. No extra files are required to run the next inspection script. The outputs remain separate by domain, avoiding confusion between processing audits and observational characterizations.

### Inspection 01 — HRV and cardiac intervals

**Script:** `src/data_inspection/01_hrv_inspection.py`  
**Output:** `HRV_data_release/HRV_inspected_data/01_hrv_inspection/`.

The script describes **SDNN, RMSSD, HF, LF, and VLF**, alongside **mean RR** and **mean HR**. It calculates completeness, mean, median, standard deviation, percentiles, IQR, coefficient of variation where applicable, skewness, kurtosis, and observational counts outside Tukey fences at 1.5 and 3 IQR. Its nine consolidated figures include histograms/KDE, violin and ECDF views, Q–Q diagnostics, original-versus-`log1p` displays, IQR-tail summaries, Spearman correlation matrices, and pairwise measurement plots. Transformations such as `log1p` are **visualization-only**, and IQR tails do **not** trigger exclusion.

**Verified real-data execution:** 402 complete records across all seven measurements; 21 distinct variable pairs and nine multipanel figures. Median values were **SDNN 151.0, RMSSD 13.7, HF 110.5, LF 125.0, VLF 30.5, mean RR 846.5, and mean HR 71.0** in source units. Selected Spearman coefficients were **LF–VLF 0.830**, **SDNN–RMSSD 0.655**, and **mean RR–mean HR −0.999**. The RR/HR association is largely determined by the mathematical relationship between interval and rate.

Key machine-readable outputs include `hrv_descriptive_statistics.csv`, `hrv_tukey_tail_summary.csv`, `hrv_visualization_scales.csv`, `hrv_spearman_pairs.csv`, `hrv_spearman_matrix.csv`, and `figure_manifest.csv`.

### Inspection 02 — Non-HRV continuous measurements

**Script:** `src/data_inspection/02_non_hrv_inspection.py`  
**Output:** `HRV_data_release/HRV_inspected_data/02_non_hrv_inspection/`.

The script describes **age, weight, height, BMI, systolic pressure, diastolic pressure, mean arterial pressure (MAP/PAM), and pulse pressure**. Height in meters is checked against centimeters but is not redundantly plotted. The same descriptive statistics, distribution diagnostics, IQR-tail counts, and Spearman relationships are provided within and across continuous non-HRV domains. Three source-to-derived representation checks document agreement between height units, pulse pressure and SBP−DBP, and MAP and its arithmetic definition. These are inspection checks, not cleaning operations.

**Verified real-data execution:** 402 complete records, 28 distinct variable pairs, eight multipanel figures, and **zero discrepancies** above the documented tolerances across all three arithmetic checks. Observed medians included **age 70.0 years, BMI 30.012, SBP 129.0, and DBP 77.0**. Selected Spearman coefficients included **DBP–MAP 0.904**, **SBP–MAP 0.838**, and **weight–BMI 0.789**; the interpretation of these correlations must account for arithmetic dependencies among derived and source measurements.

Key machine-readable outputs include `non_hrv_descriptive_statistics.csv`, `height_m_alternative_summary.csv`, `non_hrv_tukey_tail_summary.csv`, `non_hrv_spearman_pairs.csv`, `non_hrv_spearman_matrix.csv`, `non_hrv_representation_checks.csv`, and `figure_manifest.csv`.

### Inspection 03 — Categorical counts and two-factor coverage

**Script:** `src/data_inspection/03_category_counts.py`  
**Output:** `HRV_data_release/HRV_inspected_data/03_category_counts/`.

The script verifies source-to-category agreement, reports **marginal counts and proportions** for five factors, and constructs the **ten possible two-factor cross-tabulations** among age, sex, BMI, SBP and DBP. Every possible category combination is included explicitly, including combinations with zero observed records. Cross-tabulations report joint, row-conditional, and column-conditional proportions, while cell-support summaries describe occupied, empty and sparsely occupied cells. The BMI-reference field is treated as metadata, not an additional explanatory factor. The figures summarize marginal counts, age/sex/BMI relationships, pressure/BMI relationships, demographic/pressure relationships, and pairwise cell support.

**Verified real-data execution:** 402 records, all five categories complete and source-consistent, ten cross-tabulations and five multipanel figures. The observed margins were:

| Factor | Categories | Records |
|---|---|---|
| Age | 60–69 / 70–79 / 80+ | 184 / 190 / 28 |
| Sex | Female / Male | 294 / 108 |
| BMI | Underweight / Normal / Overweight / Obesity | 17 / 118 / 117 / 150 |
| SBP | <140 / ≥140 mmHg | 298 / 104 |
| DBP | <90 / ≥90 mmHg | 354 / 48 |

Two pairwise combinations were unrepresented, **BMI Underweight × DBP ≥90 mmHg** and **Age 80+ × DBP ≥90 mmHg**. Four observed cells across the ten two-factor comparisons contained fewer than five records. These counts describe the available sample only; neither empty nor small cells lead to automatic exclusions, level merging, or claims of statistical non-estimability.

Key machine-readable outputs include `categorical_marginal_counts.csv`, `bmi_reference_metadata_counts.csv`, `categorical_source_consistency_checks.csv`, `categorical_pairwise_cell_counts.csv`, `categorical_pairwise_support_summary.csv`, and `figure_manifest.csv`.

### Scope and reuse of inspection outputs

All three inspection scripts operate independently on `dataset_final.csv`, preserve the 402 records and their source values, and provide **descriptive information only**. They do not compare HRV outcomes between clinical or demographic groups, run inferential tests, construct predictive models, or perform clustering. Long-tailed observations, sparse groups, and empty combinations are retained and described. This distinction keeps release-quality characterization separate from later manuscript-specific EDA, unsupervised learning, supervised learning, and publication-figure assembly.

## Validation and release invariants

The preprocessing migration was checked against the previous notebook workflow. During the real-data runs, all five scripts reproduced the established stage-level row counts, field counts, review categories, exclusion IDs, and cohort summaries. The Stage 04 execution additionally checked cross-stage numerical preservation and record partitioning. The three inspection scripts were then executed on the same final cohort and reproduced the previously recorded descriptive statistics, correlation summaries, factor counts, and output inventories. The current evidence supports agreement at the level of the implemented checks and observed output summaries; it is not an independent clinical source-data verification or a bytewise comparison against archived real-data outputs.

For this release, the following invariants must remain true:

1. The source workbook is unchanged and remains the primary provenance record.
2. Each processed record can be traced through `source_excel_row`.
3. Stage 01 excludes no records and never reconstructs HRV measurements.
4. Stage 01b produces disjoint clear and suspected partitions and retains the reasons for all flagged records.
5. Stage 02 adds categories only to Stage 01b clear records; it preserves underlying numerical measurements.
6. Stage 03 applies eligibility without reintroducing quarantined records.
7. Stage 04 only validates and summarizes; it does not reclean or rewrite any CSV.
8. All three inspection scripts use the **same 402-row `dataset_final.csv`**, and do not filter, overwrite, recode, or impute its observations.
9. The authoritative analysis input is the **402-row `dataset_final.csv`**; inspection outputs reside in separate directories.

If source-level evidence changes in the future, any revised inclusion decision must be implemented in code and published as a **new release**, followed by complete regeneration of downstream analyses. Generated outputs should never be manually edited to enforce expected totals.

## Downstream use and development status

The **preprocessing and descriptive inspection stages are completed** in the migrated script-based workflow. Their source input and generated outputs are organized under `HRV_data_release/` and were exercised on the current real-data release. The generated methodology README and descriptive results report in each inspection directory provide further execution-specific documentation; their tables and figure manifests serve as the detailed inventories.

Further exploratory associations, illustrative K-means clustering, Random Forest regression, Logistic Regression classification, and assembly of a manuscript-specific multipanel figure remain separate future tasks. These analyses must use `HRV_data_release/HRV_data/dataset_final.csv`, preserve the current quality-review decision, and must not silently restore the 123 source-review records or five age-ineligible records. The `notebooks/` directory is retained for these later experiments and manuscript figures; scripts in `src/` remain the reproducible release workflow.

## Background methodological references

- Chilean Ministry of Health (MINSAL). *Plan Nacional de Salud Integral para Personas Mayores* (2021), including older-person BMI categorization. https://www.minsal.cl/wp-content/uploads/2021/11/Plan-Nacional-de-Salud-Integral-para-Personas-Mayores.pdf
- MINSAL. *Guía Clínica Hipertensión Arterial Primaria* (2010), historical guidance relevant to 140/90 mmHg thresholds. https://www.minsal.cl/portal/url/item/7220fdc4341c44a9e04001011f0113b9.pdf
- MINSAL. *Guía del Examen de Medicina Preventiva*. https://diprece.minsal.cl/wrdprss_minsal/wp-content/uploads/2014/09/GPC-Medicina-Preventiva.pdf

**Release summary:** **Eight Python scripts** in two completed stages. Preprocessing produces eight CSV artifacts and one Markdown audit report; descriptive inspection produces **19 CSV tables, 22 multipanel figures, and six generated Markdown documents** across three independent output directories. Source-record conservation is **530 = 123 + 5 + 402**, and all inspection analyses use the same **402-record, 25-column** final dataset.
