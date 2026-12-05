"""
Chapter 4: Workforce Ageing – Sectoral & Cross-National Dynamics
Script: 05_Scripts/ch4_workforce_ageing/01_ch4_workforce_ageing_ingestion_1.0.0.py
Author: Marco Crapanzano
Purpose: Ingest and harmonize cross-national and sectoral workforce-ageing data
         (2005–2024) across Italy, EU-27/EEA, and OECD comparator countries:
         NACE Rev. 2 sectoral employment by age cohort (55–64, 65+, total),
         older-worker employment rates (55–64 and 60–64), and adult lifelong
         learning by age group (trng_lfse_01). All visualization is delegated to R.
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

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_RAW = BASE_DIR / "01_Data" / "ch4_workforce_ageing"
DIR_WRANGLE = BASE_DIR / "02_Data_Wrangle" / "ch4_workforce_ageing"
DIR_OUTPUTS = BASE_DIR / "04_Outputs" / "ch4_workforce_ageing"

for d in [DIR_RAW, DIR_WRANGLE, DIR_OUTPUTS]:
    d.mkdir(parents=True, exist_ok=True)

RETRIEVAL_TIMESTAMP = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
START_YEAR = 2005
END_YEAR = 2024

COUNTRIES = {
    "IT": ("ITA", "Italy", "Italy"),
    "DE": ("DEU", "Germany", "EU & OECD"),
    "FR": ("FRA", "France", "EU & OECD"),
    "ES": ("ESP", "Spain", "EU & OECD"),
    "NL": ("NLD", "Netherlands", "EU & OECD"),
    "SE": ("SWE", "Sweden", "EU & OECD"),
    "PL": ("POL", "Poland", "EU & OECD"),
    "AT": ("AUT", "Austria", "EU & OECD"),
    "BE": ("BEL", "Belgium", "EU & OECD"),
    "PT": ("PRT", "Portugal", "EU & OECD"),
    "EL": ("GRC", "Greece", "EU & OECD"),
    "DK": ("DNK", "Denmark", "EU & OECD"),
    "FI": ("FIN", "Finland", "EU & OECD"),
    "CZ": ("CZE", "Czechia", "EU & OECD"),
    "IE": ("IRL", "Ireland", "EU & OECD"),
    "NO": ("NOR", "Norway", "OECD Only"),
    "CH": ("CHE", "Switzerland", "OECD Only"),
    "UK": ("GBR", "United Kingdom", "OECD Only"),
    "US": ("USA", "United States", "OECD Only"),
    "JP": ("JPN", "Japan", "OECD Only"),
}

NACE_SECTORS = {
    "TOTAL": "All NACE Activities (Total)",
    "C": "Manufacturing",
    "F": "Construction",
    "G": "Wholesale & Retail Trade",
    "J": "Information & Communication",
    "O": "Public Administration & Defence",
    "P": "Education",
    "Q": "Human Health & Social Work",
}

CODEBOOK_ENTRIES = [
    ("geo_code", "Eurostat / Master Registry", "ISO-2 / Eurostat geo", "2-letter country / territory code", "Identifier"),
    ("iso3_code", "Master Country Registry", "ISO-3166 alpha-3", "3-letter country code", "Identifier"),
    ("country_name", "Master Country Registry", "Country Name", "Standardized country name", "String"),
    ("group_category", "Marco Crapanzano Classification", "Policy Cohort", "Country group (Italy, EU & OECD, OECD Only)", "Category"),
    ("nace_r2", "Eurostat NACE Rev. 2", "NACE_R2", "Economic activity code (TOTAL, C, F, G, J, O, P, Q)", "Code"),
    ("sector_name", "Eurostat NACE Rev. 2 Label", "Sector Label", "Human-readable NACE Rev. 2 sector name", "String"),
    ("year", "Panel Time Index", "2005–2024", "Calendar observation year", "Year"),
    ("emp_total_ths", "Eurostat LFS", "lfsa_egan2 (TOTAL, Y15-74, THS_PER)", "Total employment in sector/country (ages 15–74)", "Thousand persons"),
    ("emp_55_64_ths", "Eurostat LFS", "lfsa_egan2 (Y55-64, THS_PER)", "Older-worker employment aged 55–64 in sector/country", "Thousand persons"),
    ("emp_65plus_ths", "Eurostat LFS", "lfsa_egan2 (Y_GE65, THS_PER)", "Senior employment aged 65+ in sector/country", "Thousand persons"),
    ("mature_workforce_share_pct", "Derived (Eurostat LFS)", "((emp_55_64_ths + emp_65plus_ths) / emp_total_ths) * 100", "Share of sectoral/national employment aged 55 and older", "Percent (%)"),
    ("senior_65plus_share_pct", "Derived (Eurostat LFS)", "(emp_65plus_ths / emp_total_ths) * 100", "Share of sectoral/national employment aged 65 and older", "Percent (%)"),
    ("older_emp_rate_55_64_pct", "Eurostat LFS", "lfsi_emp_a (Y55-64, TOTAL, PC_POP)", "National employment rate of older workers aged 55–64", "Percent (%)"),
    ("older_emp_rate_60_64_pct", "Eurostat LFS", "lfsa_ergan (Y60-64, TOTAL, PC_POP)", "National employment rate of late-career workers aged 60–64", "Percent (%)"),
    ("training_rate_55_64_pct", "Eurostat Adult Learning", "trng_lfse_01 (Y55-64, TOTAL, PC)", "Participation rate in education & training (last 4 weeks), ages 55–64", "Percent (%)"),
    ("training_rate_25_54_pct", "Eurostat Adult Learning", "trng_lfse_01 (Y25-54, TOTAL, PC)", "Participation rate in education & training (last 4 weeks), ages 25–54", "Percent (%)"),
    ("older_training_gap_pp", "Derived (Eurostat)", "training_rate_25_54_pct - training_rate_55_64_pct", "Prime-age minus older-worker (55–64) training participation gap", "Percentage points"),
]


def _fetch_eurostat_country_year(dataset_code: str, filters: dict, value_col: str, start_yr: int, end_yr: int) -> pd.DataFrame:
    if not HAS_EUROSTAT:
        return pd.DataFrame(columns=["geo_code", "year", value_col])
    try:
        df = eurostat.get_data_df(dataset_code, flags=False)
        if df is None or df.empty:
            return pd.DataFrame(columns=["geo_code", "year", value_col])
        geo_col = [c for c in df.columns if "geo" in c.lower()][0]
        df = df[df[geo_col].isin(COUNTRIES.keys())].copy()
        for col, val in filters.items():
            if col in df.columns:
                df = df[df[col] == val]
        year_cols = [c for c in df.columns if str(c).isdigit() and start_yr <= int(c) <= end_yr]
        long_df = df.melt(id_vars=[geo_col], value_vars=year_cols, var_name="year", value_name=value_col)
        long_df = long_df.rename(columns={geo_col: "geo_code"})
        long_df["year"] = long_df["year"].astype(int)
        long_df[value_col] = pd.to_numeric(long_df[value_col], errors="coerce")
        out = long_df.dropna(subset=["geo_code", value_col]).groupby(["geo_code", "year"], as_index=False)[value_col].mean()
        print(f"  -> {value_col}: {len(out)} country-year observations")
        return out
    except Exception as exc:
        print(f"Warning: Eurostat fetch failed for {dataset_code} ({value_col}): {exc}")
        return pd.DataFrame(columns=["geo_code", "year", value_col])


def _fetch_eurostat_sector_year(dataset_code: str, age_code: str, value_col: str, start_yr: int, end_yr: int) -> pd.DataFrame:
    if not HAS_EUROSTAT:
        return pd.DataFrame(columns=["geo_code", "nace_r2", "year", value_col])
    try:
        df = eurostat.get_data_df(dataset_code, flags=False)
        if df is None or df.empty:
            return pd.DataFrame(columns=["geo_code", "nace_r2", "year", value_col])
        geo_col = [c for c in df.columns if "geo" in c.lower()][0]
        nace_col = [c for c in df.columns if "nace" in c.lower()][0]
        age_col = [c for c in df.columns if "age" in c.lower()][0]
        sex_col = [c for c in df.columns if "sex" in c.lower()]
        unit_col = [c for c in df.columns if "unit" in c.lower()]

        df = df[
            df[geo_col].isin(COUNTRIES.keys())
            & df[nace_col].isin(NACE_SECTORS.keys())
            & (df[age_col] == age_code)
        ].copy()
        if sex_col:
            df = df[df[sex_col[0]] == "T"]
        if unit_col:
            df = df[df[unit_col[0]] == "THS_PER"]

        year_cols = [c for c in df.columns if str(c).isdigit() and start_yr <= int(c) <= end_yr]
        long_df = df.melt(id_vars=[geo_col, nace_col], value_vars=year_cols, var_name="year", value_name=value_col)
        long_df = long_df.rename(columns={geo_col: "geo_code", nace_col: "nace_r2"})
        long_df["year"] = long_df["year"].astype(int)
        long_df[value_col] = pd.to_numeric(long_df[value_col], errors="coerce")
        out = (
            long_df.dropna(subset=["geo_code", "nace_r2", value_col])
            .groupby(["geo_code", "nace_r2", "year"], as_index=False)[value_col]
            .mean()
        )
        print(f"  -> {value_col} ({age_code}): {len(out)} country-sector-year observations")
        return out
    except Exception as exc:
        print(f"Warning: Eurostat sectoral fetch failed for {dataset_code} ({age_code}): {exc}")
        return pd.DataFrame(columns=["geo_code", "nace_r2", "year", value_col])


def build_ch4_workforce_panel(start_yr: int = START_YEAR, end_yr: int = END_YEAR) -> pd.DataFrame:
    print("Ingesting Chapter 4 sectoral and cross-national workforce-ageing data...")

    df_tot = _fetch_eurostat_sector_year("lfsa_egan2", "Y15-74", "emp_total_ths", start_yr, end_yr)
    df_55_64 = _fetch_eurostat_sector_year("lfsa_egan2", "Y55-64", "emp_55_64_ths", start_yr, end_yr)
    df_65p = _fetch_eurostat_sector_year("lfsa_egan2", "Y_GE65", "emp_65plus_ths", start_yr, end_yr)

    df_emp_55_64_rate = _fetch_eurostat_country_year("lfsi_emp_a", {"sex": "T", "age": "Y55-64", "unit": "PC_POP"}, "older_emp_rate_55_64_pct", start_yr, end_yr)
    df_emp_60_64_rate = _fetch_eurostat_country_year("lfsa_ergan", {"sex": "T", "age": "Y60-64", "unit": "PC_POP"}, "older_emp_rate_60_64_pct", start_yr, end_yr)
    df_trng_55_64 = _fetch_eurostat_country_year("trng_lfse_01", {"sex": "T", "age": "Y55-64", "unit": "PC"}, "training_rate_55_64_pct", start_yr, end_yr)
    df_trng_25_54 = _fetch_eurostat_country_year("trng_lfse_01", {"sex": "T", "age": "Y25-54", "unit": "PC"}, "training_rate_25_54_pct", start_yr, end_yr)

    countries_df = pd.DataFrame([
        {"geo_code": k, "iso3_code": v[0], "country_name": v[1], "group_category": v[2]}
        for k, v in COUNTRIES.items()
    ])
    sectors_df = pd.DataFrame([
        {"nace_r2": k, "sector_name": v}
        for k, v in NACE_SECTORS.items()
    ])
    years_df = pd.DataFrame({"year": range(start_yr, end_yr + 1)})

    scaffold = (
        countries_df.assign(_k=1)
        .merge(sectors_df.assign(_k=1), on="_k")
        .merge(years_df.assign(_k=1), on="_k")
        .drop(columns=["_k"])
    )

    for sub in [df_tot, df_55_64, df_65p]:
        if not sub.empty:
            scaffold = pd.merge(scaffold, sub, on=["geo_code", "nace_r2", "year"], how="left")

    for sub in [df_emp_55_64_rate, df_emp_60_64_rate, df_trng_55_64, df_trng_25_54]:
        if not sub.empty:
            scaffold = pd.merge(scaffold, sub, on=["geo_code", "year"], how="left")

    for col in ["emp_total_ths", "emp_55_64_ths", "emp_65plus_ths"]:
        if col not in scaffold.columns:
            scaffold[col] = np.nan

    scaffold["mature_workforce_share_pct"] = (
        (scaffold["emp_55_64_ths"] + scaffold["emp_65plus_ths"].fillna(0)) / scaffold["emp_total_ths"]
    ) * 100.0
    scaffold["senior_65plus_share_pct"] = (scaffold["emp_65plus_ths"] / scaffold["emp_total_ths"]) * 100.0

    if {"training_rate_25_54_pct", "training_rate_55_64_pct"}.issubset(scaffold.columns):
        scaffold["older_training_gap_pp"] = scaffold["training_rate_25_54_pct"] - scaffold["training_rate_55_64_pct"]

    return scaffold.sort_values(["geo_code", "nace_r2", "year"]).reset_index(drop=True)


def export_ch4_artifacts(df: pd.DataFrame):
    df.to_csv(DIR_RAW / "ch4_workforce_raw.csv", index=False)
    df.to_csv(DIR_WRANGLE / "ch4_workforce_panel.csv", index=False)

    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"]
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(df.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch4_workforce_codebook.csv", index=False)

    md_lines = [
        "# Chapter 4 Workforce Ageing (Sectoral & Cross-National) Variable Codebook",
        "",
        "- **Dataset:** `02_Data_Wrangle/ch4_workforce_ageing/ch4_workforce_panel.csv`",
        "- **Generator Script:** `05_Scripts/ch4_workforce_ageing/01_ch4_workforce_ageing_ingestion_1.0.0.py`",
        f"- **Retrieval Timestamp (UTC):** `{RETRIEVAL_TIMESTAMP}`",
        "- **Coverage:** Italy, EU-27/EEA & OECD Comparators across NACE Rev. 2 Sectors, 2005–2024",
        "",
        "| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |",
        "| :--- | :--- | :--- | :--- | :--- |"
    ]
    for _, r in cb_df.iterrows():
        md_lines.append(
            f"| `{r['variable_name']}` | {r['institution_database']} | `{r['indicator_code']}` | {r['description']} | {r['unit']} |"
        )
    (DIR_WRANGLE / "ch4_workforce_codebook.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    latest_sector = (
        df[df["year"].between(2021, 2024)]
        .sort_values("year")
        .groupby(["geo_code", "nace_r2"], as_index=False)
        .last()
    )
    latest_sector.to_csv(DIR_OUTPUTS / "ch4_workforce_sector_latest.csv", index=False)


if __name__ == "__main__":
    panel_df = build_ch4_workforce_panel(START_YEAR, END_YEAR)
    export_ch4_artifacts(panel_df)
    print(f"Chapter 4 workforce-ageing ingestion (v1.0.0) complete: {len(panel_df)} rows exported.")