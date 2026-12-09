"""
Chapter 1 (Subchapter 1.1): Demographic Scope & Significance — Italy NUTS-2 Pyramids
Script: 05_scripts/ch1_demographics/ch1_italy_pyramids_ingestion.py
Author: Marco Crapanzano
Purpose: Ingest, validate, and harmonize Eurostat NUTS-2 5-year age-by-sex
         population structure (demo_r_pjangroup, with demo_r_d2jan aggregation
         fallback) for Italy's NUTS-2 regions to build demographic pyramids and
         cohort-structure metrics for Subchapter 1.1.
"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd

try:
    import eurostat

    HAS_EUROSTAT = True
except ImportError:
    HAS_EUROSTAT = False

# -------------------------------------------------------------------------
# 1. REPOSITORY DIRECTORY SETUP & PROVENANCE CONSTANTS
# -------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[2]
DIR_RAW = BASE_DIR / "01_data_raw" / "ch1_demographics"
DIR_WRANGLE = BASE_DIR / "02_data_processed" / "ch1_demographics"
DIR_OUTPUTS = BASE_DIR / "04_outputs" / "ch1_demographics"

for directory in (DIR_RAW, DIR_WRANGLE, DIR_OUTPUTS):
    directory.mkdir(parents=True, exist_ok=True)

RETRIEVAL_TIMESTAMP = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
DATASET_PRIMARY = "demo_r_pjangroup"
DATASET_FALLBACK = "demo_r_d2jan"

AGE_BAND_ORDER: list[str] = [
    "Y_LT5",
    "Y5-9",
    "Y10-14",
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
    "Y65-69",
    "Y70-74",
    "Y75-79",
    "Y80-84",
    "Y85_MAX",
]

AGE_BAND_ALIASES: dict[str, str] = {
    "Y_LT5": "Y_LT5",
    "Y5-9": "Y5-9",
    "Y10-14": "Y10-14",
    "Y15-19": "Y15-19",
    "Y20-24": "Y20-24",
    "Y25-29": "Y25-29",
    "Y30-34": "Y30-34",
    "Y35-39": "Y35-39",
    "Y40-44": "Y40-44",
    "Y45-49": "Y45-49",
    "Y50-54": "Y50-54",
    "Y55-59": "Y55-59",
    "Y60-64": "Y60-64",
    "Y65-69": "Y65-69",
    "Y70-74": "Y70-74",
    "Y75-79": "Y75-79",
    "Y80-84": "Y80-84",
    "Y85_MAX": "Y85_MAX",
    "Y_GE85": "Y85_MAX",
}

AGE_BAND_LABELS: dict[str, str] = {
    "Y_LT5": "0–4",
    "Y5-9": "5–9",
    "Y10-14": "10–14",
    "Y15-19": "15–19",
    "Y20-24": "20–24",
    "Y25-29": "25–29",
    "Y30-34": "30–34",
    "Y35-39": "35–39",
    "Y40-44": "40–44",
    "Y45-49": "45–49",
    "Y50-54": "50–54",
    "Y55-59": "55–59",
    "Y60-64": "60–64",
    "Y65-69": "65–69",
    "Y70-74": "70–74",
    "Y75-79": "75–79",
    "Y80-84": "80–84",
    "Y85_MAX": "85+",
}

OLD_AGE_CODES: set[str] = {"Y65-69", "Y70-74", "Y75-79", "Y80-84", "Y85_MAX"}
OLDEST_OLD_CODES: set[str] = {"Y80-84", "Y85_MAX"}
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

ITALY_NUTS2_META: dict[str, tuple[str, str]] = {
    "ITC1": ("Piemonte", "North-West"),
    "ITC2": ("Valle d'Aosta", "North-West"),
    "ITC3": ("Liguria", "North-West"),
    "ITC4": ("Lombardia", "North-West"),
    "ITH1": ("P.A. Bolzano", "North-East"),
    "ITH2": ("P.A. Trento", "North-East"),
    "ITH3": ("Veneto", "North-East"),
    "ITH4": ("Friuli-Venezia Giulia", "North-East"),
    "ITH5": ("Emilia-Romagna", "North-East"),
    "ITI1": ("Toscana", "Center"),
    "ITI2": ("Umbria", "Center"),
    "ITI3": ("Marche", "Center"),
    "ITI4": ("Lazio", "Center"),
    "ITF1": ("Abruzzo", "South & Islands"),
    "ITF2": ("Molise", "South & Islands"),
    "ITF3": ("Campania", "South & Islands"),
    "ITF4": ("Puglia", "South & Islands"),
    "ITF5": ("Basilicata", "South & Islands"),
    "ITF6": ("Calabria", "South & Islands"),
    "ITG1": ("Sicilia", "South & Islands"),
    "ITG2": ("Sardegna", "South & Islands"),
}

CODEBOOK_ENTRIES: list[tuple[str, str, str, str, str]] = [
    ("nuts2_code", "Eurostat / ISTAT NUTS 2021", "geo", "NUTS-2 regional code for Italy", "Code"),
    ("region_name", "Eurostat / ISTAT Metadata", "NUTS-2 Label", "Official Italian region / autonomous province name", "String"),
    ("macro_area", "Marco Crapanzano Classification", "NUTS-1 Macro-Area", "North-West, North-East, Center, or South & Islands", "Category"),
    ("year", "Panel Time Index", "TIME_PERIOD", "Reference year (1 January population stock)", "Year"),
    ("sex_code", "Eurostat Dimension", "sex (M / F)", "Sex code (M = Male, F = Female)", "Code"),
    ("sex_label", "Harmonized Label", "Male / Female", "Human-readable sex label", "String"),
    ("age_code", "Eurostat Dimension", "age", "5-year age bracket code (Y_LT5 through Y85_MAX)", "Code"),
    ("age_label", "Harmonized Age Band", "0-4 ... 85+", "Display label for 5-year age bracket", "String"),
    ("age_order", "Ordinal Cohort Index", "1..18", "Bottom-to-top cohort ordering index for pyramids", "Integer"),
    ("pop_count", "Eurostat / ISTAT", "demo_r_pjangroup (NR)", "Population headcount by region, year, sex, and age band", "Persons"),
    ("total_pop_region_year", "Derived (Eurostat)", "sum(pop_count)", "Total regional population across all age bands and sexes", "Persons"),
    ("pop_share_pct", "Derived (Eurostat)", "(pop_count / total_pop_region_year) * 100", "Cohort share of total regional population", "Percent (%)"),
    ("pyramid_share_pct", "Derived (Pyramid Axis)", "-pop_share_pct (M), +pop_share_pct (F)", "Signed percentage share for left/right pyramid plotting", "Percent (%)"),
    ("share_65plus_pct", "Derived (Eurostat)", "pop_65plus / total_pop_region_year * 100", "Regional share aged 65 and older", "Percent (%)"),
    ("share_80plus_pct", "Derived (Eurostat)", "pop_80plus / total_pop_region_year * 100", "Regional share aged 80 and older (oldest-old)", "Percent (%)"),
    ("old_age_dependency_ratio", "Derived (Eurostat)", "(pop_65plus / pop_15_64) * 100", "Ratio of population 65+ to working-age 15-64", "Percent (%)"),
    ("female_to_male_ratio_65plus", "Derived (Eurostat)", "female_65plus / male_65plus", "Female-to-male ratio among population aged 65+", "Ratio"),
    ("source_dataset", "Eurostat Provenance", "Dataset ID", "Eurostat dataset queried for the observation", "String"),
    ("retrieved_utc", "Pipeline Audit Metadata", "ISO-8601 UTC", "Timestamp when raw data were retrieved", "Timestamp"),
]


def _resolve_column(df: pd.DataFrame, candidates: list[str]) -> str:
    lower_lookup = {col.lower(): col for col in df.columns}
    for candidate in candidates:
        if candidate.lower() in lower_lookup:
            return lower_lookup[candidate.lower()]
    raise KeyError(f"Expected one of {candidates}, got columns: {list(df.columns)}")


def _single_age_to_5y_code(age_str: str) -> str | None:
    """Map Eurostat single-year age code (Y_LT1, Y1..Y99, Y_OPEN) to 5-year band."""
    s = str(age_str).strip()
    if s in AGE_BAND_ALIASES:
        return AGE_BAND_ALIASES[s]
    if s == "Y_LT1":
        return "Y_LT5"
    if s in {"Y_OPEN", "Y_GE100"}:
        return "Y85_MAX"
    if s.startswith("Y") and s[1:].isdigit():
        age_num = int(s[1:])
        if age_num >= 85:
            return "Y85_MAX"
        low = (age_num // 5) * 5
        return "Y_LT5" if low == 0 else f"Y{low}-{low + 4}"
    return None


def fetch_and_clean_italy_pyramids() -> tuple[pd.DataFrame, str]:
    """Fetch Eurostat NUTS-2 age-sex data and normalize into 5-year age brackets."""
    if not HAS_EUROSTAT:
        raise ImportError(
            "The 'eurostat' package is required in .venv to run ch1_italy_pyramids_ingestion.py."
        )

    valid_codes = set(ITALY_NUTS2_META.keys())

    for dataset_code in (DATASET_PRIMARY, DATASET_FALLBACK):
        try:
            print(f"Fetching Eurostat dataset '{dataset_code}' for Italian NUTS-2 regions...")
            raw_df = eurostat.get_data_df(dataset_code, flags=False)
            if raw_df is None or raw_df.empty:
                continue

            geo_col = _resolve_column(raw_df, ["geo\\TIME_PERIOD", "geo"])
            sex_col = _resolve_column(raw_df, ["sex"])
            age_col = _resolve_column(raw_df, ["age"])

            filtered = raw_df[
                raw_df[geo_col].astype(str).str.strip().isin(valid_codes)
                & raw_df[sex_col].astype(str).str.strip().isin(["M", "F"])
            ].copy()

            unit_cols = [c for c in filtered.columns if c.lower() == "unit"]
            if unit_cols and "NR" in set(filtered[unit_cols[0]].dropna().astype(str)):
                filtered = filtered[filtered[unit_cols[0]].astype(str) == "NR"]

            filtered["age_code"] = filtered[age_col].map(_single_age_to_5y_code)
            filtered = filtered.dropna(subset=["age_code"]).copy()

            if filtered.empty:
                print(f"Warning: '{dataset_code}' yielded 0 valid age-sex rows after mapping.")
                continue

            raw_out = DIR_RAW / f"{dataset_code}_italy_nuts2_raw.csv"
            filtered.to_csv(raw_out, index=False)
            print(f"Archived filtered Italian NUTS-2 extract to: {raw_out}")

            year_cols = [col for col in filtered.columns if str(col).strip().isdigit()]
            long_df = filtered.melt(
                id_vars=[geo_col, sex_col, "age_code"],
                value_vars=year_cols,
                var_name="year",
                value_name="pop_count",
            )
            long_df["nuts2_code"] = long_df[geo_col].astype(str).str.strip()
            long_df["sex_code"] = long_df[sex_col].astype(str).str.strip()
            long_df["year"] = pd.to_numeric(long_df["year"], errors="coerce").astype("Int64")
            long_df["pop_count"] = pd.to_numeric(long_df["pop_count"], errors="coerce")
            long_df = long_df.dropna(subset=["nuts2_code", "sex_code", "age_code", "year", "pop_count"]).copy()
            long_df["year"] = long_df["year"].astype(int)

            # Sum single-year ages into 5-year bands if fallback dataset was used; mean if already 5-year
            agg_func = "sum" if dataset_code == "demo_r_d2jan" else "mean"
            long_df = (
                long_df.groupby(["nuts2_code", "year", "sex_code", "age_code"], as_index=False)["pop_count"]
                .agg(agg_func)
            )
            if not long_df.empty:
                return long_df, dataset_code
        except Exception as exc:
            print(f"Warning: Eurostat fetch failed for '{dataset_code}' ({exc}).")

    raise RuntimeError("Unable to retrieve valid Italian NUTS-2 age-sex cohort data from Eurostat.")


def enrich_italy_pyramid_panel(long_df: pd.DataFrame, dataset_code: str) -> pd.DataFrame:
    """Attach regional metadata, cohort shares, and summary demographic indicators."""
    long_df["region_name"] = long_df["nuts2_code"].map(lambda c: ITALY_NUTS2_META[c][0])
    long_df["macro_area"] = long_df["nuts2_code"].map(lambda c: ITALY_NUTS2_META[c][1])
    long_df["sex_label"] = np.where(long_df["sex_code"] == "M", "Male", "Female")
    long_df["age_label"] = long_df["age_code"].map(AGE_BAND_LABELS)
    order_map = {code: idx + 1 for idx, code in enumerate(AGE_BAND_ORDER)}
    long_df["age_order"] = long_df["age_code"].map(order_map).astype(int)

    reg_totals = (
        long_df.groupby(["nuts2_code", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "total_pop_region_year"})
    )
    panel = long_df.merge(reg_totals, on=["nuts2_code", "year"], how="left")

    panel["pop_share_pct"] = np.where(
        panel["total_pop_region_year"] > 0,
        (panel["pop_count"] / panel["total_pop_region_year"]) * 100.0,
        np.nan,
    )
    panel["pyramid_share_pct"] = np.where(
        panel["sex_code"] == "M",
        -panel["pop_share_pct"],
        panel["pop_share_pct"],
    )

    pop_65 = (
        panel[panel["age_code"].isin(OLD_AGE_CODES)]
        .groupby(["nuts2_code", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_65plus"})
    )
    pop_80 = (
        panel[panel["age_code"].isin(OLDEST_OLD_CODES)]
        .groupby(["nuts2_code", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_80plus"})
    )
    pop_15_64 = (
        panel[panel["age_code"].isin(WORKING_AGE_CODES)]
        .groupby(["nuts2_code", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_15_64"})
    )
    m_65 = (
        panel[(panel["age_code"].isin(OLD_AGE_CODES)) & (panel["sex_code"] == "M")]
        .groupby(["nuts2_code", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "male_65plus"})
    )
    f_65 = (
        panel[(panel["age_code"].isin(OLD_AGE_CODES)) & (panel["sex_code"] == "F")]
        .groupby(["nuts2_code", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "female_65plus"})
    )

    metrics = panel[["nuts2_code", "year"]].drop_duplicates().copy()
    for part in (pop_65, pop_80, pop_15_64, m_65, f_65, reg_totals):
        metrics = metrics.merge(part, on=["nuts2_code", "year"], how="left")

    metrics["share_65plus_pct"] = np.where(
        metrics["total_pop_region_year"] > 0,
        (metrics["pop_65plus"] / metrics["total_pop_region_year"]) * 100.0,
        np.nan,
    )
    metrics["share_80plus_pct"] = np.where(
        metrics["total_pop_region_year"] > 0,
        (metrics["pop_80plus"] / metrics["total_pop_region_year"]) * 100.0,
        np.nan,
    )
    metrics["old_age_dependency_ratio"] = np.where(
        metrics["pop_15_64"] > 0,
        (metrics["pop_65plus"] / metrics["pop_15_64"]) * 100.0,
        np.nan,
    )
    metrics["female_to_male_ratio_65plus"] = np.where(
        metrics["male_65plus"] > 0,
        metrics["female_65plus"] / metrics["male_65plus"],
        np.nan,
    )

    metric_cols = [
        "nuts2_code",
        "year",
        "share_65plus_pct",
        "share_80plus_pct",
        "old_age_dependency_ratio",
        "female_to_male_ratio_65plus",
    ]
    panel = panel.merge(metrics[metric_cols], on=["nuts2_code", "year"], how="left")
    panel["source_dataset"] = f"Eurostat:{dataset_code}"
    panel["retrieved_utc"] = RETRIEVAL_TIMESTAMP

    ordered_cols = [
        "nuts2_code",
        "region_name",
        "macro_area",
        "year",
        "sex_code",
        "sex_label",
        "age_code",
        "age_label",
        "age_order",
        "pop_count",
        "total_pop_region_year",
        "pop_share_pct",
        "pyramid_share_pct",
        "share_65plus_pct",
        "share_80plus_pct",
        "old_age_dependency_ratio",
        "female_to_male_ratio_65plus",
        "source_dataset",
        "retrieved_utc",
    ]
    return panel[ordered_cols].sort_values(
        ["year", "nuts2_code", "age_order", "sex_code"]
    ).reset_index(drop=True)


def export_codebooks_and_latest_snapshot(panel: pd.DataFrame) -> None:
    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"],
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(panel.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch1_italy_pyramids_codebook.csv", index=False)

    yr_min = int(panel["year"].min())
    yr_max = int(panel["year"].max())

    md_lines = [
        "# Chapter 1.1 (Italy NUTS-2 Pyramids) Variable & Provenance Codebook",
        "",
        "- **Dataset:** `02_data_processed/ch1_demographics/ch1_italy_pyramid_panel.csv`",
        "- **Ingestion Script:** `05_scripts/ch1_demographics/ch1_italy_pyramids_ingestion.py`",
        f"- **Retrieval Timestamp (UTC):** `{RETRIEVAL_TIMESTAMP}`",
        f"- **Coverage:** Italian NUTS-2 regions (`{yr_min}–{yr_max}`)",
        "",
        "| Variable Name | Institution / Database | Indicator Code | Description | Unit |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for _, row in cb_df.iterrows():
        md_lines.append(
            f"| `{row['variable_name']}` | {row['institution_database']} | "
            f"`{row['indicator_code']}` | {row['description']} | {row['unit']} |"
        )
    (DIR_WRANGLE / "ch1_italy_pyramids_codebook.md").write_text(
        "\n".join(md_lines) + "\n", encoding="utf-8"
    )

    latest_yr = int(panel["year"].max())
    latest_df = panel[panel["year"] == latest_yr].copy()
    latest_df.to_csv(DIR_OUTPUTS / "ch1_italy_pyramid_latest.csv", index=False)


def main() -> None:
    long_df, dataset_used = fetch_and_clean_italy_pyramids()
    panel = enrich_italy_pyramid_panel(long_df, dataset_used)
    panel_path = DIR_WRANGLE / "ch1_italy_pyramid_panel.csv"
    panel.to_csv(panel_path, index=False)
    export_codebooks_and_latest_snapshot(panel)
    print(
        f"Saved {len(panel):,} rows across {panel['nuts2_code'].nunique()} NUTS-2 units "
        f"({panel['year'].min()}-{panel['year'].max()}) to {panel_path} (source: {dataset_used})"
    )


if __name__ == "__main__":
    main()