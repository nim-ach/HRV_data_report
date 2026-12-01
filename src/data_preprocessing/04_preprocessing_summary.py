#!/usr/bin/env python3
"""Stage 04: verify the HRV preprocessing workflow and summarize its outputs.

Repository layout::

    HRV_data_report/
      HRV_data_release/
        HRV_data/
          dataset_clean.csv
          data_errors.csv
          error_examples.csv
          dataset_review_clear.csv
          dataset_review_suspected.csv
          dataset_categorized.csv
          dataset_final.csv
          dataset_excluded.csv
          preprocessing_summary.md        # Stage 04 output
      src/data_preprocessing/04_preprocessing_summary.py

Reads the eight outputs produced by Stages 01, 01b, 02, and 03; validates
record partitions, preservation of measurements, exclusion/review metadata,
and categorical descriptors; and writes a single Markdown audit report.
This stage does not modify or export any input CSV.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from pandas.testing import assert_frame_equal

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_DIR = REPOSITORY_ROOT / "HRV_data_release" / "HRV_data"
INPUT_FILES = {
    "clean": "dataset_clean.csv",
    "errors": "data_errors.csv",
    "examples": "error_examples.csv",
    "accepted": "dataset_review_clear.csv",
    "quarantined": "dataset_review_suspected.csv",
    "categorized": "dataset_categorized.csv",
    "final": "dataset_final.csv",
    "excluded": "dataset_excluded.csv",
}


def print_table(frame: pd.DataFrame) -> None:
    """Print a complete diagnostic table without requiring Jupyter."""
    print(frame.to_string(index=True))


def run(data_dir: Path, output_file: Path | None = None) -> Path:
    """Validate the existing preprocessing outputs and write one summary Markdown."""
    data_dir = Path(data_dir).expanduser().resolve()
    if output_file is None:
        output_file = data_dir / "preprocessing_summary.md"
    output_file = Path(output_file).expanduser().resolve()

    missing_files = [name for name in INPUT_FILES.values() if not (data_dir / name).is_file()]
    if missing_files:
        raise FileNotFoundError(
            f"Missing preprocessing outputs in {data_dir}: {missing_files}. "
            "Run Stages 01, 01b, 02, and 03 first."
        )

    if output_file in {(data_dir / name).resolve() for name in INPUT_FILES.values()}:
        raise ValueError("The summary output cannot overwrite an input dataset")

    data = {key: pd.read_csv(data_dir / filename) for key, filename in INPUT_FILES.items()}
    clean, errors, examples = data["clean"], data["errors"], data["examples"]
    accepted, quarantined = data["accepted"], data["quarantined"]
    categorized, final, excluded = data["categorized"], data["final"], data["excluded"]
    print("All eight preprocessing outputs loaded successfully.")

    # Verify stage partitions and measurement preservation
    # Verify full source partition and preserve data provenance across all stages.
    for name, frame in [("clean", clean), ("accepted", accepted),
                        ("quarantined", quarantined), ("categorized", categorized),
                        ("final", final), ("excluded", excluded)]:
        if "source_excel_row" not in frame or frame["source_excel_row"].isna().any():
            raise ValueError(f"Missing source_excel_row in {name}")
        if not frame["source_excel_row"].is_unique:
            raise ValueError(f"Duplicated source_excel_row in {name}")

    clean_ids = set(clean["source_excel_row"])
    accepted_ids = set(accepted["source_excel_row"])
    quarantined_ids = set(quarantined["source_excel_row"])
    categorized_ids = set(categorized["source_excel_row"])
    final_ids = set(final["source_excel_row"])
    excluded_ids = set(excluded["source_excel_row"])

    assert accepted_ids.isdisjoint(quarantined_ids), "Accepted and quarantined rows overlap"
    assert accepted_ids | quarantined_ids == clean_ids, "Stage 01b lost or added records"
    assert categorized_ids == accepted_ids, "Stage 02 must use only accepted 01b records"
    assert final_ids.isdisjoint(excluded_ids), "A record is both retained and excluded"
    assert final_ids | excluded_ids == categorized_ids, "Stage 03 lost or added records"
    assert final_ids.isdisjoint(quarantined_ids), "A quarantined record entered the final dataset"
    assert final.columns.tolist() == categorized.columns.tolist(), "Final columns differ from categorized input"
    assert set(clean.columns) == set(accepted.columns), "Accepted source fields differ from cleaned source"
    assert set(clean.columns).issubset(quarantined.columns), "Quarantine data dropped source measurements"

    # The 01b partition must preserve every cleaned measurement, not only row IDs.
    base_cols = clean.columns.tolist()
    base = clean.set_index("source_excel_row").sort_index()
    partition = pd.concat([accepted[base_cols], quarantined[base_cols]], ignore_index=True)
    partition = partition.set_index("source_excel_row").sort_index()
    assert_frame_equal(base, partition, check_dtype=False, check_exact=False,
                       rtol=0, atol=1e-10)

    # Stage 02 must not change accepted numerical fields.
    accepted_base = accepted.set_index("source_excel_row").sort_index()
    categorized_base = categorized[base_cols].set_index("source_excel_row").sort_index()
    assert_frame_equal(accepted_base, categorized_base, check_dtype=False, check_exact=False,
                       rtol=0, atol=1e-10)

    # Stage 03 must not change categorized fields.
    combined = pd.concat([final, excluded[categorized.columns]], ignore_index=True)
    combined = combined.set_index("source_excel_row").sort_index()
    categorized_compare = categorized.set_index("source_excel_row").sort_index()
    assert_frame_equal(categorized_compare, combined, check_dtype=False, check_exact=False,
                       rtol=0, atol=1e-10)

    flow = pd.DataFrame({
        "stage": ["01 — Cleaned source", "01b — Quarantined for review", "01b — Accepted for analysis",
                  "02 — Categorized", "03 — Retained", "03 — Excluded by eligibility"],
        "records": [len(clean), len(quarantined), len(accepted), len(categorized), len(final), len(excluded)],
        "columns": [clean.shape[1], quarantined.shape[1], accepted.shape[1],
                    categorized.shape[1], final.shape[1], excluded.shape[1]],
    })
    flow["percent_of_original"] = (100 * flow["records"] / len(clean)).round(1)

    print("Data flow (quarantine and eligibility exclusions are disjoint):")
    print_table(flow)
    print(f"Final retention: {len(final)}/{len(clean)} ({len(final)/len(clean):.1%})")
    print(f"Quarantined: {len(quarantined)}/{len(clean)} ({len(quarantined)/len(clean):.1%})")
    print(f"Eligibility excluded: {len(excluded)}/{len(clean)} ({len(excluded)/len(clean):.1%})")

    # Validate Stage 01b review groups and reason counts
    required_review = ["review_reason_codes", "review_reason_count", "review_group_id"]
    if any(column not in quarantined for column in required_review):
        raise ValueError(f"Quarantine file lacks required review metadata: {required_review}")

    # Stage 01b encodes multiple review reasons with a semicolon-space separator.
    review_reasons = quarantined["review_reason_codes"].fillna("").str.split("; ", regex=False)
    if not (review_reasons.str.len() == quarantined["review_reason_count"]).all():
        raise ValueError("Quarantine review_reason_count differs from review_reason_codes")
    review_summary = (review_reasons.explode().value_counts()
                      .rename_axis("review_reason").reset_index(name="records"))

    # 01b assigns group identifiers to both linked records and singleton review cases.
    if "group_size" not in quarantined:
        raise ValueError("Missing group_size in quarantine audit metadata")
    quarantine_groups = quarantined.groupby("review_group_id", dropna=False)
    group_sizes = quarantine_groups["source_excel_row"].size()
    if not (quarantine_groups["group_size"].first() == group_sizes).all():
        raise ValueError("Inconsistent group_size in quarantine metadata")
    pair_groups = int((group_sizes > 1).sum())
    individual_flags = int((group_sizes == 1).sum())
    print(f"Pair/cluster groups: {pair_groups}; records not assigned to a pair/cluster: {individual_flags}")
    print("Reasons for quarantine (not mutually exclusive):")
    print_table(review_summary)

    # Summarize Stage 01 normalization and audit events
    # An issue is one log entry, not necessarily one affected participant.
    issue_summary = (errors.groupby(["issue", "action"], dropna=False)
                     .size().reset_index(name="entries")
                     .sort_values("entries", ascending=False).reset_index(drop=True))

    issue_by_column = (errors.groupby("column", dropna=False).size()
                       .reset_index(name="entries")
                       .sort_values("entries", ascending=False).reset_index(drop=True))

    logged_rows = set(errors["source_excel_row"].dropna().astype(int))
    example_rows = set(examples["source_excel_row"].astype(int))
    if logged_rows != example_rows:
        raise ValueError("error_examples.csv does not match the rows recorded in data_errors.csv")

    print(f"Log entries: {len(errors)}")
    print(f"Source records with at least one logged issue: {len(logged_rows)}")
    print(f"Rows in error_examples.csv: {len(examples)}")
    print("\nEntries by issue type and action:")
    print_table(issue_summary)
    print("\nEntries by column:")
    print_table(issue_by_column)
    print("\nNote: issue counts can overlap within the same participant.")

    # Summarize factor categories before and after eligibility
    factors = ["age_group", "sex_category", "sbp_category", "dbp_category", "bmi_category", "bmi_reference"]
    missing_factors = [factor for factor in factors if factor not in categorized or factor not in final]
    if missing_factors:
        raise ValueError(f"Missing category columns: {missing_factors}")

    factor_tables = {}
    for factor in factors:
        before = categorized[factor].fillna("Missing").value_counts(dropna=False)
        after = final[factor].fillna("Missing").value_counts(dropna=False)
        table = pd.DataFrame({"categorized_n": before, "retained_n": after}).fillna(0).astype(int)
        table["categorized_pct"] = (100 * table["categorized_n"] / len(categorized)).round(1)
        table["retained_pct"] = (100 * table["retained_n"] / len(final)).round(1)
        table.index.name = factor
        factor_tables[factor] = table.reset_index()
        print(f"\n{factor}")
        print_table(factor_tables[factor])

    # Validate exclusion reason codes and multiplicity
    needed = ["exclusion_count", "exclusion_reasons"]
    if any(name not in excluded for name in needed):
        raise ValueError("Exclusion count/reasons columns are missing")

    # Split the exact separator written by Stage 03.
    all_reasons = excluded["exclusion_reasons"].fillna("").str.split(" | ", regex=False)
    if not (all_reasons.str.len() == excluded["exclusion_count"]).all():
        raise ValueError("Some exclusion_count values do not match the listed reasons")

    reason_summary = (all_reasons.explode().value_counts()
                      .rename_axis("reason").reset_index(name="participants"))
    reason_summary["percent_of_excluded"] = (
        100 * reason_summary["participants"] / len(excluded)
    ).round(1)

    multiplicity = (excluded["exclusion_count"].value_counts().sort_index()
                    .rename_axis("reasons_per_participant")
                    .reset_index(name="participants"))

    reason_combinations = (excluded["exclusion_reasons"].value_counts()
                           .rename_axis("combined_reasons").reset_index(name="participants"))

    print("Exclusion reasons (not mutually exclusive):")
    print_table(reason_summary)
    print("\nNumber of distinct reasons per excluded participant:")
    print_table(multiplicity)
    print("\nObserved combinations of exclusion reasons:")
    print_table(reason_combinations)
    print(f"\nExcluded participants with multiple reasons: {(excluded['exclusion_count'] > 1).sum()}")

    # Describe final cohort composition and factorial support
    age_by_sex = pd.crosstab(final["age_group"], final["sex_category"])
    sbp_by_bmi = pd.crosstab(final["sbp_category"], final["bmi_category"])
    dbp_by_bmi = pd.crosstab(final["dbp_category"], final["bmi_category"])

    # Each pressure measurement defines a separate four-factor analysis.
    # The two pressure categories must not be merged into a new factor.
    four_factor_counts = {}
    for pressure_factor in ["sbp_category", "dbp_category"]:
        four_factor_counts[pressure_factor] = (
            final.groupby(
                ["age_group", "sex_category", pressure_factor, "bmi_category"],
                dropna=False
            ).size().reset_index(name="participants")
        )

    print("Age group × sex (retained sample):")
    print_table(age_by_sex)
    print("\nSystolic BP category × BMI category (retained sample):")
    print_table(sbp_by_bmi)
    print("\nDiastolic BP category × BMI category (retained sample):")
    print_table(dbp_by_bmi)

    for pressure_factor, counts in four_factor_counts.items():
        print(f"\nAge × sex × {pressure_factor} × BMI")
        print("Observed combinations:", len(counts))
        print("Combinations with fewer than 5 participants:", (counts["participants"] < 5).sum())
        print("Combinations with fewer than 10 participants:", (counts["participants"] < 10).sum())
        print("Smallest observed four-factor groups:")
        print_table(counts.sort_values("participants").head(15))

    hrv_columns = ["t2m_pre_mean_rr", "t2m_pre_mean_hr", "t2m_pre_sdnn",
                   "t2m_pre_rmssd", "t2m_pre_hf", "t2m_pre_lf", "t2m_pre_vlf"]
    missing_hrv = final[hrv_columns].isna().sum().rename("missing_n").reset_index()
    missing_hrv.columns = ["hrv_variable", "missing_n"]
    print("\nRemaining missing HRV values:")
    print_table(missing_hrv)

    # Write the Markdown preprocessing summary
    # A single readable report; no dataset is rewritten.
    report = [
        "# HRV preprocessing summary",
        "",
        "Based on the outputs of Stages 01, 01b, 02, and 03.",
        "",
        "## Dataset flow",
        flow.to_markdown(index=False),
        "",
        f"Final retention: {len(final)}/{len(clean)} ({len(final)/len(clean):.1%}) of original records.",
        f"Quarantined for quality review: {len(quarantined)}/{len(clean)} ({len(quarantined)/len(clean):.1%}).",
        f"Eligibility exclusions after 01b: {len(excluded)}/{len(clean)} ({len(excluded)/len(clean):.1%}).",
        "Quarantine does not confirm errors. Suspicious records remain available for future review.",
        "",
        "## Stage 01b quality-review quarantine",
        f"Groups with paired/clustered records: {pair_groups}; singleton review records: {individual_flags}.",
        "Review-reason frequencies overlap and must not be summed.",
        review_summary.to_markdown(index=False),
        "",
        "## Cleaning and validation",
        f"Log entries: {len(errors)}. Unique source records with logged issues: {len(logged_rows)}.",
        f"Original error examples: {len(examples)} rows.",
        "",
        issue_summary.to_markdown(index=False),
        "",
        "### Issues by column",
        issue_by_column.to_markdown(index=False),
        "",
        "## Factor categories",
    ]
    for factor, table in factor_tables.items():
        report.extend(["", f"### {factor}", table.to_markdown(index=False)])

    report.extend([
        "", "## Eligibility exclusions after quality quarantine",
        "Reasons are not mutually exclusive; counts should not be summed to obtain excluded participants.",
        reason_summary.to_markdown(index=False),
        "", "### Number of reasons per participant",
        multiplicity.to_markdown(index=False),
        "", "### Observed exclusion combinations",
        reason_combinations.assign(
            combined_reasons=lambda frame: frame["combined_reasons"].str.replace("|", r"\|", regex=False)
        ).to_markdown(index=False),
        "", "## Final sample: age by sex",
        age_by_sex.to_markdown(),
        "", "## Final sample: systolic BP by BMI",
        sbp_by_bmi.to_markdown(),
        "", "## Final sample: diastolic BP by BMI",
        dbp_by_bmi.to_markdown(),
        "", "## Four-factor combinations",
        "Age × sex × pressure × BMI is summarized separately for systolic and diastolic pressure.",
    ])

    for pressure_factor, counts in four_factor_counts.items():
        report.extend([
            "",
            f"### Age × sex × {pressure_factor} × BMI",
            f"Observed combinations: {len(counts)}; "
            f"fewer than five participants: {(counts['participants'] < 5).sum()}; "
            f"fewer than ten: {(counts['participants'] < 10).sum()}.",
            "",
            "Smallest observed groups:",
            counts.sort_values("participants").head(15).to_markdown(index=False),
        ])

    report.extend([
        "", "## Missing HRV values in the final sample",
        missing_hrv.to_markdown(index=False),
        "",
    ])

    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text("\n".join(report), encoding="utf-8")
    print(f"Saved: {output_file}")
    print("All input datasets remain unchanged.")
    return output_file


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Cross-stage HRV preprocessing verification and Markdown summary."
    )
    parser.add_argument(
        "--data-dir", type=Path, default=DEFAULT_DATA_DIR,
        help="Directory containing Stages 01, 01b, 02, and 03 CSV outputs.",
    )
    parser.add_argument(
        "--output-file", type=Path, default=None,
        help="Markdown report path (default: <data-dir>/preprocessing_summary.md).",
    )
    args = parser.parse_args()
    run(args.data_dir, args.output_file)


if __name__ == "__main__":
    main()
