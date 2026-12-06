"""
Chapter 2: Ageing Population in Italy – A Micro Perspective (20 Italian Regions / NUTS-2)
Script: 05_Scripts/ch2_italy_regional/01_ch2_italy_regional_ingestion_1.0.0.py
Author: Marco Crapanzano
Purpose: Multi-source regional data ingestion, harmonization across Italy's 20 regions
         (NUTS-2 / ISTAT codes 01–20, 2002–2024), row-level institutional provenance
         tracking, and machine-readable codebook generation.
         All visualization is delegated to R (`03_Models/ch2_italy_regional/`).
"""

from datetime import datetime, timezone
from pathlib import Path
import requests
import numpy as np
import pandas as pd

try:
    import eurostat
    HAS_EUROSTAT = True
except ImportError:
    HAS_EUROSTAT = False

# -------------------------------------------------------------------------
# 1. ISOLATED CHAPTER 2 DIRECTORY SETUP
# -------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_RAW = BASE_DIR / "01_Data" / "ch2_italy_regional"
DIR_WRANGLE = BASE_DIR / "02_Data_Wrangle" / "ch2_italy_regional"
DIR_OUTPUTS = BASE_DIR / "04_Outputs" / "ch2_italy_regional"

for d in [DIR_RAW, DIR_WRANGLE, DIR_OUTPUTS]:
    d.mkdir(parents=True, exist_ok=True)

RETRIEVAL_TIMESTAMP = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
START_YEAR = 2002
END_YEAR = 2024

# -------------------------------------------------------------------------
# 2. MASTER REGISTRY OF ITALY'S 20 REGIONS (NUTS-2 & ISTAT CODES)
#    Note: Trentino-Alto Adige (ITH1 + ITH2) is harmonized to ISTAT Region 04
# -------------------------------------------------------------------------
ITALY_REGIONS = [
    ("01", "ITC1", "Piemonte", "North-West", False),
    ("02", "ITC2", "Valle d'Aosta", "North-West", False),
    ("03", "ITC4", "Lombardia", "North-West", False),
    ("04", "ITH1_ITH2", "Trentino-Alto Adige", "North-East", False),
    ("05", "ITH3", "Veneto", "North-East", False),
    ("06", "ITH4", "Friuli-Venezia Giulia", "North-East", False),
    ("07", "ITC3", "Liguria", "North-West", False),
    ("08", "ITH5", "Emilia-Romagna", "North-East", False),
    ("09", "ITI1", "Toscana", "Center", False),
    ("10", "ITI2", "Umbria", "Center", False),
    ("11", "ITI3", "Marche", "Center", False),
    ("12", "ITI4", "Lazio", "Center", False),
    ("13", "ITF1", "Abruzzo", "South & Islands", True),
    ("14", "ITF2", "Molise", "South & Islands", True),
    ("15", "ITF3", "Campania", "South & Islands", True),
    ("16", "ITF4", "Puglia", "South & Islands", True),
    ("17", "ITF5", "Basilicata", "South & Islands", True),
    ("18", "ITF6", "Calabria", "South & Islands", True),
    ("19", "ITG1", "Sicilia", "South & Islands", True),
    ("20", "ITG2", "Sardegna", "South & Islands", True),
]

REGION_META_DF = pd.DataFrame(
    ITALY_REGIONS,
    columns=["istat_code", "nuts2_code", "region_name", "macro_area", "is_mezzogiorno"]
)

NUTS2_TO_ISTAT = {
    "ITC1": "01", "ITC2": "02", "ITC4": "03",
    "ITH1": "04", "ITH2": "04", "ITH1_ITH2": "04",
    "ITH3": "05", "ITH4": "06", "ITC3": "07", "ITH5": "08",
    "ITI1": "09", "ITI2": "10", "ITI3": "11", "ITI4": "12",
    "ITF1": "13", "ITF2": "14", "ITF3": "15", "ITF4": "16",
    "ITF5": "17", "ITF6": "18", "ITG1": "19", "ITG2": "20"
}

CODEBOOK_ENTRIES = [
    ("istat_code", "ISTAT Territorial Classification", "COD_REG (01–20)", "Official 2-digit ISTAT regional code", "Identifier"),
    ("nuts2_code", "Eurostat NUTS-2 Classification", "NUTS 2021 (IT*)", "European NUTS-2 territorial code (Trentino-Alto Adige merged)", "Identifier"),
    ("region_name", "ISTAT / Marco Crapanzano Registry", "REGIONE", "Official Italian region name", "String"),
    ("macro_area", "ISTAT Geographical Riparizione", "RIPARTIZIONE", "Macro-area (North-West, North-East, Center, South & Islands)", "Category"),
    ("is_mezzogiorno", "Marco Crapanzano Classification", "Mezzogiorno Dummy", "Boolean indicator for Southern & Insular Italy (Regions 13–20)", "Boolean"),
    ("year", "Panel Time Index", "2002–2024", "Calendar observation year", "Year"),
    ("old_age_index", "Eurostat Regional / ISTAT Demo", "demo_r_pjanind2 (OLDDEP / PC_Y65_MAX)", "Population aged 65+ per 100 persons aged 0–14 (Indice di vecchiaia)", "Ratio (per 100)"),
    ("old_age_dependency_pct", "Eurostat Regional / ISTAT Demo", "demo_r_pjanind2 (DEPRATIO3)", "Population aged 65+ as % of working-age population 15–64", "Percent (%)"),
    ("pop_65plus_share_pct", "Eurostat Regional / ISTAT Demo", "demo_r_pjanind2 (PC_Y65_MAX)", "Share of regional population aged 65 and over", "Percent (%)"),
    ("median_age_years", "Eurostat Regional / ISTAT Demo", "demo_r_pjanind2 (MEDAGEPOP)", "Median age of regional population", "Years"),
    ("life_expectancy_birth", "Eurostat Regional / ISTAT Demo", "demo_r_mlifexp (YR, T, Y_LT1)", "Regional life expectancy at birth, both sexes", "Years"),
    ("emp_rate_55_64_pct", "Eurostat Regional LFS / ISTAT", "lfst_r_lfe2emprt (Y55-64, T)", "Employment rate of older workers aged 55–64", "Percent (%)"),
    ("emp_rate_20_64_pct", "Eurostat Regional LFS / ISTAT", "lfst_r_lfe2emprt (Y20-64, T)", "Headline regional employment rate aged 20–64", "Percent (%)"),
    ("regional_gdp_pc_pps", "Eurostat Regional Accounts / ISTAT", "nama_10r_2gdp (PPS_EU27_2020_HAB)", "Regional GDP per capita in Purchasing Power Standards", "PPS per inhabitant"),
    ("hospital_beds_per_100k", "Eurostat Health Regional / Min. Salute", "hlth_rs_bdsrg (P_HTHAB)", "Available hospital beds per 100,000 inhabitants", "Per 100,000 pop."),
    ("old_age_index_change", "Derived (ISTAT / Eurostat Regional)", "diff(old_age_index)", "Annual change in regional Old-Age Index", "Index points"),
    ("older_worker_emp_gap_pct", "Derived (Eurostat Regional LFS)", "emp_rate_20_64_pct - emp_rate_55_64_pct", "Employment rate gap between core working age (20–64) and older cohort (55–64)", "Percentage points"),
]


def _extract_eurostat_nuts2_series(dataset_code: str, filters: dict, value_col: str, start_yr: int, end_yr: int) -> pd.DataFrame:
    """Generic helper to fetch, filter, and map Eurostat NUTS-2 Italian series to ISTAT 20 regions."""
    if not HAS_EUROSTAT:
        return pd.DataFrame(columns=["istat_code", "year", value_col])

    try:
        df = eurostat.get_data_df(dataset_code, flags=False)
        if df is None or df.empty:
            return pd.DataFrame(columns=["istat_code", "year", value_col])

        geo_col = [c for c in df.columns if "geo" in c.lower()][0]
        df = df[df[geo_col].astype(str).str.startswith("IT")].copy()

        for col, val in filters.items():
            if col in df.columns:
                df = df[df[col] == val]

        year_cols = [c for c in df.columns if str(c).isdigit() and start_yr <= int(c) <= end_yr]
        df_long = df.melt(id_vars=[geo_col], value_vars=year_cols, var_name="year", value_name=value_col)
        df_long["istat_code"] = df_long[geo_col].map(NUTS2_TO_ISTAT)
        df_long["year"] = df_long["year"].astype(int)
        df_long[value_col] = pd.to_numeric(df_long[value_col], errors="coerce")

        # Mean aggregation handles Trentino-Alto Adige (Bolzano ITH1 + Trento ITH2 -> ISTAT 04)
        clean_df = (
            df_long.dropna(subset=["istat_code", value_col])[["istat_code", "year", value_col]]
            .groupby(["istat_code", "year"], as_index=False)[value_col]
            .mean()
        )
        return clean_df
    except Exception as exc:
        print(f"Warning: Eurostat NUTS-2 fetch failed for {dataset_code} ({value_col}): {exc}")
        return pd.DataFrame(columns=["istat_code", "year", value_col])


def fetch_italy_regional_panel(start_yr: int, end_yr: int) -> pd.DataFrame:
    print("Fetching Italy NUTS-2 / Regional Demographic, Labor, Economic & Health series...")

    # 1. Demographic Structure & Old-Age Indicators (Eurostat/ISTAT demo_r_pjanind2)
    df_p65 = _extract_eurostat_nuts2_series("demo_r_pjanind2", {"indic_de": "PC_Y65_MAX", "sex": "T"}, "pop_65plus_share_pct", start_yr, end_yr)
    df_p0_14 = _extract_eurostat_nuts2_series("demo_r_pjanind2", {"indic_de": "PC_Y0_14", "sex": "T"}, "pop_0_14_share_pct", start_yr, end_yr)
    df_dep_old = _extract_eurostat_nuts2_series("demo_r_pjanind2", {"indic_de": "DEPRATIO3", "sex": "T"}, "old_age_dependency_pct", start_yr, end_yr)
    df_med_age = _extract_eurostat_nuts2_series("demo_r_pjanind2", {"indic_de": "MEDAGEPOP", "sex": "T"}, "median_age_years", start_yr, end_yr)

    # 2. Regional Life Expectancy at Birth (Eurostat/ISTAT demo_r_mlifexp)
    df_le = _extract_eurostat_nuts2_series("demo_r_mlifexp", {"sex": "T", "age": "Y_LT1", "unit": "YR"}, "life_expectancy_birth", start_yr, end_yr)

    # 3. Regional Older-Worker Employment Rates (Eurostat/ISTAT LFS lfst_r_lfe2emprt)
    df_emp_55_64 = _extract_eurostat_nuts2_series("lfst_r_lfe2emprt", {"sex": "T", "age": "Y55-64", "unit": "PC"}, "emp_rate_55_64_pct", start_yr, end_yr)
    df_emp_20_64 = _extract_eurostat_nuts2_series("lfst_r_lfe2emprt", {"sex": "T", "age": "Y20-64", "unit": "PC"}, "emp_rate_20_64_pct", start_yr, end_yr)

    # 4. Regional GDP per Capita PPS (Eurostat/ISTAT nama_10r_2gdp)
    df_gdp = _extract_eurostat_nuts2_series("nama_10r_2gdp", {"unit": "PPS_EU27_2020_HAB"}, "regional_gdp_pc_pps", start_yr, end_yr)

    # 5. Regional Hospital Bed Capacity (Eurostat/Ministry of Health hlth_rs_bdsrg)
    df_beds = _extract_eurostat_nuts2_series("hlth_rs_bdsrg", {"unit": "P_HTHAB", "facility": "HBEDT"}, "hospital_beds_per_100k", start_yr, end_yr)

    # Build balanced 20 regions x years scaffold
    years_df = pd.DataFrame({"year": range(start_yr, end_yr + 1)})
    scaffold = REGION_META_DF.assign(key=1).merge(years_df.assign(key=1), on="key").drop(columns=["key"])

    for sub in [df_p65, df_p0_14, df_dep_old, df_med_age, df_le, df_emp_55_64, df_emp_20_64, df_gdp, df_beds]:
        if not sub.empty:
            scaffold = pd.merge(scaffold, sub, on=["istat_code", "year"], how="left")

    # Compute exact ISTAT Indice di Vecchiaia (Pop 65+ / Pop 0-14 * 100)
    if "pop_65plus_share_pct" in scaffold.columns and "pop_0_14_share_pct" in scaffold.columns:
        scaffold["old_age_index"] = (scaffold["pop_65plus_share_pct"] / scaffold["pop_0_14_share_pct"]) * 100.0
        scaffold = scaffold.drop(columns=["pop_0_14_share_pct"])

    # Derived regional dynamics
    scaffold = scaffold.sort_values(["istat_code", "year"]).reset_index(drop=True)
    if "old_age_index" in scaffold.columns:
        scaffold["old_age_index_change"] = scaffold.groupby("istat_code")["old_age_index"].diff()
    if "emp_rate_20_64_pct" in scaffold.columns and "emp_rate_55_64_pct" in scaffold.columns:
        scaffold["older_worker_emp_gap_pct"] = scaffold["emp_rate_20_64_pct"] - scaffold["emp_rate_55_64_pct"]

    return scaffold


def export_ch2_codebook_and_summaries(df: pd.DataFrame):
    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"]
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(df.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch2_italy_regional_codebook.csv", index=False)

    md_lines = [
        "# Chapter 2 Italy Regional Panel Variable & Source Provenance Codebook",
        "",
        "- **Dataset:** `02_Data_Wrangle/ch2_italy_regional/ch2_italy_regional_panel.csv`",
        "- **Generator Script:** `05_Scripts/ch2_italy_regional/01_ch2_italy_regional_ingestion_1.0.0.py`",
        f"- **Retrieval Timestamp (UTC):** `{RETRIEVAL_TIMESTAMP}`",
        "- **Coverage:** 20 Italian Regions (`ISTAT 01–20` / `NUTS-2`), 2002–2024",
        "",
        "| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |",
        "| :--- | :--- | :--- | :--- | :--- |"
    ]
    for _, r in cb_df.iterrows():
        md_lines.append(
            f"| `{r['variable_name']}` | {r['institution_database']} | `{r['indicator_code']}` | {r['description']} | {r['unit']} |"
        )
    (DIR_WRANGLE / "ch2_italy_regional_codebook.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    # Cross-section (latest available 2021–2024) & Macro-Area time trends
    latest_reg = (
        df[df["year"].between(2021, 2024)]
        .sort_values("year")
        .groupby("istat_code", as_index=False)
        .last()
    )
    latest_reg.to_csv(DIR_OUTPUTS / "ch2_italy_regional_cross_section_latest.csv", index=False)

    macro_trends = df.groupby(["macro_area", "year"], as_index=False).mean(numeric_only=True)
    macro_trends.to_csv(DIR_OUTPUTS / "ch2_italy_macro_area_time_trends.csv", index=False)


if __name__ == "__main__":
    panel_df = fetch_italy_regional_panel(START_YEAR, END_YEAR)
    panel_df.to_csv(DIR_RAW / "italy_nuts2_istat_raw.csv", index=False)
    panel_df.to_csv(DIR_WRANGLE / "ch2_italy_regional_panel.csv", index=False)

    export_ch2_codebook_and_summaries(panel_df)
    print(f"Chapter 2 regional ingestion complete. Saved {len(panel_df)} rows across 20 regions to: {DIR_WRANGLE}")