#!/usr/bin/env python3
"""Stage 03: construct the age-eligible HRV cohort without altering measurements.

Repository layout::

    HRV_data_report/
      HRV_data_release/
        HRV_data/
          dataset_review_clear.csv       # Stage 01b input
          dataset_review_suspected.csv   # Stage 01b input
          dataset_categorized.csv        # Stage 02 input
          dataset_final.csv              # Stage 03 output
          dataset_excluded.csv           # Stage 03 output
      src/data_preprocessing/03_final_cohort_construction.py

The Stage 02 input must contain exactly the records accepted by Stage 01b.
Stage 01b quarantined records are never reintroduced. Every applicable
eligibility/validity reason is recorded, and existing measurements are preserved.
No imputation, value correction, or clinical classification is performed.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_DIR = REPOSITORY_ROOT / "HRV_data_release" / "HRV_data"
DEFAULT_INPUT = DEFAULT_DATA_DIR / "dataset_categorized.csv"
DEFAULT_CLEAR_INPUT = DEFAULT_DATA_DIR / "dataset_review_clear.csv"
DEFAULT_SUSPECTED_INPUT = DEFAULT_DATA_DIR / "dataset_review_suspected.csv"
DEFAULT_OUTPUT_DIR = DEFAULT_DATA_DIR

HRV_COLUMNS = [
    "t2m_pre_mean_rr", "t2m_pre_mean_hr", "t2m_pre_sdnn",
    "t2m_pre_rmssd", "t2m_pre_hf", "t2m_pre_lf", "t2m_pre_vlf",
]
FACTOR_COLUMNS = [
    "age", "sex", "bp_systolic", "bp_diastolic", "imc",
    "age_group", "sex_category", "sbp_category", "dbp_category",
    "bmi_category", "bmi_reference",
]


def run(
    input_file: Path,
    clear_file: Path,
    suspected_file: Path,
    output_dir: Path,
) -> dict[str, Path]:
    """Apply Stage 03's exclusion rules and export final and excluded datasets."""
    input_file = Path(input_file).expanduser().resolve()
    clear_file = Path(clear_file).expanduser().resolve()
    suspected_file = Path(suspected_file).expanduser().resolve()
    output_dir = Path(output_dir).expanduser().resolve()

    for path, stage in (
        (input_file, "Stage 02 categorized dataset"),
        (clear_file, "Stage 01b accepted dataset"),
        (suspected_file, "Stage 01b suspected dataset"),
    ):
        if not path.is_file():
            raise FileNotFoundError(f"Missing {stage}: {path}. Run the preceding stages first.")

    final_file = output_dir / "dataset_final.csv"
    excluded_file = output_dir / "dataset_excluded.csv"
    if final_file in {input_file, clear_file, suspected_file} or excluded_file in {
        input_file, clear_file, suspected_file
    }:
        raise ValueError("Stage 03 outputs must not overwrite inputs.")

    df = pd.read_csv(input_file)
    required = ["source_excel_row"] + HRV_COLUMNS + FACTOR_COLUMNS
    missing_columns = [column for column in required if column not in df.columns]
    if missing_columns:
        raise ValueError(f"Required columns are missing: {missing_columns}")
    if df["source_excel_row"].isna().any() or not df["source_excel_row"].is_unique:
        raise ValueError("source_excel_row must be present and unique")

    # The Stage 03 dataset must be precisely the accepted Stage 01b records.
    accepted = pd.read_csv(clear_file, usecols=["source_excel_row"])
    quarantined = pd.read_csv(suspected_file, usecols=["source_excel_row"])
    accepted_ids = set(accepted["source_excel_row"])
    quarantined_ids = set(quarantined["source_excel_row"])
    if not accepted_ids.isdisjoint(quarantined_ids):
        raise ValueError("Accepted and quarantined source rows overlap")
    if len(df) != len(accepted_ids) or set(df["source_excel_row"]) != accepted_ids:
        raise ValueError("Stage 02 must categorize exactly the accepted Stage 01b records")

    print(f"Previously quarantined by 01b: {len(quarantined_ids)} source records")
    print(f"Input: {len(df)} records, {len(df.columns)} columns")

    # One boolean column per exclusion criterion. No input values are changed.
    flags = pd.DataFrame(index=df.index)
    flags["AGE_BELOW_60"] = df["age"] < 60

    for column in HRV_COLUMNS + FACTOR_COLUMNS:
        flags[f"MISSING_{column.upper()}"] = df[column].isna()

    flags["INVALID_SEX_CODE"] = df["sex"].notna() & ~df["sex"].isin([1, 2])
    flags["INVALID_AGE"] = df["age"].notna() & (
        (df["age"] < 0) | (df["age"] > 120)
    )
    flags["INVALID_BP"] = (
        (df["bp_systolic"] <= 0)
        | (df["bp_diastolic"] <= 0)
        | (df["bp_systolic"] <= df["bp_diastolic"])
    )
    flags["INVALID_BMI"] = df["imc"] <= 0
    flags["INVALID_MEAN_RR_OR_HR"] = (
        (df["t2m_pre_mean_rr"] <= 0) | (df["t2m_pre_mean_hr"] <= 0)
    )
    for column in [
        "t2m_pre_sdnn", "t2m_pre_rmssd", "t2m_pre_hf", "t2m_pre_lf", "t2m_pre_vlf"
    ]:
        flags[f"NEGATIVE_{column.upper()}"] = df[column] < 0

    # Screening for large HR/RR mismatches, using the original Stage 03 rules.
    hr = df["t2m_pre_mean_hr"]
    rr = df["t2m_pre_mean_rr"]
    valid_hr_rr = (hr > 0) & (rr > 0)
    expected_hr = 60000 / rr
    ratio = hr * rr / 60000
    factor_ten = valid_hr_rr & (
        ratio.between(0.097, 0.103) | ratio.between(9.7, 10.3)
    )
    major_mismatch = valid_hr_rr & ((hr - expected_hr).abs() > 10)
    flags["HR_RR_FACTOR_10"] = factor_ten
    flags["HR_RR_MAJOR_MISMATCH"] = major_mismatch & ~factor_ten

    # Full-profile matches are checked again as a safeguard after Stage 01b.
    complete_hrv = df[HRV_COLUMNS].notna().all(axis=1)
    flags["IDENTICAL_HRV_PROFILE"] = complete_hrv & df.duplicated(
        subset=HRV_COLUMNS, keep=False
    )
    flags = flags.fillna(False).astype(bool)

    print("\nExclusion criteria and affected records:")
    counts_by_rule = flags.sum().loc[lambda values: values > 0]
    print(counts_by_rule.sort_values(ascending=False).rename("n").to_frame().to_string())

    # Record every applicable reason, separated by the notebook's " | " delimiter.
    reason_codes = flags.apply(lambda row: " | ".join(row.index[row]), axis=1)
    reason_counts = flags.sum(axis=1)
    excluded_mask = reason_counts > 0

    dataset_final = df.loc[~excluded_mask].copy()
    dataset_excluded = df.loc[excluded_mask].copy()
    dataset_excluded["exclusion_count"] = reason_counts.loc[excluded_mask].astype(int)
    dataset_excluded["exclusion_reasons"] = reason_codes.loc[excluded_mask]

    # Preserve the input columns, partition, and original source identifiers.
    assert len(dataset_final) + len(dataset_excluded) == len(df)
    assert dataset_final.columns.tolist() == df.columns.tolist()
    assert dataset_final["source_excel_row"].is_unique
    assert dataset_excluded["source_excel_row"].is_unique
    assert set(dataset_final["source_excel_row"]).isdisjoint(
        dataset_excluded["source_excel_row"]
    )
    assert (dataset_excluded["exclusion_count"] >= 1).all()
    assert set(dataset_final["source_excel_row"]) | set(
        dataset_excluded["source_excel_row"]
    ) == accepted_ids

    print(f"\nAccepted records entering eligibility review: {len(df)}")
    print(f"Retained records: {len(dataset_final)}")
    print(f"Excluded records: {len(dataset_excluded)}")
    print(f"Excluded with multiple reasons: {(dataset_excluded['exclusion_count'] > 1).sum()}")
    print("Examples of excluded records:")
    print(
        dataset_excluded[
            ["source_excel_row", "age", "exclusion_count", "exclusion_reasons"]
        ].head(20).to_string(index=False)
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    dataset_final.to_csv(final_file, index=False)
    dataset_excluded.to_csv(excluded_file, index=False)
    print(f"\nSaved: {final_file} ({len(dataset_final)} records, {dataset_final.shape[1]} columns)")
    print(
        f"Saved: {excluded_file} "
        f"({len(dataset_excluded)} records, {dataset_excluded.shape[1]} columns)"
    )
    return {"dataset_final.csv": final_file, "dataset_excluded.csv": excluded_file}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path, default=DEFAULT_INPUT,
        help="Categorized Stage 02 CSV (default: HRV_data_release/HRV_data/dataset_categorized.csv)",
    )
    parser.add_argument(
        "--clear-input", type=Path, default=DEFAULT_CLEAR_INPUT,
        help="Accepted Stage 01b CSV for input-cohort verification.",
    )
    parser.add_argument(
        "--suspected-input", type=Path, default=DEFAULT_SUSPECTED_INPUT,
        help="Suspected Stage 01b CSV for quarantine verification.",
    )
    parser.add_argument(
        "--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR,
        help="Output folder (default: HRV_data_release/HRV_data).",
    )
    args = parser.parse_args()
    run(args.input, args.clear_input, args.suspected_input, args.output_dir)


if __name__ == "__main__":
    main()
