#!/usr/bin/env python3
"""Stage 02: categorize the quality-screened HRV records without excluding rows.

Repository layout::

    HRV_data_report/
      HRV_data_release/
        HRV_data/
          dataset_review_clear.csv    # Stage 01b input
          dataset_categorized.csv     # Stage 02 output
      src/data_preprocessing/02_variable_categorization.py

The five categorical factors are age, sex, systolic BP, diastolic BP, and
age-specific BMI. A sixth added column records the BMI reference. Original
columns and numerical measurements are preserved, and all accepted records,
including those under age 60, remain in this output. Age eligibility is
assessed in Stage 03.

The operational BMI categories follow the reference rules documented in the
original Stage 02 notebook. The SBP and DBP categories are independent
measurement-based thresholds, not clinical diagnoses.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_DIR = REPOSITORY_ROOT / "HRV_data_release" / "HRV_data"
DEFAULT_INPUT = DEFAULT_DATA_DIR / "dataset_review_clear.csv"
DEFAULT_OUTPUT = DEFAULT_DATA_DIR / "dataset_categorized.csv"

REQUIRED_COLUMNS = [
    "source_excel_row", "age", "sex", "bp_systolic", "bp_diastolic", "imc"
]
FACTORS = [
    "age_group", "sex_category", "sbp_category", "dbp_category", "bmi_category"
]


def run(input_file: Path, output_file: Path) -> Path:
    """Apply Notebook 02's category rules and write one categorized CSV."""
    input_file = Path(input_file).expanduser().resolve()
    output_file = Path(output_file).expanduser().resolve()
    if not input_file.is_file():
        raise FileNotFoundError(
            f"Missing Stage 01b accepted dataset: {input_file}. Run Stage 01b first."
        )
    if input_file == output_file:
        raise ValueError("Input and output must not be the same file.")

    df = pd.read_csv(input_file)
    original_columns = df.columns.tolist()
    original_rows = len(df)

    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    print(f"Input: {input_file} | Records: {original_rows} | Columns: {len(original_columns)}")

    # Study-defined age bands; Stage 02 does not apply age eligibility filtering.
    df["age_group"] = pd.cut(
        df["age"],
        bins=[float("-inf"), 60, 70, 80, float("inf")],
        right=False,
        labels=["<60", "60-69", "70-79", "80+"],
    ).astype("string")

    # Sex source coding confirmed by the data owner.
    df["sex_category"] = df["sex"].map({1: "Female", 2: "Male"}).astype("string")

    # Independent SBP and DBP categories. Missing/nonpositive values stay unassigned.
    sbp = df["bp_systolic"]
    dbp = df["bp_diastolic"]
    sbp_valid = sbp.notna() & (sbp > 0)
    dbp_valid = dbp.notna() & (dbp > 0)

    df["sbp_category"] = pd.Series(pd.NA, index=df.index, dtype="string")
    df.loc[sbp_valid & (sbp < 140), "sbp_category"] = "<140 mmHg"
    df.loc[sbp_valid & (sbp >= 140), "sbp_category"] = ">=140 mmHg"

    df["dbp_category"] = pd.Series(pd.NA, index=df.index, dtype="string")
    df.loc[dbp_valid & (dbp < 90), "dbp_category"] = "<90 mmHg"
    df.loc[dbp_valid & (dbp >= 90), "dbp_category"] = ">=90 mmHg"

    # Preserve continuous BMI. Use age-specific, documented MINSAL cutoffs.
    adult_bmi = pd.cut(
        df["imc"],
        bins=[0, 18.5, 25, 30, float("inf")],
        right=False,
        labels=["Underweight", "Normal", "Overweight", "Obesity"],
    ).astype("string")
    older_bmi = pd.cut(
        df["imc"],
        bins=[0, 23, 28, 32, float("inf")],
        right=False,
        labels=["Underweight", "Normal", "Overweight", "Obesity"],
    ).astype("string")

    df["bmi_category"] = adult_bmi
    df["bmi_reference"] = "MINSAL adult (<60)"
    older = df["age"] >= 60
    df.loc[older, "bmi_category"] = older_bmi.loc[older]
    df.loc[older, "bmi_reference"] = "MINSAL older person (>=60)"
    df.loc[df["age"].isna(), ["bmi_category", "bmi_reference"]] = pd.NA

    # Notebook-equivalent diagnostics, adapted from Jupyter display to stdout.
    for factor in FACTORS:
        print(f"\n{factor}")
        print(df[factor].value_counts(dropna=False).rename("n").to_frame().to_string())

    print("\nBMI classification reference")
    print(df["bmi_reference"].value_counts(dropna=False).rename("n").to_frame().to_string())

    print("\nUnassigned categories (if any)")
    print(df[FACTORS].isna().sum().rename("missing_n").to_frame().to_string())

    # Preserve all input records and columns, adding only six categorical fields.
    assert len(df) == original_rows, "Stage 02 must not exclude source records."
    assert df.columns[:len(original_columns)].tolist() == original_columns
    assert df["source_excel_row"].is_unique, "Source identifiers must remain unique."
    assert "bp_category" not in df.columns, "Obsolete combined BP category present."
    assert all(factor in df.columns for factor in FACTORS)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)
    print(f"\nSaved: {output_file} | {len(df)} records | {df.shape[1]} columns")
    preview = [
        "source_excel_row", "age", "age_group", "sex", "sex_category",
        "bp_systolic", "sbp_category", "bp_diastolic", "dbp_category",
        "imc", "bmi_category", "bmi_reference",
    ]
    print("\nPreview:")
    print(df[preview].head().to_string(index=False))
    return output_file


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path, default=DEFAULT_INPUT,
        help="Stage 01b accepted CSV (default: HRV_data_release/HRV_data/dataset_review_clear.csv)",
    )
    parser.add_argument(
        "--output", type=Path, default=DEFAULT_OUTPUT,
        help="Categorized CSV (default: HRV_data_release/HRV_data/dataset_categorized.csv)",
    )
    args = parser.parse_args()
    run(args.input, args.output)


if __name__ == "__main__":
    main()
