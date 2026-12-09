"""
Chapter 1 (Subchapter 1.1): Demographic Scope & Significance — Structural & Cohort Study
Script: 05_scripts/ch1_demographics/ch1_other_demographic_study.py
Author: Marco Crapanzano
Purpose: Compute cross-cutting demographic significance indicators—cohort shift
         pace, working-age support ratios, oldest-old (80+) concentration, and
         older-age sex imbalances—across Italian NUTS-2 regions and study
         nations for Subchapter 1.1, with full provenance and codebooks.
"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd

# -------------------------------------------------------------------------
# 1. REPOSITORY DIRECTORY SETUP & PROVENANCE CONSTANTS
# -------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[2]
DIR_WRANGLE = BASE_DIR / "02_data_processed" / "ch1_demographics"
DIR_OUTPUTS = BASE_DIR / "04_outputs" / "ch1_demographics"

DIR_WRANGLE.mkdir(parents=True, exist_ok=True)
DIR_OUTPUTS.mkdir(parents=True, exist_ok=True)

RETRIEVAL_TIMESTAMP = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SHIFT_HORIZON_YEARS = 10

OLD_AGE_CODES: set[str] = {"Y65-69", "Y70-74", "Y75-79", "Y80-84", "Y85_MAX", "Y80_MAX"}
OLDEST_OLD_CODES: set[str] = {"Y80-84", "Y85_MAX", "Y80_MAX"}
WORKING_AGE_CODES: set[str] = {
    "Y15-19",
    "Y20-24",
    "Y25-29",
    "Y30-34",
    "Y35-39",
    "Y40-44",
    "Y45-49",
    "Y50-54",
    "Y55-59",
    "Y60-64",
}

CODEBOOK_ENTRIES: list[tuple[str, str, str, str, str]] = [
    ("unit_level", "Marco Crapanzano Classification", "NUTS2_REGION / NATION", "Analytical unit tier (regional vs. national)", "Category"),
    ("unit_id", "Administrative Identifier", "nuts2_code / iso3", "Region code (IT*) or ISO-3 country code", "Code"),
    ("unit_name", "Official Label", "region_name / country_name", "Region or country name", "String"),
    ("group_label", "Macro Grouping", "macro_area / bloc_group", "Italian macro-area or institutional country bloc", "Category"),
    ("year", "Panel Time Index", "year", "Calendar observation year", "Year"),
    ("total_pop", "Derived (Pyramid Panel)", "sum(pop_count)", "Total population across cohorts", "Persons"),
    ("pop_15_64", "Derived (Pyramid Panel)", "sum(ages 15-64)", "Working-age cohort population (15-64)", "Persons"),
    ("pop_65plus", "Derived (Pyramid Panel)", "sum(ages 65+)", "Older-adult cohort population (65+)", "Persons"),
    ("pop_80plus", "Derived (Pyramid Panel)", "sum(ages 80+)", "Oldest-old cohort population (80+)", "Persons"),
    ("share_65plus_pct", "Derived", "pop_65plus / total_pop * 100", "Share of population aged 65+", "Percent (%)"),
    ("share_80plus_pct", "Derived", "pop_80plus / total_pop * 100", "Share of population aged 80+ (oldest-old)", "Percent (%)"),
    ("oldest_old_share_of_65plus_pct", "Derived", "pop_80plus / pop_65plus * 100", "Share of the 65+ population aged 80 and older", "Percent (%)"),
    ("old_age_dependency_ratio", "Derived", "pop_65plus / pop_15_64 * 100", "Old-age dependency ratio (65+ per 100 aged 15-64)", "Percent (%)"),
    ("potential_support_ratio_15_64_per_65plus", "Derived", "pop_15_64 / pop_65plus", "Working-age persons (15-64) per older adult (65+)", "Ratio"),
    ("female_to_male_ratio_65plus", "Derived", "female_65plus / male_65plus", "Female-to-male sex ratio at ages 65+", "Ratio"),
    ("female_to_male_ratio_80plus", "Derived", "female_80plus / male_80plus", "Female-to-male sex ratio at ages 80+", "Ratio"),
    ("delta_share_65plus_10y_pp", "Derived (Cohort Shift)", "share_65plus_pct - lag(share_65plus_pct, 10y)", "10-year change in 65+ population share", "Percentage points"),
    ("delta_share_80plus_10y_pp", "Derived (Cohort Shift)", "share_80plus_pct - lag(share_80plus_pct, 10y)", "10-year change in 80+ population share", "Percentage points"),
    ("delta_support_ratio_10y", "Derived (Cohort Shift)", "support_ratio - lag(support_ratio, 10y)", "10-year change in potential support ratio (15-64 / 65+)", "Ratio delta"),
    ("source_dataset", "Provenance Tag", "Upstream dataset ID", "Upstream pyramid dataset(s) used", "String"),
    ("retrieved_utc", "Pipeline Audit Metadata", "ISO-8601 UTC", "Timestamp when derived study was generated", "Timestamp"),
]


def _aggregate_pyramid_to_unit_year(
    df: pd.DataFrame,
    unit_level: str,
    id_col: str,
    name_col: str,
    group_col: str,
    total_col: str,
) -> pd.DataFrame:
    """Aggregate cohort-sex-age rows to unit-year structural demographic indicators."""
    base_keys = [id_col, name_col, group_col, "year"]
    if "source_dataset" in df.columns:
        base_keys.append("source_dataset")

    totals = (
        df.groupby(base_keys, as_index=False)[total_col]
        .first()
        .rename(columns={total_col: "total_pop"})
    )

    pop_15_64 = (
        df[df["age_code"].isin(WORKING_AGE_CODES)]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_15_64"})
    )
    pop_65 = (
        df[df["age_code"].isin(OLD_AGE_CODES)]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_65plus"})
    )
    pop_80 = (
        df[df["age_code"].isin(OLDEST_OLD_CODES)]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_80plus"})
    )
    m_65 = (
        df[(df["age_code"].isin(OLD_AGE_CODES)) & (df["sex_code"] == "M")]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "male_65plus"})
    )
    f_65 = (
        df[(df["age_code"].isin(OLD_AGE_CODES)) & (df["sex_code"] == "F")]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "female_65plus"})
    )
    m_80 = (
        df[(df["age_code"].isin(OLDEST_OLD_CODES)) & (df["sex_code"] == "M")]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "male_80plus"})
    )
    f_80 = (
        df[(df["age_code"].isin(OLDEST_OLD_CODES)) & (df["sex_code"] == "F")]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "female_80plus"})
    )

    out = totals.copy()
    for part in (pop_15_64, pop_65, pop_80, m_65, f_65, m_80, f_80):
        out = out.merge(part, on=[id_col, "year"], how="left")

    out["share_65plus_pct"] = np.where(
        out["total_pop"] > 0, (out["pop_65plus"] / out["total_pop"]) * 100.0, np.nan
    )
    out["share_80plus_pct"] = np.where(
        out["total_pop"] > 0, (out["pop_80plus"] / out["total_pop"]) * 100.0, np.nan
    )
    out["oldest_old_share_of_65plus_pct"] = np.where(
        out["pop_65plus"] > 0, (out["pop_80plus"] / out["pop_65plus"]) * 100.0, np.nan
    )
    out["old_age_dependency_ratio"] = np.where(
        out["pop_15_64"] > 0, (out["pop_65plus"] / out["pop_15_64"]) * 100.0, np.nan
    )
    out["potential_support_ratio_15_64_per_65plus"] = np.where(
        out["pop_65plus"] > 0, out["pop_15_64"] / out["pop_65plus"], np.nan
    )
    out["female_to_male_ratio_65plus"] = np.where(
        out["male_65plus"] > 0, out["female_65plus"] / out["male_65plus"], np.nan
    )
    out["female_to_male_ratio_80plus"] = np.where(
        out["male_80plus"] > 0, out["female_80plus"] / out["male_80plus"], np.nan
    )

    # Compute exact 10-year cohort shifts by matching year - SHIFT_HORIZON_YEARS
    prior_lookup = out[
        [
            id_col,
            "year",
            "share_65plus_pct",
            "share_80plus_pct",
            "potential_support_ratio_15_64_per_65plus",
        ]
    ].copy()
    prior_lookup["year"] = prior_lookup["year"] + SHIFT_HORIZON_YEARS
    prior_lookup = prior_lookup.rename(
        columns={
            "share_65plus_pct": "prior_share_65plus_pct",
            "share_80plus_pct": "prior_share_80plus_pct",
            "potential_support_ratio_15_64_per_65plus": "prior_support_ratio",
        }
    )

    out = out.merge(prior_lookup, on=[id_col, "year"], how="left")
    out["delta_share_65plus_10y_pp"] = (
        out["share_65plus_pct"] - out["prior_share_65plus_pct"]
    )
    out["delta_share_80plus_10y_pp"] = (
        out["share_80plus_pct"] - out["prior_share_80plus_pct"]
    )
    out["delta_support_ratio_10y"] = (
        out["potential_support_ratio_15_64_per_65plus"] - out["prior_support_ratio"]
    )

    out["unit_level"] = unit_level
    out = out.rename(
        columns={id_col: "unit_id", name_col: "unit_name", group_col: "group_label"}
    )
    if "source_dataset" not in out.columns:
        out["source_dataset"] = f"Derived:{unit_level}"
    out["retrieved_utc"] = RETRIEVAL_TIMESTAMP

    keep_cols = [
        "unit_level",
        "unit_id",
        "unit_name",
        "group_label",
        "year",
        "total_pop",
        "pop_15_64",
        "pop_65plus",
        "pop_80plus",
        "share_65plus_pct",
        "share_80plus_pct",
        "oldest_old_share_of_65plus_pct",
        "old_age_dependency_ratio",
        "potential_support_ratio_15_64_per_65plus",
        "female_to_male_ratio_65plus",
        "female_to_male_ratio_80plus",
        "delta_share_65plus_10y_pp",
        "delta_share_80plus_10y_pp",
        "delta_support_ratio_10y",
        "source_dataset",
        "retrieved_utc",
    ]
    return out[keep_cols]


def build_demographic_significance_panel() -> pd.DataFrame:
    """Load regional and national pyramid panels and build unified significance study."""
    frames: list[pd.DataFrame] = []

    italy_path = DIR_WRANGLE / "ch1_italy_pyramid_panel.csv"
    if italy_path.exists():
        it_df = pd.read_csv(italy_path)
        frames.append(
            _aggregate_pyramid_to_unit_year(
                it_df,
                unit_level="NUTS2_REGION",
                id_col="nuts2_code",
                name_col="region_name",
                group_col="macro_area",
                total_col="total_pop_region_year",
            )
        )
    else:
        print(f"Warning: {italy_path} not found; skipping regional significance metrics.")

    nations_path = DIR_WRANGLE / "ch1_nations_pyramid_panel.csv"
    if nations_path.exists():
        nat_df = pd.read_csv(nations_path)
        frames.append(
            _aggregate_pyramid_to_unit_year(
                nat_df,
                unit_level="NATION",
                id_col="iso3",
                name_col="country_name",
                group_col="bloc_group",
                total_col="total_pop_country_year",
            )
        )
    else:
        print(f"Warning: {nations_path} not found; skipping national significance metrics.")

    if not frames:
        raise FileNotFoundError(
            "No upstream Chapter 1 pyramid panels found in 02_data_processed/ch1_demographics/."
        )

    combined = pd.concat(frames, ignore_index=True)
    return combined.sort_values(["unit_level", "year", "unit_id"]).reset_index(drop=True)


def export_codebooks_and_latest(panel: pd.DataFrame) -> None:
    """Export CSV/Markdown codebooks and latest available observation per unit."""
    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"],
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(panel.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch1_demographic_significance_codebook.csv", index=False)

    md_lines = [
        "# Chapter 1.1 (Demographic Significance & Cohort Study) Codebook",
        "",
        "- **Dataset:** `02_data_processed/ch1_demographics/ch1_demographic_significance_panel.csv`",
        "- **Script:** `05_scripts/ch1_demographics/ch1_other_demographic_study.py`",
        f"- **Retrieval Timestamp (UTC):** `{RETRIEVAL_TIMESTAMP}`",
        "",
        "| Variable Name | Institution / Database | Indicator Code | Description | Unit |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for _, row in cb_df.iterrows():
        md_lines.append(
            f"| `{row['variable_name']}` | {row['institution_database']} | "
            f"`{row['indicator_code']}` | {row['description']} | {row['unit']} |"
        )
    (DIR_WRANGLE / "ch1_demographic_significance_codebook.md").write_text(
        "\n".join(md_lines) + "\n", encoding="utf-8"
    )

    latest_df = (
        panel.sort_values("year")
        .groupby(["unit_level", "unit_id"], as_index=False)
        .last()
    )
    latest_df.to_csv(
        DIR_OUTPUTS / "ch1_demographic_significance_latest.csv", index=False
    )


def main() -> None:
    panel = build_demographic_significance_panel()
    out_path = DIR_WRANGLE / "ch1_demographic_significance_panel.csv"
    panel.to_csv(out_path, index=False)
    export_codebooks_and_latest(panel)
    print(f"Saved {len(panel):,} rows to {out_path}")


if __name__ == "__main__":
    main()