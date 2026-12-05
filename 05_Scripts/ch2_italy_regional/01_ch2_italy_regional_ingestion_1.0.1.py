"""
Chapter 2 & Chapter 4 Bridge: Italy Regional Micro-Perspective & Workforce Ageing
Script: 05_Scripts/ch2_italy_regional/01_ch2_italy_regional_ingestion_1.0.1.py
Author: Marco Crapanzano
Purpose: Multi-source regional data ingestion across Italy's 20 regions (2002–2024)
         with deep workforce-ageing granularity: cohort-specific active labor force
         headcounts (15–24, 25–54, 55–64, 65+), Workforce Replacement Ratio, Mature
         Workforce Share (55+), gender-disaggregated older-worker employment (55–64
         & 65+), regional adult lifelong learning (trng_lfse_04), and healthcare/GDP
         controls. All visualization is delegated to R (`03_Models/ch2_italy_regional/`).
"""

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
_EUROSTAT_CACHE: dict[str, pd.DataFrame] = {}

# -------------------------------------------------------------------------
# 2. MASTER REGISTRY OF ITALY'S 20 REGIONS (NUTS-2 & ISTAT CODES)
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
    ("macro_area", "ISTAT Geographical Ripartizione", "RIPARTIZIONE", "Macro-area (North-West, North-East, Center, South & Islands)", "Category"),
    ("is_mezzogiorno", "Marco Crapanzano Classification", "Mezzogiorno Dummy", "Boolean indicator for Southern & Insular Italy (Regions 13–20)", "Boolean"),
    ("year", "Panel Time Index", "2002–2024", "Calendar observation year", "Year"),
    ("old_age_index", "Eurostat Regional / ISTAT Demo", "demo_r_pjanind2 (PC_Y65_MAX / PC_Y0_14)", "Population aged 65+ per 100 persons aged 0–14 (Indice di vecchiaia)", "Ratio (per 100)"),
    ("old_age_dependency_pct", "Eurostat Regional / ISTAT Demo", "demo_r_pjanind2 (DEPRATIO3)", "Population aged 65+ as % of working-age population 15–64", "Percent (%)"),
    ("pop_65plus_share_pct", "Eurostat Regional / ISTAT Demo", "demo_r_pjanind2 (PC_Y65_MAX)", "Share of regional population aged 65 and over", "Percent (%)"),
    ("median_age_years", "Eurostat Regional / ISTAT Demo", "demo_r_pjanind2 (MEDAGEPOP)", "Median age of regional population", "Years"),
    ("life_expectancy_birth", "Eurostat Regional / ISTAT Demo", "demo_r_mlifexp (YR, T, Y_LT1)", "Regional life expectancy at birth, both sexes", "Years"),
    ("lf_15_24_ths", "Eurostat Regional LFS / ISTAT", "lfst_r_lfp2act (Y15-24, T, THS_PER)", "Active labor force aged 15–24 (youth entry cohort)", "Thousand persons"),
    ("lf_25_54_ths", "Derived (Eurostat Regional LFS / ISTAT)", "sum(lfst_r_lfp2act Y25-34, Y35-44, Y45-54; T, THS_PER)", "Active labor force aged 25–54 (prime-age cohort)", "Thousand persons"),
    ("lf_55_64_ths", "Eurostat Regional LFS / ISTAT", "lfst_r_lfp2act (Y55-64, T, THS_PER)", "Active labor force aged 55–64 (pre-retirement cohort)", "Thousand persons"),
    ("lf_65plus_ths", "Eurostat Regional LFS / ISTAT", "lfst_r_lfp2act (Y_GE65, T, THS_PER)", "Active labor force aged 65+ (post-retirement active cohort)", "Thousand persons"),
    ("lf_total_15plus_ths", "Derived (Eurostat Regional LFS / ISTAT)", "sum(lf_15_24_ths:lf_65plus_ths)", "Total active labor force aged 15+ summed across disjoint cohorts", "Thousand persons"),
    ("mature_workforce_share_55plus_pct", "Derived (Eurostat Regional LFS / ISTAT)", "((lf_55_64_ths + lf_65plus_ths) / lf_total_15plus_ths) * 100", "Share of total regional labor force aged 55 and older", "Percent (%)"),
    ("workforce_replacement_ratio", "Derived (Eurostat Regional LFS / ISTAT)", "(lf_15_24_ths / lf_55_64_ths) * 100", "Youth labor-force entrants (15–24) per 100 pre-retirement workers (55–64)", "Ratio (per 100)"),
    ("act_rate_55_64_pct", "Eurostat Regional LFS / ISTAT", "lfst_r_lfp2actrt (Y55-64, T, PC)", "Labor force participation (activity) rate aged 55–64", "Percent (%)"),
    ("act_rate_65plus_pct", "Eurostat Regional LFS / ISTAT", "lfst_r_lfp2actrt (Y_GE65, T, PC)", "Labor force participation (activity) rate aged 65+", "Percent (%)"),
    ("emp_rate_55_64_pct", "Eurostat Regional LFS / ISTAT", "lfst_r_lfe2emprt (Y55-64, T, PC)", "Employment rate of older workers aged 55–64, total", "Percent (%)"),
    ("emp_rate_55_64_male_pct", "Eurostat Regional LFS / ISTAT", "lfst_r_lfe2emprt (Y55-64, M, PC)", "Employment rate of older male workers aged 55–64", "Percent (%)"),
    ("emp_rate_55_64_female_pct", "Eurostat Regional LFS / ISTAT", "lfst_r_lfe2emprt (Y55-64, F, PC)", "Employment rate of older female workers aged 55–64", "Percent (%)"),
    ("emp_rate_65plus_pct", "Eurostat Regional LFS / ISTAT", "lfst_r_lfe2emprt (Y_GE65, T, PC)", "Employment rate of seniors aged 65 and older", "Percent (%)"),
    ("emp_rate_20_64_pct", "Eurostat Regional LFS / ISTAT", "lfst_r_lfe2emprt (Y20-64, T, PC)", "Headline regional employment rate aged 20–64", "Percent (%)"),
    ("older_worker_gender_gap_pct", "Derived (Eurostat Regional LFS / ISTAT)", "emp_rate_55_64_male_pct - emp_rate_55_64_female_pct", "Male minus female employment rate gap among older workers (55–64)", "Percentage points"),
    ("older_worker_emp_gap_pct", "Derived (Eurostat Regional LFS / ISTAT)", "emp_rate_20_64_pct - emp_rate_55_64_pct", "Employment rate gap between core working age (20–64) and older cohort (55–64)", "Percentage points"),
    ("lifelong_learning_25_64_pct", "Eurostat Regional Education / ISTAT", "trng_lfse_04 (Y25-64, T, PC)", "Participation rate in education and training (last 4 weeks), ages 25–64", "Percent (%)"),
    ("regional_gdp_pc_pps", "Eurostat Regional Accounts / ISTAT", "nama_10r_2gdp (PPS_EU27_2020_HAB)", "Regional GDP per capita in Purchasing Power Standards", "PPS per inhabitant"),
    ("hospital_beds_per_100k", "Eurostat Health Regional / Min. Salute", "hlth_rs_bdsrg (P_HTHAB, HBEDT)", "Available hospital beds per 100,000 inhabitants", "Per 100,000 pop."),
]


def _get_cached_eurostat_df(dataset_code: str) -> pd.DataFrame:
    if dataset_code not in _EUROSTAT_CACHE:
        df = eurostat.get_data_df(dataset_code, flags=False)
        _EUROSTAT_CACHE[dataset_code] = df if df is not None else pd.DataFrame()
    return _EUROSTAT_CACHE[dataset_code]


def _extract_eurostat_nuts2_series(
    dataset_code: str, filters: dict, value_col: str, start_yr: int, end_yr: int, agg_func: str = "mean"
) -> pd.DataFrame:
    """Fetch, filter, and harmonize Eurostat NUTS-2 Italian series to ISTAT 20 regions."""
    if not HAS_EUROSTAT:
        return pd.DataFrame(columns=["istat_code", "year", value_col])

    try:
        df = _get_cached_eurostat_df(dataset_code)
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

        grouped = df_long.dropna(subset=["istat_code", value_col])[["istat_code", "year", value_col]].groupby(
            ["istat_code", "year"], as_index=False
        )[value_col]
        return grouped.sum() if agg_func == "sum" else grouped.mean()
    except Exception as exc:
        print(f"Warning: Eurostat NUTS-2 fetch failed for {dataset_code} ({value_col}): {exc}")
        return pd.DataFrame(columns=["istat_code", "year", value_col])


def fetch_italy_regional_panel(start_yr: int, end_yr: int) -> pd.DataFrame:
    print("Fetching Italy NUTS-2 / Regional Demographic, Workforce-Ageing, Training & Health series...")

    # 1. Demographic Structure & Old-Age Indicators
    df_p65 = _extract_eurostat_nuts2_series("demo_r_pjanind2", {"indic_de": "PC_Y65_MAX", "sex": "T"}, "pop_65plus_share_pct", start_yr, end_yr)
    df_p0_14 = _extract_eurostat_nuts2_series("demo_r_pjanind2", {"indic_de": "PC_Y0_14", "sex": "T"}, "pop_0_14_share_pct", start_yr, end_yr)
    df_dep_old = _extract_eurostat_nuts2_series("demo_r_pjanind2", {"indic_de": "DEPRATIO3", "sex": "T"}, "old_age_dependency_pct", start_yr, end_yr)
    df_med_age = _extract_eurostat_nuts2_series("demo_r_pjanind2", {"indic_de": "MEDAGEPOP", "sex": "T"}, "median_age_years", start_yr, end_yr)
    df_le = _extract_eurostat_nuts2_series("demo_r_mlifexp", {"sex": "T", "age": "Y_LT1", "unit": "YR"}, "life_expectancy_birth", start_yr, end_yr)

    # 2. Workforce Age-Cohort Headcounts (Thousand Persons — summed for Trentino-Alto Adige ITH1+ITH2)
    df_lf_15_24 = _extract_eurostat_nuts2_series("lfst_r_lfp2act", {"sex": "T", "age": "Y15-24", "unit": "THS_PER"}, "lf_15_24_ths", start_yr, end_yr, agg_func="sum")
    df_lf_25_34 = _extract_eurostat_nuts2_series("lfst_r_lfp2act", {"sex": "T", "age": "Y25-34", "unit": "THS_PER"}, "c_25_34", start_yr, end_yr, agg_func="sum")
    df_lf_35_44 = _extract_eurostat_nuts2_series("lfst_r_lfp2act", {"sex": "T", "age": "Y35-44", "unit": "THS_PER"}, "c_35_44", start_yr, end_yr, agg_func="sum")
    df_lf_45_54 = _extract_eurostat_nuts2_series("lfst_r_lfp2act", {"sex": "T", "age": "Y45-54", "unit": "THS_PER"}, "c_45_54", start_yr, end_yr, agg_func="sum")
    df_lf_55_64 = _extract_eurostat_nuts2_series("lfst_r_lfp2act", {"sex": "T", "age": "Y55-64", "unit": "THS_PER"}, "lf_55_64_ths", start_yr, end_yr, agg_func="sum")
    df_lf_65p   = _extract_eurostat_nuts2_series("lfst_r_lfp2act", {"sex": "T", "age": "Y_GE65", "unit": "THS_PER"}, "lf_65plus_ths", start_yr, end_yr, agg_func="sum")

    # 3. Older-Worker Activity & Gender-Disaggregated Employment Rates
    df_act_55_64 = _extract_eurostat_nuts2_series("lfst_r_lfp2actrt", {"sex": "T", "age": "Y55-64", "unit": "PC"}, "act_rate_55_64_pct", start_yr, end_yr)
    df_act_65p   = _extract_eurostat_nuts2_series("lfst_r_lfp2actrt", {"sex": "T", "age": "Y_GE65", "unit": "PC"}, "act_rate_65plus_pct", start_yr, end_yr)
    df_emp_55_64 = _extract_eurostat_nuts2_series("lfst_r_lfe2emprt", {"sex": "T", "age": "Y55-64", "unit": "PC"}, "emp_rate_55_64_pct", start_yr, end_yr)
    df_emp_55_m  = _extract_eurostat_nuts2_series("lfst_r_lfe2emprt", {"sex": "M", "age": "Y55-64", "unit": "PC"}, "emp_rate_55_64_male_pct", start_yr, end_yr)
    df_emp_55_f  = _extract_eurostat_nuts2_series("lfst_r_lfe2emprt", {"sex": "F", "age": "Y55-64", "unit": "PC"}, "emp_rate_55_64_female_pct", start_yr, end_yr)
    df_emp_65p   = _extract_eurostat_nuts2_series("lfst_r_lfe2emprt", {"sex": "T", "age": "Y_GE65", "unit": "PC"}, "emp_rate_65plus_pct", start_yr, end_yr)
    df_emp_20_64 = _extract_eurostat_nuts2_series("lfst_r_lfe2emprt", {"sex": "T", "age": "Y20-64", "unit": "PC"}, "emp_rate_20_64_pct", start_yr, end_yr)

    # 4. Lifelong Learning / Adult Upskilling, Regional GDP & Hospital Capacity
    df_trng = _extract_eurostat_nuts2_series("trng_lfse_04", {"sex": "T", "age": "Y25-64", "unit": "PC"}, "lifelong_learning_25_64_pct", start_yr, end_yr)
    df_gdp  = _extract_eurostat_nuts2_series("nama_10r_2gdp", {"unit": "PPS_EU27_2020_HAB"}, "regional_gdp_pc_pps", start_yr, end_yr)
    df_beds = _extract_eurostat_nuts2_series("hlth_rs_bdsrg", {"unit": "P_HTHAB", "facility": "HBEDT"}, "hospital_beds_per_100k", start_yr, end_yr)

    # Build balanced 20 regions x years scaffold
    years_df = pd.DataFrame({"year": range(start_yr, end_yr + 1)})
    scaffold = REGION_META_DF.assign(key=1).merge(years_df.assign(key=1), on="key").drop(columns=["key"])

    all_series = [
        df_p65, df_p0_14, df_dep_old, df_med_age, df_le,
        df_lf_15_24, df_lf_25_34, df_lf_35_44, df_lf_45_54, df_lf_55_64, df_lf_65p,
        df_act_55_64, df_act_65p, df_emp_55_64, df_emp_55_m, df_emp_55_f, df_emp_65p, df_emp_20_64,
        df_trng, df_gdp, df_beds
    ]
    for sub in all_series:
        if not sub.empty:
            scaffold = pd.merge(scaffold, sub, on=["istat_code", "year"], how="left")

    prime_parts = [c for c in ["c_25_34", "c_35_44", "c_45_54"] if c in scaffold.columns]
    if prime_parts:
        scaffold["lf_25_54_ths"] = scaffold[prime_parts].sum(axis=1, min_count=1)
        scaffold = scaffold.drop(columns=prime_parts)
    else:
        scaffold["lf_25_54_ths"] = np.nan

    for col in ["lf_15_24_ths", "lf_25_54_ths", "lf_55_64_ths", "lf_65plus_ths"]:
        if col not in scaffold.columns:
            scaffold[col] = np.nan

    scaffold["lf_total_15plus_ths"] = (
        scaffold["lf_15_24_ths"]
        + scaffold["lf_25_54_ths"]
        + scaffold["lf_55_64_ths"]
        + scaffold["lf_65plus_ths"].fillna(0)
    )

    if "pop_65plus_share_pct" in scaffold.columns and "pop_0_14_share_pct" in scaffold.columns:
        scaffold["old_age_index"] = (scaffold["pop_65plus_share_pct"] / scaffold["pop_0_14_share_pct"]) * 100.0
        scaffold = scaffold.drop(columns=["pop_0_14_share_pct"])

    scaffold["mature_workforce_share_55plus_pct"] = (
        (scaffold["lf_55_64_ths"] + scaffold["lf_65plus_ths"].fillna(0)) / scaffold["lf_total_15plus_ths"]
    ) * 100.0

    scaffold["workforce_replacement_ratio"] = (scaffold["lf_15_24_ths"] / scaffold["lf_55_64_ths"]) * 100.0

    if {"emp_rate_55_64_male_pct", "emp_rate_55_64_female_pct"}.issubset(scaffold.columns):
        scaffold["older_worker_gender_gap_pct"] = scaffold["emp_rate_55_64_male_pct"] - scaffold["emp_rate_55_64_female_pct"]

    if {"emp_rate_20_64_pct", "emp_rate_55_64_pct"}.issubset(scaffold.columns):
        scaffold["older_worker_emp_gap_pct"] = scaffold["emp_rate_20_64_pct"] - scaffold["emp_rate_55_64_pct"]

    scaffold = scaffold.sort_values(["istat_code", "year"]).reset_index(drop=True)
    if "old_age_index" in scaffold.columns:
        scaffold["old_age_index_change"] = scaffold.groupby("istat_code")["old_age_index"].diff()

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
        "# Chapter 2 Italy Regional & Workforce Ageing Variable Codebook",
        "",
        "- **Dataset:** `02_Data_Wrangle/ch2_italy_regional/ch2_italy_regional_panel.csv`",
        "- **Generator Script:** `05_Scripts/ch2_italy_regional/01_ch2_italy_regional_ingestion_1.0.1.py`",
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
    print(f"Chapter 2 regional & workforce-ageing ingestion (v1.0.1) complete: {len(panel_df)} rows across 20 regions.")