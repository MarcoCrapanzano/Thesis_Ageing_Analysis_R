"""
Chapter 5: Technological & Healthcare Workforce Ageing
Script: 05_Scripts/ch5_tech_health_workforce/01_ch5_tech_health_workforce_ingestion_1.0.0.py
Author: Marco Crapanzano
Purpose: Ingest and harmonize cross-national indicators (2010–2024) across Italy,
         EU-27/EEA, and OECD comparators covering older-adult digital skills
         (ind_type Y55_74 vs. Y25_54, indic_is I_DSK2_BAB, unit PC_IND),
         practicing nurses per 100k, hospital bed capacity, and older-worker
         employment rates (55–64). All visualization is delegated to R.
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
DIR_RAW = BASE_DIR / "01_Data" / "ch5_tech_health_workforce"
DIR_WRANGLE = BASE_DIR / "02_Data_Wrangle" / "ch5_tech_health_workforce"
DIR_OUTPUTS = BASE_DIR / "04_Outputs" / "ch5_tech_health_workforce"

for d in [DIR_RAW, DIR_WRANGLE, DIR_OUTPUTS]:
    d.mkdir(parents=True, exist_ok=True)

RETRIEVAL_TIMESTAMP = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
START_YEAR = 2010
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
}

CODEBOOK_ENTRIES = [
    ("geo_code", "Eurostat / Master Registry", "ISO-2 / Eurostat geo", "2-letter country / territory code", "Identifier"),
    ("iso3_code", "Master Country Registry", "ISO-3166 alpha-3", "3-letter country code", "Identifier"),
    ("country_name", "Master Country Registry", "Country Name", "Standardized country name", "String"),
    ("group_category", "Marco Crapanzano Classification", "Policy Cohort", "Country group (Italy, EU & OECD, OECD Only)", "Category"),
    ("year", "Panel Time Index", "2010–2024", "Calendar observation year", "Year"),
    ("dig_skills_55_74_pct", "Eurostat Digital Society", "isoc_sk_dskl_i21 (Y55_74, I_DSK2_BAB, PC_IND)", "Individuals aged 55–74 with basic or above basic digital skills", "Percent (%)"),
    ("dig_skills_25_54_pct", "Eurostat Digital Society", "isoc_sk_dskl_i21 (Y25_54, I_DSK2_BAB, PC_IND)", "Individuals aged 25–54 with basic or above basic digital skills", "Percent (%)"),
    ("digital_age_gap_pp", "Derived (Eurostat Digital Society)", "dig_skills_25_54_pct - dig_skills_55_74_pct", "Prime-age minus older-adult (55–74) digital skills gap", "Percentage points"),
    ("nurses_per_100k", "Eurostat Health Care Resources", "hlth_rs_prsns (P_HTHAB)", "Practicing nurses per 100,000 inhabitants", "Per 100,000 pop."),
    ("hospital_beds_per_100k", "Eurostat Health Care Resources", "hlth_rs_bdsrg (P_HTHAB, HBEDT)", "Available hospital beds per 100,000 inhabitants", "Per 100,000 pop."),
    ("older_emp_rate_55_64_pct", "Eurostat LFS", "lfsi_emp_a (Y55-64, TOTAL, PC_POP)", "Employment rate of older workers aged 55–64", "Percent (%)"),
    ("training_rate_55_64_pct", "Eurostat Adult Learning", "trng_lfse_01 (Y55-64, TOTAL, PC)", "Participation rate in education & training (last 4 weeks), ages 55–64", "Percent (%)"),
]


def _fetch_eurostat_series(dataset_code: str, filters: dict, value_col: str, start_yr: int, end_yr: int) -> pd.DataFrame:
    if not HAS_EUROSTAT:
        return pd.DataFrame(columns=["geo_code", "year", value_col])
    try:
        df = eurostat.get_data_df(dataset_code, flags=False)
        if df is None or df.empty:
            return pd.DataFrame(columns=["geo_code", "year", value_col])

        geo_col = [c for c in df.columns if "geo" in c.lower()][0]
        filtered = df[df[geo_col].astype(str).str.strip().isin(COUNTRIES.keys())].copy()

        for col, val in filters.items():
            if col not in filtered.columns:
                print(f"Warning: column '{col}' missing in {dataset_code} for {value_col}")
                return pd.DataFrame(columns=["geo_code", "year", value_col])
            filtered = filtered[filtered[col].astype(str).str.strip() == str(val)]

        if filtered.empty:
            print(f"Warning: 0 rows matched filters {filters} in {dataset_code} for {value_col}")
            return pd.DataFrame(columns=["geo_code", "year", value_col])

        year_cols = [c for c in filtered.columns if str(c).strip().isdigit() and start_yr <= int(str(c).strip()) <= end_yr]
        if not year_cols:
            return pd.DataFrame(columns=["geo_code", "year", value_col])

        long_df = filtered.melt(
            id_vars=[geo_col],
            value_vars=year_cols,
            var_name="year",
            value_name=value_col,
        )
        long_df = long_df.rename(columns={geo_col: "geo_code"})
        long_df["geo_code"] = long_df["geo_code"].astype(str).str.strip()
        long_df["year"] = long_df["year"].astype(str).str.strip().astype(int)
        long_df[value_col] = pd.to_numeric(long_df[value_col], errors="coerce")

        out = (
            long_df.dropna(subset=["geo_code", value_col])
            .groupby(["geo_code", "year"], as_index=False)[value_col]
            .mean()
        )
        print(f"  -> {value_col}: {len(out)} country-year observations")
        return out
    except Exception as exc:
        print(f"Warning: Eurostat fetch failed for {dataset_code} ({value_col}): {exc}")
        return pd.DataFrame(columns=["geo_code", "year", value_col])


def build_ch5_panel(start_yr: int = START_YEAR, end_yr: int = END_YEAR) -> pd.DataFrame:
    print("Ingesting Chapter 5 technological skills & healthcare workforce data...")

    df_dig_55 = _fetch_eurostat_series(
        "isoc_sk_dskl_i21",
        {"ind_type": "Y55_74", "indic_is": "I_DSK2_BAB", "unit": "PC_IND"},
        "dig_skills_55_74_pct",
        start_yr,
        end_yr,
    )
    df_dig_25 = _fetch_eurostat_series(
        "isoc_sk_dskl_i21",
        {"ind_type": "Y25_54", "indic_is": "I_DSK2_BAB", "unit": "PC_IND"},
        "dig_skills_25_54_pct",
        start_yr,
        end_yr,
    )
    df_nurs = _fetch_eurostat_series(
        "hlth_rs_prsns",
        {"unit": "P_HTHAB"},
        "nurses_per_100k",
        start_yr,
        end_yr,
    )
    df_beds = _fetch_eurostat_series(
        "hlth_rs_bdsrg",
        {"unit": "P_HTHAB", "facility": "HBEDT"},
        "hospital_beds_per_100k",
        start_yr,
        end_yr,
    )
    df_emp_55 = _fetch_eurostat_series(
        "lfsi_emp_a",
        {"sex": "T", "age": "Y55-64", "unit": "PC_POP"},
        "older_emp_rate_55_64_pct",
        start_yr,
        end_yr,
    )
    df_trng_55 = _fetch_eurostat_series(
        "trng_lfse_01",
        {"sex": "T", "age": "Y55-64", "unit": "PC"},
        "training_rate_55_64_pct",
        start_yr,
        end_yr,
    )

    countries_df = pd.DataFrame([
        {"geo_code": k, "iso3_code": v[0], "country_name": v[1], "group_category": v[2]}
        for k, v in COUNTRIES.items()
    ])
    years_df = pd.DataFrame({"year": range(start_yr, end_yr + 1)})
    scaffold = countries_df.assign(_k=1).merge(years_df.assign(_k=1), on="_k").drop(columns=["_k"])

    for sub in [df_dig_55, df_dig_25, df_nurs, df_beds, df_emp_55, df_trng_55]:
        if not sub.empty:
            scaffold = pd.merge(scaffold, sub, on=["geo_code", "year"], how="left")

    for col in ["dig_skills_55_74_pct", "dig_skills_25_54_pct"]:
        if col not in scaffold.columns:
            scaffold[col] = np.nan

    scaffold["digital_age_gap_pp"] = scaffold["dig_skills_25_54_pct"] - scaffold["dig_skills_55_74_pct"]

    return scaffold.sort_values(["geo_code", "year"]).reset_index(drop=True)


def export_ch5_artifacts(df: pd.DataFrame):
    df.to_csv(DIR_RAW / "ch5_tech_health_raw.csv", index=False)
    df.to_csv(DIR_WRANGLE / "ch5_tech_health_panel.csv", index=False)

    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"]
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(df.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch5_tech_health_codebook.csv", index=False)

    md_lines = [
        "# Chapter 5 Technological & Healthcare Workforce Ageing Variable Codebook",
        "",
        "- **Dataset:** `02_Data_Wrangle/ch5_tech_health_workforce/ch5_tech_health_panel.csv`",
        "- **Generator Script:** `05_Scripts/ch5_tech_health_workforce/01_ch5_tech_health_workforce_ingestion_1.0.0.py`",
        f"- **Retrieval Timestamp (UTC):** `{RETRIEVAL_TIMESTAMP}`",
        "- **Coverage:** Italy, EU-27/EEA & OECD Comparators, 2010–2024",
        "",
        "| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |",
        "| :--- | :--- | :--- | :--- | :--- |"
    ]
    for _, r in cb_df.iterrows():
        md_lines.append(
            f"| `{r['variable_name']}` | {r['institution_database']} | `{r['indicator_code']}` | {r['description']} | {r['unit']} |"
        )
    (DIR_WRANGLE / "ch5_tech_health_codebook.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    latest_df = (
        df[df["year"].between(2021, 2024)]
        .sort_values("year")
        .groupby("geo_code", as_index=False)
        .last()
    )
    latest_df.to_csv(DIR_OUTPUTS / "ch5_tech_health_cross_section_latest.csv", index=False)


if __name__ == "__main__":
    panel_df = build_ch5_panel(START_YEAR, END_YEAR)
    export_ch5_artifacts(panel_df)
    reloaded = pd.read_csv(DIR_WRANGLE / "ch5_tech_health_panel.csv")
    check = reloaded[reloaded["geo_code"].isin(["IT", "CH"]) & reloaded["year"].isin([2021, 2023])]
    print(check[["geo_code", "year", "dig_skills_55_74_pct", "dig_skills_25_54_pct", "digital_age_gap_pp"]].to_string(index=False))