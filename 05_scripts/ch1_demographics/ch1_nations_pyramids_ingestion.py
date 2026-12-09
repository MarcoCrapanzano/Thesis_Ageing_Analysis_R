"""
Chapter 1 (Subchapter 1.1): Demographic Scope & Significance — Study Nations Pyramids
Script: 05_scripts/ch1_demographics/ch1_nations_pyramids_ingestion.py
Author: Marco Crapanzano
Purpose: Ingest, validate, and harmonize national age-by-sex population structure
         across EU-27, OECD-38, and key global comparator economies to build
         comparable demographic pyramids for Subchapter 1.1, with full source
         provenance and codebook generation.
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

try:
    import wbgapi as wb

    HAS_WBGAPI = True
except ImportError:
    HAS_WBGAPI = False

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
EUROSTAT_DATASET = "demo_pjan"

EU_27: set[str] = {
    "AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA",
    "DEU", "GRC", "HUN", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT", "NLD",
    "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE",
}

OECD_38: set[str] = {
    "AUS", "AUT", "BEL", "CAN", "CHL", "COL", "CRI", "CZE", "DNK", "EST",
    "FIN", "FRA", "DEU", "GRC", "HUN", "ISL", "IRL", "ISR", "ITA", "JPN",
    "KOR", "LVA", "LTU", "LUX", "MEX", "NLD", "NZL", "NOR", "POL", "PRT",
    "SVK", "SVN", "ESP", "SWE", "CHE", "TUR", "GBR", "USA",
}

EXTRA_GLOBAL_COMPARATORS: set[str] = {
    "CHN", "IND", "BRA", "RUS", "NGA", "ZAF", "IDN", "ARG",
}

STUDY_NATIONS: list[str] = sorted(EU_27 | OECD_38 | EXTRA_GLOBAL_COMPARATORS)

ISO2_TO_ISO3: dict[str, str] = {
    "AT": "AUT", "BE": "BEL", "BG": "BGR", "HR": "HRV", "CY": "CYP",
    "CZ": "CZE", "DK": "DNK", "EE": "EST", "FI": "FIN", "FR": "FRA",
    "DE": "DEU", "EL": "GRC", "GR": "GRC", "HU": "HUN", "IE": "IRL",
    "IT": "ITA", "LV": "LVA", "LT": "LTU", "LU": "LUX", "MT": "MLT",
    "NL": "NLD", "PL": "POL", "PT": "PRT", "RO": "ROU", "SK": "SVK",
    "SI": "SVN", "ES": "ESP", "SE": "SWE", "NO": "NOR", "CH": "CHE",
    "IS": "ISL", "UK": "GBR", "TR": "TUR",
}

# Ordered 5-year age brackets for pyramids (0-4 up to 85+ where available, with 80+ summary)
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

# World Bank WDI 5-year male/female cohort population series (persons)
WDI_COHORT_SERIES: dict[str, tuple[str, str]] = {
    "SP.POP.0004.MA.5Y": ("M", "Y_LT5"),
    "SP.POP.0004.FE.5Y": ("F", "Y_LT5"),
    "SP.POP.0509.MA.5Y": ("M", "Y5-9"),
    "SP.POP.0509.FE.5Y": ("F", "Y5-9"),
    "SP.POP.1014.MA.5Y": ("M", "Y10-14"),
    "SP.POP.1014.FE.5Y": ("F", "Y10-14"),
    "SP.POP.1519.MA.5Y": ("M", "Y15-19"),
    "SP.POP.1519.FE.5Y": ("F", "Y15-19"),
    "SP.POP.2024.MA.5Y": ("M", "Y20-24"),
    "SP.POP.2024.FE.5Y": ("F", "Y20-24"),
    "SP.POP.2529.MA.5Y": ("M", "Y25-29"),
    "SP.POP.2529.FE.5Y": ("F", "Y25-29"),
    "SP.POP.3034.MA.5Y": ("M", "Y30-34"),
    "SP.POP.3034.FE.5Y": ("F", "Y30-34"),
    "SP.POP.3539.MA.5Y": ("M", "Y35-39"),
    "SP.POP.3539.FE.5Y": ("F", "Y35-39"),
    "SP.POP.4044.MA.5Y": ("M", "Y40-44"),
    "SP.POP.4044.FE.5Y": ("F", "Y40-44"),
    "SP.POP.4549.MA.5Y": ("M", "Y45-49"),
    "SP.POP.4549.FE.5Y": ("F", "Y45-49"),
    "SP.POP.5054.MA.5Y": ("M", "Y50-54"),
    "SP.POP.5054.FE.5Y": ("F", "Y50-54"),
    "SP.POP.5559.MA.5Y": ("M", "Y55-59"),
    "SP.POP.5559.FE.5Y": ("F", "Y55-59"),
    "SP.POP.6064.MA.5Y": ("M", "Y60-64"),
    "SP.POP.6064.FE.5Y": ("F", "Y60-64"),
    "SP.POP.6569.MA.5Y": ("M", "Y65-69"),
    "SP.POP.6569.FE.5Y": ("F", "Y65-69"),
    "SP.POP.7074.MA.5Y": ("M", "Y70-74"),
    "SP.POP.7074.FE.5Y": ("F", "Y70-74"),
    "SP.POP.7579.MA.5Y": ("M", "Y75-79"),
    "SP.POP.7579.FE.5Y": ("F", "Y75-79"),
    "SP.POP.80UP.MA.5Y": ("M", "Y80_MAX"),
    "SP.POP.80UP.FE.5Y": ("F", "Y80_MAX"),
}

CODEBOOK_ENTRIES: list[tuple[str, str, str, str, str]] = [
    ("iso3", "ISO 3166-1 alpha-3", "ISO3", "Country identifier code", "Code"),
    ("country_name", "World Bank Economy Metadata", "wb.economy.list()", "Official country or economy name", "String"),
    ("bloc_group", "Marco Crapanzano Classification", "EU_27 / OECD_38 / Global", "Institutional membership grouping", "Category"),
    ("is_eu27", "European Union", "EU-27", "Boolean indicator for EU-27 member state", "Boolean"),
    ("is_oecd", "OECD", "OECD-38", "Boolean indicator for OECD member state", "Boolean"),
    ("year", "Panel Time Index", "TIME_PERIOD / time", "Calendar observation year", "Year"),
    ("sex_code", "Demographic Dimension", "M / F", "Sex code (M = Male, F = Female)", "Code"),
    ("sex_label", "Harmonized Label", "Male / Female", "Human-readable sex label", "String"),
    ("age_code", "Demographic Dimension", "age / WDI 5Y", "Age bracket code (Y_LT5 through Y85_MAX or Y80_MAX)", "Code"),
    ("age_label", "Harmonized Age Band", "0-4 ... 85+", "Display label for age bracket", "String"),
    ("age_order", "Ordinal Cohort Index", "1..18", "Bottom-to-top cohort ordering index for pyramid plots", "Integer"),
    ("pop_count", "Eurostat / World Bank WDI", "demo_pjan / SP.POP.*.5Y", "Cohort population headcount by country, year, sex, and age", "Persons"),
    ("total_pop_country_year", "Derived", "sum(pop_count)", "Total country population across harmonized age bands and sexes", "Persons"),
    ("pop_share_pct", "Derived", "(pop_count / total_pop_country_year) * 100", "Cohort share of total country population", "Percent (%)"),
    ("pyramid_share_pct", "Derived (Pyramid Axis)", "-pop_share_pct (M), +pop_share_pct (F)", "Signed share for left/right demographic pyramid plotting", "Percent (%)"),
    ("share_65plus_pct", "Derived", "pop_65plus / total_pop_country_year * 100", "Share of population aged 65 and older", "Percent (%)"),
    ("share_80plus_pct", "Derived", "pop_80plus / total_pop_country_year * 100", "Share of population aged 80 and older (oldest-old)", "Percent (%)"),
    ("old_age_dependency_ratio", "Derived", "(pop_65plus / pop_15_64) * 100", "Ratio of population 65+ to working-age population 15-64", "Percent (%)"),
    ("female_to_male_ratio_65plus", "Derived", "female_65plus / male_65plus", "Female-to-male ratio among population aged 65+", "Ratio"),
    ("source_dataset", "Provenance Tag", "Eurostat / WB WDI", "Primary source dataset supplying the observation", "String"),
    ("retrieved_utc", "Pipeline Audit Metadata", "ISO-8601 UTC", "Timestamp when raw data were retrieved", "Timestamp"),
]


def _resolve_column(df: pd.DataFrame, candidates: list[str]) -> str:
    """Resolve column names case-insensitively."""
    lower_map = {col.lower(): col for col in df.columns}
    for cand in candidates:
        if cand.lower() in lower_map:
            return lower_map[cand.lower()]
    raise KeyError(f"None of {candidates} found in columns: {list(df.columns)}")


def fetch_eurostat_nations_raw() -> pd.DataFrame:
    """Fetch Eurostat demo_pjan and normalize to tidy long format for mapped countries."""
    if not HAS_EUROSTAT:
        print("Info: 'eurostat' not installed in .venv; skipping Eurostat national pull.")
        return pd.DataFrame(columns=["iso3", "year", "sex_code", "age_code", "pop_count", "source_dataset"])

    try:
        print(f"Fetching Eurostat dataset '{EUROSTAT_DATASET}' for national pyramids...")
        raw_df = eurostat.get_data_df(EUROSTAT_DATASET, flags=False)
        if raw_df is None or raw_df.empty:
            return pd.DataFrame(columns=["iso3", "year", "sex_code", "age_code", "pop_count", "source_dataset"])

        raw_path = DIR_RAW / f"{EUROSTAT_DATASET}_nations_raw.csv"
        raw_df.to_csv(raw_path, index=False)

        geo_col = _resolve_column(raw_df, ["geo\\TIME_PERIOD", "geo"])
        sex_col = _resolve_column(raw_df, ["sex"])
        age_col = _resolve_column(raw_df, ["age"])

        filtered = raw_df.copy()
        unit_cols = [c for c in filtered.columns if c.lower() == "unit"]
        if unit_cols and "NR" in set(filtered[unit_cols[0]].dropna().astype(str)):
            filtered = filtered[filtered[unit_cols[0]].astype(str) == "NR"]

        filtered["iso3"] = filtered[geo_col].astype(str).str.strip().map(ISO2_TO_ISO3)
        filtered = filtered[
            filtered["iso3"].isin(STUDY_NATIONS)
            & filtered[sex_col].astype(str).isin(["M", "F"])
            & filtered[age_col].astype(str).isin(AGE_BAND_ORDER)
        ].copy()

        year_cols = [c for c in filtered.columns if str(c).strip().isdigit()]
        long_df = filtered.melt(
            id_vars=["iso3", sex_col, age_col],
            value_vars=year_cols,
            var_name="year",
            value_name="pop_count",
        )
        long_df["sex_code"] = long_df[sex_col].astype(str).str.strip()
        long_df["age_code"] = long_df[age_col].astype(str).str.strip()
        long_df["year"] = pd.to_numeric(long_df["year"], errors="coerce").astype("Int64")
        long_df["pop_count"] = pd.to_numeric(long_df["pop_count"], errors="coerce")
        long_df = long_df.dropna(subset=["iso3", "sex_code", "age_code", "year"]).copy()
        long_df["year"] = long_df["year"].astype(int)
        long_df["source_dataset"] = f"Eurostat:{EUROSTAT_DATASET}"

        return long_df.groupby(
            ["iso3", "year", "sex_code", "age_code", "source_dataset"], as_index=False
        )["pop_count"].mean()
    except Exception as exc:
        print(f"Warning: Eurostat national pull failed ({exc}).")
        return pd.DataFrame(columns=["iso3", "year", "sex_code", "age_code", "pop_count", "source_dataset"])


def fetch_wdi_nations_raw(countries: list[str]) -> pd.DataFrame:
    """Fetch World Bank WDI 5-year male/female cohort population counts via wbgapi."""
    if not HAS_WBGAPI:
        print("Info: 'wbgapi' not installed in .venv; skipping World Bank cohort pull.")
        return pd.DataFrame(columns=["iso3", "year", "sex_code", "age_code", "pop_count", "source_dataset"])

    try:
        print(f"Fetching {len(WDI_COHORT_SERIES)} World Bank WDI age-sex indicators for {len(countries)} nations...")
        df_raw = wb.data.DataFrame(
            list(WDI_COHORT_SERIES.keys()),
            economy=countries,
            time=range(2000, 2026),
            labels=False,
            numericTimeKeys=True,
        ).reset_index()

        raw_path = DIR_RAW / "wb_nations_pyramid_cohorts_raw.csv"
        df_raw.to_csv(raw_path, index=False)

        melted = df_raw.melt(
            id_vars=["economy", "series"], var_name="year", value_name="pop_count"
        )
        melted["sex_code"] = melted["series"].map(lambda s: WDI_COHORT_SERIES[s][0])
        melted["age_code"] = melted["series"].map(lambda s: WDI_COHORT_SERIES[s][1])
        melted["iso3"] = melted["economy"].astype(str).str.strip()
        melted["year"] = pd.to_numeric(melted["year"], errors="coerce").astype("Int64")
        melted["pop_count"] = pd.to_numeric(melted["pop_count"], errors="coerce")
        melted = melted.dropna(subset=["iso3", "sex_code", "age_code", "year"]).copy()
        melted["year"] = melted["year"].astype(int)
        melted["source_dataset"] = "WorldBank:WDI"

        return melted.groupby(
            ["iso3", "year", "sex_code", "age_code", "source_dataset"], as_index=False
        )["pop_count"].mean()
    except Exception as exc:
        print(f"Warning: World Bank WDI cohort fetch failed ({exc}).")
        return pd.DataFrame(columns=["iso3", "year", "sex_code", "age_code", "pop_count", "source_dataset"])


def build_nations_pyramid_panel(eu_df: pd.DataFrame, wb_df: pd.DataFrame) -> pd.DataFrame:
    """Combine Eurostat (primary for European/OECD reporting units) and WDI cohort data."""
    if eu_df.empty and wb_df.empty:
        raise RuntimeError("No national demographic pyramid data retrieved from Eurostat or World Bank.")

    # Prefer Eurostat when available for a given (iso3, year), filling remaining nations/years with WDI
    if not eu_df.empty and not wb_df.empty:
        eu_keys = set(zip(eu_df["iso3"], eu_df["year"]))
        wb_filtered = wb_df[
            ~wb_df.apply(lambda r: (r["iso3"], r["year"]) in eu_keys, axis=1)
        ].copy()
        combined = pd.concat([eu_df, wb_filtered], ignore_index=True)
    elif not eu_df.empty:
        combined = eu_df.copy()
    else:
        combined = wb_df.copy()

    country_names: dict[str, str] = {}
    if HAS_WBGAPI:
        try:
            country_names = {e["id"]: e["value"] for e in wb.economy.list()}
        except Exception:
            country_names = {}

    combined["country_name"] = combined["iso3"].map(lambda c: country_names.get(c, c))
    combined["is_eu27"] = combined["iso3"].isin(EU_27)
    combined["is_oecd"] = combined["iso3"].isin(OECD_38)
    combined["bloc_group"] = np.select(
        [
            combined["is_eu27"] & combined["is_oecd"],
            combined["is_eu27"],
            combined["is_oecd"],
        ],
        ["EU & OECD", "EU Only (Non-OECD)", "OECD Only (Non-EU)"],
        default="Global Comparator",
    )
    combined["sex_label"] = np.where(combined["sex_code"] == "M", "Male", "Female")

    # Map age_label and age_order supporting both Y85_MAX (Eurostat) and Y80_MAX (WDI)
    label_lookup = dict(AGE_BAND_LABELS)
    label_lookup["Y80_MAX"] = "80+"
    order_lookup = {code: idx + 1 for idx, code in enumerate(AGE_BAND_ORDER)}
    order_lookup["Y80_MAX"] = len(AGE_BAND_ORDER)

    combined["age_label"] = combined["age_code"].map(label_lookup)
    combined["age_order"] = combined["age_code"].map(order_lookup).fillna(99).astype(int)

    totals = (
        combined.groupby(["iso3", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "total_pop_country_year"})
    )
    panel = combined.merge(totals, on=["iso3", "year"], how="left")
    panel["pop_share_pct"] = np.where(
        panel["total_pop_country_year"] > 0,
        (panel["pop_count"] / panel["total_pop_country_year"]) * 100.0,
        np.nan,
    )
    panel["pyramid_share_pct"] = np.where(
        panel["sex_code"] == "M",
        -panel["pop_share_pct"],
        panel["pop_share_pct"],
    )

    oldest_set = OLDEST_OLD_CODES | {"Y80_MAX"}
    old_set = OLD_AGE_CODES | {"Y80_MAX"}

    pop_65 = (
        panel[panel["age_code"].isin(old_set)]
        .groupby(["iso3", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_65plus"})
    )
    pop_80 = (
        panel[panel["age_code"].isin(oldest_set)]
        .groupby(["iso3", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_80plus"})
    )
    pop_15_64 = (
        panel[panel["age_code"].isin(WORKING_AGE_CODES)]
        .groupby(["iso3", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "pop_15_64"})
    )
    m_65 = (
        panel[(panel["age_code"].isin(old_set)) & (panel["sex_code"] == "M")]
        .groupby(["iso3", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "male_65plus"})
    )
    f_65 = (
        panel[(panel["age_code"].isin(old_set)) & (panel["sex_code"] == "F")]
        .groupby(["iso3", "year"], as_index=False)["pop_count"]
        .sum(min_count=1)
        .rename(columns={"pop_count": "female_65plus"})
    )

    metrics = panel[["iso3", "year"]].drop_duplicates().copy()
    for part in (pop_65, pop_80, pop_15_64, m_65, f_65, totals):
        metrics = metrics.merge(part, on=["iso3", "year"], how="left")

    metrics["share_65plus_pct"] = np.where(
        metrics["total_pop_country_year"] > 0,
        (metrics["pop_65plus"] / metrics["total_pop_country_year"]) * 100.0,
        np.nan,
    )
    metrics["share_80plus_pct"] = np.where(
        metrics["total_pop_country_year"] > 0,
        (metrics["pop_80plus"] / metrics["total_pop_country_year"]) * 100.0,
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
        "iso3",
        "year",
        "share_65plus_pct",
        "share_80plus_pct",
        "old_age_dependency_ratio",
        "female_to_male_ratio_65plus",
    ]
    panel = panel.merge(metrics[metric_cols], on=["iso3", "year"], how="left")
    panel["retrieved_utc"] = RETRIEVAL_TIMESTAMP

    ordered_cols = [
        "iso3",
        "country_name",
        "bloc_group",
        "is_eu27",
        "is_oecd",
        "year",
        "sex_code",
        "sex_label",
        "age_code",
        "age_label",
        "age_order",
        "pop_count",
        "total_pop_country_year",
        "pop_share_pct",
        "pyramid_share_pct",
        "share_65plus_pct",
        "share_80plus_pct",
        "old_age_dependency_ratio",
        "female_to_male_ratio_65plus",
        "source_dataset",
        "retrieved_utc",
    ]
    panel = panel[ordered_cols].sort_values(
        ["year", "iso3", "age_order", "sex_code"]
    ).reset_index(drop=True)
    return panel


def export_codebooks_and_latest_snapshot(panel: pd.DataFrame) -> None:
    """Export CSV/Markdown codebooks and latest available year snapshot per country."""
    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"],
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(panel.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch1_nations_pyramids_codebook.csv", index=False)

    yr_min = int(panel["year"].min()) if not panel.empty else 0
    yr_max = int(panel["year"].max()) if not panel.empty else 0

    md_lines = [
        "# Chapter 1.1 (Study Nations Pyramids) Variable & Provenance Codebook",
        "",
        "- **Dataset:** `02_data_processed/ch1_demographics/ch1_nations_pyramid_panel.csv`",
        "- **Ingestion Script:** `05_scripts/ch1_demographics/ch1_nations_pyramids_ingestion.py`",
        f"- **Retrieval Timestamp (UTC):** `{RETRIEVAL_TIMESTAMP}`",
        f"- **Coverage:** Study nations (`{yr_min}–{yr_max}`)",
        "",
        "| Variable Name | Institution / Database | Indicator Code | Description | Unit |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for _, row in cb_df.iterrows():
        md_lines.append(
            f"| `{row['variable_name']}` | {row['institution_database']} | "
            f"`{row['indicator_code']}` | {row['description']} | {row['unit']} |"
        )
    (DIR_WRANGLE / "ch1_nations_pyramids_codebook.md").write_text(
        "\n".join(md_lines) + "\n", encoding="utf-8"
    )

    latest_yr = int(panel["year"].max())
    latest_df = panel[panel["year"] == latest_yr].copy()
    latest_df.to_csv(DIR_OUTPUTS / "ch1_nations_pyramid_latest.csv", index=False)


def main() -> None:
    eu_long = fetch_eurostat_nations_raw()
    wb_long = fetch_wdi_nations_raw(STUDY_NATIONS)
    panel = build_nations_pyramid_panel(eu_long, wb_long)
    out_path = DIR_WRANGLE / "ch1_nations_pyramid_panel.csv"
    panel.to_csv(out_path, index=False)
    export_codebooks_and_latest_snapshot(panel)
    print(f"Saved {len(panel):,} rows to {out_path}")


if __name__ == "__main__":
    main()