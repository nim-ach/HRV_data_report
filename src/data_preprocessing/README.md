# HRV Data Report

**Reproducible preprocessing and curated physiological data resource from older adults in southern Chile**

**Workflow status (1 December 2026):** The five-stage preprocessing workflow has been migrated from exploratory notebooks to executable Python scripts. Stages `01`, `01b`, `02`, `03`, and `04` have been executed on the original source workbook in the restructured repository, with the expected record counts, category distributions, and cross-stage checks reproduced. The data-inspection and computational-demonstration components are separate subsequent workstreams; their migration and execution are not claimed here.

## Overview

This repository organizes the construction, validation, characterization, and eventual computational reuse of an integrated heart rate variability (HRV) and physiological dataset collected in the Magallanes and Chilean Antarctic Region of Chile. The preprocessing workflow integrates demographic, anthropometric, cardiovascular, and short-term HRV measurements; documents numerical harmonization and record-integrity findings; and defines an analytical dataset for adults aged 60 years or older.

The preprocessing pipeline does **not** infer clinical diagnoses, alter HRV values to fit reference distributions, impute missing physiological measurements, cluster records, or train prediction models. Its purpose is to deliver a traceable dataset and a complete account of records retained or set aside.

The unit of analysis is a **source record**. The workbook does not supply independently verified unique participant identifiers, so record counts must not automatically be interpreted as counts of distinct people.

## Repository organization

```text
HRV_data_report/
├── HRV_data_release/
│   ├── HRV_data/                    # Preprocessing CSVs and audit report
│   ├── HRV_inspected_data/          # Reserved for downstream inspection outputs
│   └── raw_data/
│       └── Basal v2.xlsx            # Original source workbook; never overwritten
├── notebooks/                       # Notebooks for subsequent analyses and figures
├── src/
│   ├── data_inspection/             # Reserved for inspection scripts
│   └── data_preprocessing/
│       ├── 01_cleaning_and_validation.py
│       ├── 01b_integrity_and_duplicate_review.py
│       ├── 02_variable_categorization.py
│       ├── 03_final_cohort_construction.py
│       └── 04_preprocessing_summary.py
├── LICENSE
└── README.md
```

All preprocessing scripts resolve the repository root from their own file location. Their default inputs and outputs are therefore independent of the current working directory. `HRV_data_release/raw_data/` stores the unchanged source; `HRV_data_release/HRV_data/` stores all intermediate, reviewed, excluded, final, and audit artifacts. The `HRV_inspected_data/` directory is reserved for the subsequent inspection workstream and is **not** populated by Stages 01–04.

**Data sharing:** The presence of `raw_data/` in the working repository layout does not itself establish authorization to distribute identifiable or restricted source material. Public-release contents and access conditions must follow the study's approved consent, ethics, and data-sharing arrangements.

## Quick start

Place the original workbook at `HRV_data_release/raw_data/Basal v2.xlsx`. From the repository root, run the scripts in order:

```bash
python src/data_preprocessing/01_cleaning_and_validation.py
python src/data_preprocessing/01b_integrity_and_duplicate_review.py
python src/data_preprocessing/02_variable_categorization.py
python src/data_preprocessing/03_final_cohort_construction.py
python src/data_preprocessing/04_preprocessing_summary.py
```

The scripts use Python with `pandas` and `numpy`; reading the `.xlsx` source requires an Excel reader such as `openpyxl`, and generating the Markdown tables in Stage 04 requires `tabulate`. Installation instructions and pinned package versions will be specified separately as part of the repository's computational-environment documentation. No notebook execution is required for preprocessing.

The principal downstream dataset is:

```text
HRV_data_release/HRV_data/dataset_final.csv
```

**Do not substitute** `dataset_clean.csv` (all 530 source records), `dataset_review_clear.csv` (407 records before age eligibility), or `dataset_categorized.csv` (407 records before age eligibility) for this final analytical dataset.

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

## Validation and release invariants

This migration was checked stage by stage against the previous notebook workflow. During the current real-data runs, all five scripts reproduced the established stage-level row counts, field counts, review categories, exclusion IDs, and cohort summaries. The Stage 04 execution additionally checked cross-stage numerical preservation and record partitioning. These results validate the current migrated workflow at the level of its implemented checks; they do not represent independent re-verification of source measurements against external clinical records.

For this release, the following invariants must remain true:

1. The source workbook is unchanged and remains the primary provenance record.
2. Each processed record can be traced through `source_excel_row`.
3. Stage 01 excludes no records and never reconstructs HRV measurements.
4. Stage 01b produces disjoint clear and suspected partitions and retains the reasons for all flagged records.
5. Stage 02 adds categories only to Stage 01b clear records; it preserves underlying numerical measurements.
6. Stage 03 applies eligibility without reintroducing quarantined records.
7. Stage 04 only validates and summarizes; it does not reclean or rewrite any CSV.
8. The authoritative analysis input is the **402-row `dataset_final.csv`**.

If source-level evidence changes in the future, any revised inclusion decision must be implemented in code and published as a **new release**, followed by complete regeneration of downstream analyses. Generated outputs should never be manually edited to enforce expected totals.

## Downstream use and development status

`HRV_data_release/HRV_data/dataset_final.csv` is the input for descriptive inspection, exploratory analysis, and later illustrative clustering and predictive-model demonstrations. These downstream processes must preserve the preprocessing decisions and avoid silently restoring the 123 review records or the five age-ineligible records.

The `src/data_inspection/`, `HRV_data_release/HRV_inspected_data/`, and `notebooks/` directories are maintained in the repository architecture for subsequent stages. Their contents and commands will be documented when those workflows have been migrated or implemented. This README describes the **completed preprocessing release**, not experiments that have yet to be run.

## Background methodological references

- Chilean Ministry of Health (MINSAL). *Plan Nacional de Salud Integral para Personas Mayores* (2021), including older-person BMI categorization. https://www.minsal.cl/wp-content/uploads/2021/11/Plan-Nacional-de-Salud-Integral-para-Personas-Mayores.pdf
- MINSAL. *Guía Clínica Hipertensión Arterial Primaria* (2010), historical guidance relevant to 140/90 mmHg thresholds. https://www.minsal.cl/portal/url/item/7220fdc4341c44a9e04001011f0113b9.pdf
- MINSAL. *Guía del Examen de Medicina Preventiva*. https://diprece.minsal.cl/wrdprss_minsal/wp-content/uploads/2014/09/GPC-Medicina-Preventiva.pdf

**Release summary:** Five Python scripts, eight generated CSV artifacts, and one independently generated Markdown audit report. Source-record conservation is **530 = 123 + 5 + 402**, and the final analytical dataset comprises **402 records with 25 columns**.
