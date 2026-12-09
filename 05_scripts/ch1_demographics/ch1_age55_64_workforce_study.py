"""
Chapter 1 (Subchapter 1.1): Ageing Workforce Lens — Age 55-64 Demographic Study
Script: 05_scripts/ch1_demographics/ch1_age55_64_workforce_study.py
Author: Marco Crapanzano
Purpose: Compute structural and 10-year cohort-shift metrics for the 55-64
         late-career workforce bracket (Y55-59 and Y60-64) across Italian
         NUTS-2 regions and study nations without duplicating full-pyramid
         ingestion, with full source provenance and codebook export.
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

AGE_55_64_CODES: set[str] = {"Y55-59", "Y60-64"}
WORKING_AGE_15_64_CODES: set[str] = {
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
    ("total_pop", "Derived (Pyramid Panel)", "sum(pop_count)", "Total population across harmonized cohorts", "Persons"),
    ("pop_15_64", "Derived (Pyramid Panel)", "sum(ages 15-64)", "Working-age cohort population (15-64)", "Persons"),
    ("pop_55_64", "Derived (Pyramid Panel)", "sum(Y55-59, Y60-64)", "Late-career workforce age population (55-64)", "Persons"),
    ("male_55_64", "Derived (Pyramid Panel)", "sum(55-64, M)", "Male population aged 55-64", "Persons"),
    ("female_55_64", "Derived (Pyramid Panel)", "sum(55-64, F)", "Female population aged 55-64", "Persons"),
    ("share_55_64_total_pct", "Derived", "pop_55_64 / total_pop * 100", "Share of total population aged 55-64", "Percent (%)"),
    ("share_55_64_working_pct", "Derived", "pop_55_64 / pop_15_64 * 100", "Late-career share within working-age population (15-64)", "Percent (%)"),
    ("female_to_male_ratio_55_64", "Derived", "female_55_64 / male_55_64", "Female-to-male sex ratio at ages 55-64", "Ratio"),
    ("delta_share_55_64_10y_pp", "Derived (Cohort Shift)", "share_55_64_total_pct - lag(10y)", "10-year change in 55-64 share of total population", "Percentage points"),
    ("delta_share_55_64_working_10y_pp", "Derived (Cohort Shift)", "share_55_64_working_pct - lag(10y)", "10-year change in 55-64 share of working-age (15-64)", "Percentage points"),
    ("delta_fm_ratio_55_64_10y", "Derived (Cohort Shift)", "fm_55_64 - lag(fm_55_64, 10y)", "10-year change in female-to-male ratio at ages 55-64", "Ratio delta"),
    ("source_dataset", "Provenance Tag", "Upstream dataset ID", "Upstream pyramid dataset supplying the observations", "String"),
    ("retrieved_utc", "Pipeline Audit Metadata", "ISO-8601 UTC", "Timestamp when age 55-64 workforce study was generated", "Timestamp"),
]


def _compute_55_64_metrics(
    df: pd.DataFrame,
    unit_level: str,
    id_col: str,
    name_col: str,
    group_col: str,
    total_col: str,
) -> pd.DataFrame:
    """Aggregate cohort-sex-age rows into unit-year 55-64 workforce indicators."""
    keys = [id_col, name_col, group_col, "year"]
    if "source_dataset" in df.columns:
        keys.append("source_dataset")

    totals = (
        df.groupby(keys, as_index=False)[total_col]
        .first()
        .rename(columns={total_col: "total_pop"})
    )

    pop_15_64 = (
        df[df["age_code"].isin(WORKING_AGE_15_64_CODES)]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_15_64"})
    )
    pop_55_64 = (
        df[df["age_code"].isin(AGE_55_64_CODES)]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_55_64"})
    )
    m_55_64 = (
        df[(df["age_code"].isin(AGE_55_64_CODES)) & (df["sex_code"] == "M")]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "male_55_64"})
    )
    f_55_64 = (
        df[(df["age_code"].isin(AGE_55_64_CODES)) & (df["sex_code"] == "F")]
        .groupby([id_col, "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "female_55_64"})
    )

    out = totals.copy()
    for part in (pop_15_64, pop_55_64, m_55_64, f_55_64):
        out = out.merge(part, on=[id_col, "year"], how="left")

    out["share_55_64_total_pct"] = np.where(
        out["total_pop"] > 0, (out["pop_55_64"] / out["total_pop"]) * 100.0, np.nan
    )
    out["share_55_64_working_pct"] = np.where(
        out["pop_15_64"] > 0, (out["pop_55_64"] / out["pop_15_64"]) * 100.0, np.nan
    )
    out["female_to_male_ratio_55_64"] = np.where(
        out["male_55_64"] > 0, out["female_55_64"] / out["male_55_64"], np.nan
    )

    # Exact 10-year cohort shift lookup (year - SHIFT_HORIZON_YEARS)
    prior_lookup = out[
        [
            id_col,
            "year",
            "share_55_64_total_pct",
            "share_55_64_working_pct",
            "female_to_male_ratio_55_64",
        ]
    ].copy()
    prior_lookup["year"] = prior_lookup["year"] + SHIFT_HORIZON_YEARS
    prior_lookup = prior_lookup.rename(
        columns={
            "share_55_64_total_pct": "prior_share_55_64_total_pct",
            "share_55_64_working_pct": "prior_share_55_64_working_pct",
            "female_to_male_ratio_55_64": "prior_fm_55_64",
        }
    )

    out = out.merge(prior_lookup, on=[id_col, "year"], how="left")
    out["delta_share_55_64_10y_pp"] = (
        out["share_55_64_total_pct"] - out["prior_share_55_64_total_pct"]
    )
    out["delta_share_55_64_working_10y_pp"] = (
        out["share_55_64_working_pct"] - out["prior_share_55_64_working_pct"]
    )
    out["delta_fm_ratio_55_64_10y"] = (
        out["female_to_male_ratio_55_64"] - out["prior_fm_55_64"]
    )

    out["unit_level"] = unit_level
    out = out.rename(
        columns={id_col: "unit_id", name_col: "unit_name", group_col: "group_label"}
    )
    if "source_dataset" not in out.columns:
        out["source_dataset"] = f"Derived:{unit_level}"
    out["retrieved_utc"] = RETRIEVAL_TIMESTAMP

    ordered_cols = [
        "unit_level",
        "unit_id",
        "unit_name",
        "group_label",
        "year",
        "total_pop",
        "pop_15_64",
        "pop_55_64",
        "male_55_64",
        "female_55_64",
        "share_55_64_total_pct",
        "share_55_64_working_pct",
        "female_to_male_ratio_55_64",
        "delta_share_55_64_10y_pp",
        "delta_share_55_64_working_10y_pp",
        "delta_fm_ratio_55_64_10y",
        "source_dataset",
        "retrieved_utc",
    ]
    return out[ordered_cols]


def build_age55_64_workforce_panel() -> pd.DataFrame:
    """Build combined regional and national 55-64 ageing workforce panel."""
    frames: list[pd.DataFrame] = []

    italy_path = DIR_WRANGLE / "ch1_italy_pyramid_panel.csv"
    if italy_path.exists():
        it_df = pd.read_csv(italy_path)
        frames.append(
            _compute_55_64_metrics(
                it_df,
                unit_level="NUTS2_REGION",
                id_col="nuts2_code",
                name_col="region_name",
                group_col="macro_area",
                total_col="total_pop_region_year",
            )
        )
    else:
        print(f"Warning: {italy_path} not found; skipping Italian regional 55-64 metrics.")

    nations_path = DIR_WRANGLE / "ch1_nations_pyramid_panel.csv"
    if nations_path.exists():
        nat_df = pd.read_csv(nations_path)
        frames.append(
            _compute_55_64_metrics(
                nat_df,
                unit_level="NATION",
                id_col="iso3",
                name_col="country_name",
                group_col="bloc_group",
                total_col="total_pop_country_year",
            )
        )
    else:
        print(f"Warning: {nations_path} not found; skipping study nations 55-64 metrics.")

    if not frames:
        raise FileNotFoundError(
            "No upstream pyramid panels found in 02_data_processed/ch1_demographics/."
        )

    return pd.concat(frames, ignore_index=True).sort_values(
        ["unit_level", "year", "unit_id"]
    ).reset_index(drop=True)


def export_codebooks_and_latest(panel: pd.DataFrame) -> None:
    """Export CSV/Markdown codebooks and latest available 55-64 snapshot per unit."""
    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"],
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(panel.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch1_age55_64_workforce_codebook.csv", index=False)

    md_lines = [
        "# Chapter 1.1 (Age 55–64 Ageing Workforce Study) Variable & Provenance Codebook",
        "",
        "- **Dataset:** `02_data_processed/ch1_demographics/ch1_age55_64_workforce_panel.csv`",
        "- **Script:** `05_scripts/ch1_demographics/ch1_age55_64_workforce_study.py`",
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
    (DIR_WRANGLE / "ch1_age55_64_workforce_codebook.md").write_text(
        "\n".join(md_lines) + "\n", encoding="utf-8"
    )

    latest_df = (
        panel.dropna(subset=["share_55_64_total_pct"])
        .sort_values("year")
        .groupby(["unit_level", "unit_id"], as_index=False)
        .last()
    )
    latest_df.to_csv(DIR_OUTPUTS / "ch1_age55_64_workforce_latest.csv", index=False)


def main() -> None:
    panel = build_age55_64_workforce_panel()
    out_path = DIR_WRANGLE / "ch1_age55_64_workforce_panel.csv"
    panel.to_csv(out_path, index=False)
    export_codebooks_and_latest(panel)
    print(f"Saved {len(panel):,} rows to {out_path}")


if __name__ == "__main__":
    main()