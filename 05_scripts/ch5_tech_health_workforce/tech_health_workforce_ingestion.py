"""
Chapter 5: Technological & Healthcare Workforce Ageing
Script: 05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py
Author: Marco Crapanzano
Purpose: Ingest and harmonize cross-national indicators (2010–2024) across Italy,
         EU-27/EEA, and OECD comparators (including US & JP) covering:
- older-adult digital skills & generational gap (Eurostat, with 2021 break flag)
- practicing nurses per 100k (Eurostat hlth_rs_prsns / hlth_res + WDI fallback)
- doctors/physicians per 100k (Eurostat hlth_rs_prsrg / hlth_res + WDI SH.MED.PHYS.ZS)
- fertility rate, total births per woman (WDI SP.DYN.TFRT.IN + Eurostat fallback)
- hospital bed capacity & older-worker employment (55–64)
         Appends an explicit EU-27 Average (EU27_AVG) benchmark series.
"""

from __future__ import annotations

from datetime import datetime, timezone
import json
import logging
import os
from pathlib import Path
import ssl
from typing import Any
from urllib.error import URLError
from urllib.request import urlopen

import numpy as np
import pandas as pd

try:
    import eurostat

    HAS_EUROSTAT = True
except ImportError:
    HAS_EUROSTAT = False

try:
    import certifi

    HAS_CERTIFI = True
except ImportError:
    HAS_CERTIFI = False

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_RAW = BASE_DIR / "01_data_raw" / "ch5_tech_health_workforce"
DIR_WRANGLE = BASE_DIR / "02_data_processed" / "ch5_tech_health_workforce"
DIR_OUTPUTS = BASE_DIR / "04_outputs" / "ch5_tech_health_workforce"

RETRIEVAL_TIMESTAMP = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
START_YEAR = 2010
END_YEAR = 2024


def _build_ssl_context() -> ssl.SSLContext:
    """Build an SSL context using certifi / env CA bundles on macOS & Linux."""
    ca_file = (
        os.environ.get("SSL_CERT_FILE")
        or os.environ.get("REQUESTS_CA_BUNDLE")
        or (certifi.where() if HAS_CERTIFI else None)
    )
    if ca_file and Path(ca_file).exists():
        return ssl.create_default_context(cafile=ca_file)
    return ssl.create_default_context()


SSL_CONTEXT = _build_ssl_context()

COUNTRIES: dict[str, tuple[str, str, str, bool, bool]] = {
    "IT": ("ITA", "Italy", "Focus Cohort", True, True),
    "DE": ("DEU", "Germany", "Focus Cohort", True, True),
    "FR": ("FRA", "France", "Focus Cohort", True, True),
    "US": ("USA", "United States", "Focus Cohort", False, True),
    "JP": ("JPN", "Japan", "Focus Cohort", False, True),
    # Additional EU-27 members
    "ES": ("ESP", "Spain", "EU & OECD", True, False),
    "NL": ("NLD", "Netherlands", "EU & OECD", True, False),
    "SE": ("SWE", "Sweden", "EU & OECD", True, False),
    "PL": ("POL", "Poland", "EU & OECD", True, False),
    "AT": ("AUT", "Austria", "EU & OECD", True, False),
    "BE": ("BEL", "Belgium", "EU & OECD", True, False),
    "PT": ("PRT", "Portugal", "EU & OECD", True, False),
    "EL": ("GRC", "Greece", "EU & OECD", True, False),
    "DK": ("DNK", "Denmark", "EU & OECD", True, False),
    "FI": ("FIN", "Finland", "EU & OECD", True, False),
    "CZ": ("CZE", "Czechia", "EU & OECD", True, False),
    "IE": ("IRL", "Ireland", "EU & OECD", True, False),
    "BG": ("BGR", "Bulgaria", "EU Only", True, False),
    "HR": ("HRV", "Croatia", "EU Only", True, False),
    "CY": ("CYP", "Cyprus", "EU Only", True, False),
    "EE": ("EST", "Estonia", "EU & OECD", True, False),
    "HU": ("HUN", "Hungary", "EU & OECD", True, False),
    "LV": ("LVA", "Latvia", "EU & OECD", True, False),
    "LT": ("LTU", "Lithuania", "EU & OECD", True, False),
    "LU": ("LUX", "Luxembourg", "EU & OECD", True, False),
    "MT": ("MLT", "Malta", "EU Only", True, False),
    "RO": ("ROU", "Romania", "EU Only", True, False),
    "SK": ("SVK", "Slovakia", "EU & OECD", True, False),
    "SI": ("SVN", "Slovenia", "EU & OECD", True, False),
    # Non-EU OECD comparators
    "NO": ("NOR", "Norway", "OECD Only", False, False),
    "CH": ("CHE", "Switzerland", "OECD Only", False, False),
    "UK": ("GBR", "United Kingdom", "OECD Only", False, False),
}

EXPECTED_VALUE_COLS = [
    "dig_skills_55_74_pct",
    "dig_skills_25_54_pct",
    "digital_age_gap_pp",
    "nurses_per_100k",
    "doctors_per_100k",
    "fertility_rate_tfr",
    "hospital_beds_per_100k",
    "older_emp_rate_55_64_pct",
    "training_rate_55_64_pct",
]

SOURCE_COLS = [
    "nurses_per_100k_source",
    "doctors_per_100k_source",
    "fertility_rate_tfr_source",
    "hospital_beds_per_100k_source",
]

CODEBOOK_ENTRIES = [
    ("geo_code", "Eurostat / Master Registry", "ISO-2 / Eurostat geo", "2-letter country / aggregate code", "Identifier"),
    ("iso3_code", "Master Country Registry", "ISO-3166 alpha-3", "3-letter country / aggregate code", "Identifier"),
    ("country_name", "Master Country Registry", "Country Name", "Standardized country or benchmark name", "String"),
    ("group_category", "Marco Crapanzano Classification", "Policy Cohort", "Focus Cohort, EU & OECD, OECD Only, EU Only, Benchmark Aggregate", "Category"),
    ("is_eu27", "European Union", "EU-27", "Boolean flag for EU-27 member state", "Boolean"),
    ("is_focus_6", "Thesis Benchmark Selection", "ITA/DEU/USA/JPN/FRA/EU27_AVG", "Boolean flag for Chapter 5 core 6-unit comparison", "Boolean"),
    ("year", "Panel Time Index", "2010–2024", "Calendar observation year", "Year"),
    ("dig_skills_series_break", "Eurostat Digital Society", "isoc_sk_dskl_i21 (2021+)", "Flags DigComp 2.0 break (pre_2021_legacy_break vs post_2021_digcomp_2_0)", "Flag"),
    ("dig_skills_55_74_pct", "Eurostat Digital Society", "isoc_sk_dskl_i21 (Y55_74, I_DSK2_BAB, PC_IND)", "Individuals aged 55–74 with basic or above basic digital skills", "Percent (%)"),
    ("dig_skills_25_54_pct", "Eurostat Digital Society", "isoc_sk_dskl_i21 (Y25_54, I_DSK2_BAB, PC_IND)", "Individuals aged 25–54 with basic or above basic digital skills", "Percent (%)"),
    ("digital_age_gap_pp", "Derived (Eurostat Digital Society)", "dig_skills_25_54_pct - dig_skills_55_74_pct", "Prime-age minus older-adult (55–74) digital skills gap", "Percentage points"),
    ("nurses_per_100k", "Eurostat / World Bank WDI", "hlth_rs_prsns / hlth_res / SH.MED.NUMW.P3*100", "Practicing nurses (or WDI fallback) per 100,000 pop.", "Per 100,000 pop."),
    ("doctors_per_100k", "Eurostat / World Bank WDI", "hlth_rs_prsrg / hlth_res / SH.MED.PHYS.ZS*100", "Practicing physicians / doctors per 100,000 inhabitants", "Per 100,000 pop."),
    ("fertility_rate_tfr", "World Bank WDI / Eurostat", "SP.DYN.TFRT.IN / demo_frate", "Total fertility rate (births per woman)", "Births per woman"),
    ("hospital_beds_per_100k", "Eurostat Health Care Resources", "hlth_rs_bdsrg / hlth_res (P_HTHAB, HBEDT)", "Available hospital beds per 100,000 inhabitants", "Per 100,000 pop."),
    ("older_emp_rate_55_64_pct", "Eurostat LFS", "lfsi_emp_a (Y55-64, TOTAL, PC_POP)", "Employment rate of older workers aged 55–64", "Percent (%)"),
    ("training_rate_55_64_pct", "Eurostat Adult Learning", "trng_lfse_01 (Y55-64, TOTAL, PC)", "Participation rate in education & training (last 4 weeks), ages 55–64", "Percent (%)"),
]


def ensure_directories() -> None:
    """Create required raw, processed, and output directories if absent."""
    for directory in (DIR_RAW, DIR_WRANGLE, DIR_OUTPUTS):
        directory.mkdir(parents=True, exist_ok=True)


def _fetch_eurostat_series(
    dataset_codes: tuple[str, ...],
    filters: dict[str, str],
    value_col: str,
    start_yr: int,
    end_yr: int,
    preferred_isco: tuple[str, ...] = ("PRACT", "PROF", "TOTAL"),
) -> tuple[pd.DataFrame, str]:
    """Fetch, strictly filter, and reshape a Eurostat series across candidate dataset codes."""
    empty_df = pd.DataFrame(columns=["geo_code", "year", value_col])
    if not HAS_EUROSTAT:
        logger.warning("Package 'eurostat' not installed; skipping fetch for %s.", value_col)
        return empty_df, "Missing"

    for dataset_code in dataset_codes:
        try:
            raw_df = eurostat.get_data_df(dataset_code, flags=False)
            if raw_df is None or raw_df.empty:
                continue

            geo_cols = [c for c in raw_df.columns if "geo" in c.lower()]
            if not geo_cols:
                continue
            geo_col = geo_cols[0]

            filtered = raw_df[raw_df[geo_col].astype(str).str.strip().isin(COUNTRIES.keys())].copy()
            for col, val in filters.items():
                if col not in filtered.columns:
                    filtered = pd.DataFrame()
                    break
                filtered = filtered[filtered[col].astype(str).str.strip() == str(val)]

            if filtered.empty:
                continue

            isco_cols = [c for c in filtered.columns if "isco" in c.lower() or "concept" in c.lower()]
            if isco_cols:
                icol = isco_cols[0]
                avail = set(filtered[icol].astype(str).str.strip().str.upper())
                chosen = next((code for code in preferred_isco if code in avail), None)
                if chosen is not None:
                    filtered = filtered[filtered[icol].astype(str).str.strip().str.upper() == chosen]

            year_cols = [
                c for c in filtered.columns
                if str(c).strip().isdigit() and start_yr <= int(str(c).strip()) <= end_yr
            ]
            if not year_cols:
                continue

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
            long_df = long_df.dropna(subset=["geo_code", value_col])

            dup_count = long_df.duplicated(subset=["geo_code", "year"]).sum()
            if dup_count > 0:
                logger.warning(
                    "Dataset %s (%s) has %d duplicate geo-year rows after filtering; taking mean.",
                    dataset_code,
                    value_col,
                    dup_count,
                )

            out = long_df.groupby(["geo_code", "year"], as_index=False)[value_col].mean()
            if not out.empty:
                label = f"Eurostat:{dataset_code}"
                logger.info("Eurostat fetched %s from %s: %d obs.", value_col, dataset_code, len(out))
                return out, label
        except Exception as exc:
            logger.warning("Eurostat fetch failed for %s (%s): %s", dataset_code, value_col, exc)

    return empty_df, "Missing"


def _fetch_wdi_series(
    indicator: str,
    value_col: str,
    start_yr: int,
    end_yr: int,
    scale: float = 1.0,
) -> pd.DataFrame:
    """Fetch a World Bank WDI indicator via REST API and map ISO-3 back to Eurostat geo_code."""
    empty_df = pd.DataFrame(columns=["geo_code", "year", value_col])
    iso3_to_geo = {v[0]: k for k, v in COUNTRIES.items()}
    iso3_list = ";".join(iso3_to_geo.keys())
    url = (
        f"https://api.worldbank.org/v2/country/{iso3_list}/indicator/{indicator}"
        f"?date={start_yr}:{end_yr}&format=json&per_page=20000"
    )
    try:
        with urlopen(url, timeout=30, context=SSL_CONTEXT) as resp:
            payload: Any = json.loads(resp.read().decode("utf-8"))
        if not isinstance(payload, list) or len(payload) < 2 or not payload[1]:
            return empty_df

        rows = []
        for item in payload[1]:
            iso3 = (item.get("countryiso3code") or "").strip()
            yr_raw = item.get("date")
            val = item.get("value")
            if iso3 in iso3_to_geo and val is not None and str(yr_raw).isdigit():
                rows.append({
                    "geo_code": iso3_to_geo[iso3],
                    "year": int(yr_raw),
                    value_col: float(val) * scale,
                })
        if not rows:
            return empty_df
        out = pd.DataFrame(rows).groupby(["geo_code", "year"], as_index=False)[value_col].mean()
        logger.info("WDI fetched %s (%s): %d obs.", value_col, indicator, len(out))
        return out
    except (URLError, TimeoutError, ValueError, json.JSONDecodeError, ssl.SSLError) as exc:
        logger.warning("WDI fetch failed for %s (%s): %s", indicator, value_col, exc)
        return empty_df


def _coalesce_series(
    primary: pd.DataFrame,
    primary_label: str,
    fallback: pd.DataFrame,
    fallback_label: str,
    col: str,
) -> pd.DataFrame:
    """Fill missing country-year values in primary with fallback, tagging exact provenance."""
    src_col = f"{col}_source"
    merged = pd.merge(
        primary.rename(columns={col: "p_val"}),
        fallback.rename(columns={col: "f_val"}),
        on=["geo_code", "year"],
        how="outer",
    )
    merged[col] = merged["p_val"].combine_first(merged["f_val"])
    merged[src_col] = np.where(
        merged["p_val"].notna(),
        primary_label,
        np.where(merged["f_val"].notna(), fallback_label, "Missing"),
    )
    return merged[["geo_code", "year", col, src_col]]


def _summarize_eu27_source(series: pd.Series) -> str:
    """Summarize underlying member-state provenance for EU27_AVG rows."""
    vals = {str(v) for v in series.dropna() if str(v) != "Missing"}
    if not vals:
        return "Missing"
    if len(vals) == 1:
        return f"Derived_EU27_Mean:{next(iter(vals))}"
    return "Derived_EU27_Mean_Mixed"


def build_ch5_panel(start_yr: int = START_YEAR, end_yr: int = END_YEAR) -> pd.DataFrame:
    """Construct the country-year scaffold, harmonize indicators, and append EU27_AVG."""
    logger.info("Building Chapter 5 technological skills & healthcare workforce panel...")

    dig_55, _ = _fetch_eurostat_series(
        ("isoc_sk_dskl_i21",),
        {"ind_type": "Y55_74", "indic_is": "I_DSK2_BAB", "unit": "PC_IND"},
        "dig_skills_55_74_pct",
        start_yr,
        end_yr,
    )
    dig_25, _ = _fetch_eurostat_series(
        ("isoc_sk_dskl_i21",),
        {"ind_type": "Y25_54", "indic_is": "I_DSK2_BAB", "unit": "PC_IND"},
        "dig_skills_25_54_pct",
        start_yr,
        end_yr,
    )

    nurses_eu, nurses_eu_lbl = _fetch_eurostat_series(
        ("hlth_rs_prsns", "hlth_res"),
        {"unit": "P_HTHAB"},
        "nurses_per_100k",
        start_yr,
        end_yr,
    )
    # WDI SH.MED.NUMW.P3 is per 1,000 population -> * 100.0 converts to per 100,000.
    nurses_wb = _fetch_wdi_series("SH.MED.NUMW.P3", "nurses_per_100k", start_yr, end_yr, scale=100.0)
    nurses_df = _coalesce_series(nurses_eu, nurses_eu_lbl, nurses_wb, "WorldBank_WDI", "nurses_per_100k")

    docs_eu, docs_eu_lbl = _fetch_eurostat_series(
        ("hlth_rs_prsrg", "hlth_res"),
        {"unit": "P_HTHAB"},
        "doctors_per_100k",
        start_yr,
        end_yr,
    )
    docs_wb = _fetch_wdi_series("SH.MED.PHYS.ZS", "doctors_per_100k", start_yr, end_yr, scale=100.0)
    docs_df = _coalesce_series(docs_eu, docs_eu_lbl, docs_wb, "WorldBank_WDI", "doctors_per_100k")

    tfr_wb = _fetch_wdi_series("SP.DYN.TFRT.IN", "fertility_rate_tfr", start_yr, end_yr, scale=1.0)
    tfr_eu, tfr_eu_lbl = _fetch_eurostat_series(
        ("demo_frate",),
        {"age": "TOTAL"},
        "fertility_rate_tfr",
        start_yr,
        end_yr,
    )
    tfr_df = _coalesce_series(tfr_wb, "WorldBank_WDI", tfr_eu, tfr_eu_lbl, "fertility_rate_tfr")

    beds_eu, beds_eu_lbl = _fetch_eurostat_series(
        ("hlth_rs_bdsrg", "hlth_res"),
        {"unit": "P_HTHAB", "facility": "HBEDT"},
        "hospital_beds_per_100k",
        start_yr,
        end_yr,
    )
    if not beds_eu.empty:
        beds_eu = beds_eu.copy()
        beds_eu["hospital_beds_per_100k_source"] = beds_eu_lbl

    emp_df, _ = _fetch_eurostat_series(
        ("lfsi_emp_a",),
        {"sex": "T", "age": "Y55-64", "unit": "PC_POP"},
        "older_emp_rate_55_64_pct",
        start_yr,
        end_yr,
    )
    trng_df, _ = _fetch_eurostat_series(
        ("trng_lfse_01",),
        {"sex": "T", "age": "Y55-64", "unit": "PC"},
        "training_rate_55_64_pct",
        start_yr,
        end_yr,
    )

    countries_df = pd.DataFrame([
        {
            "geo_code": k,
            "iso3_code": v[0],
            "country_name": v[1],
            "group_category": v[2],
            "is_eu27": v[3],
            "is_focus_6": v[4],
        }
        for k, v in COUNTRIES.items()
    ])
    years_df = pd.DataFrame({"year": range(start_yr, end_yr + 1)})
    scaffold = countries_df.assign(_k=1).merge(years_df.assign(_k=1), on="_k").drop(columns=["_k"])

    for sub in (dig_55, dig_25, nurses_df, docs_df, tfr_df, beds_eu, emp_df, trng_df):
        if not sub.empty:
            scaffold = pd.merge(scaffold, sub, on=["geo_code", "year"], how="left")

    for col in EXPECTED_VALUE_COLS:
        if col not in scaffold.columns:
            scaffold[col] = np.nan
    for col in SOURCE_COLS:
        if col not in scaffold.columns:
            scaffold[col] = "Missing"

    scaffold["dig_skills_series_break"] = np.where(
        scaffold["year"] < 2021,
        "pre_2021_legacy_break",
        "post_2021_digcomp_2_0",
    )
    scaffold["digital_age_gap_pp"] = scaffold["dig_skills_25_54_pct"] - scaffold["dig_skills_55_74_pct"]

    eu27_members = scaffold[scaffold["is_eu27"] == True]
    numeric_cols = [c for c in EXPECTED_VALUE_COLS if c in eu27_members.columns]
    eu27_avg = eu27_members.groupby("year", as_index=False)[numeric_cols].mean()
    eu27_avg["geo_code"] = "EU27_AVG"
    eu27_avg["iso3_code"] = "EU27"
    eu27_avg["country_name"] = "EU-27 Average"
    eu27_avg["group_category"] = "Benchmark Aggregate"
    eu27_avg["is_eu27"] = True
    eu27_avg["is_focus_6"] = True
    eu27_avg["dig_skills_series_break"] = np.where(
        eu27_avg["year"] < 2021,
        "pre_2021_legacy_break",
        "post_2021_digcomp_2_0",
    )

    for src_col in SOURCE_COLS:
        src_by_yr = eu27_members.groupby("year")[src_col].apply(_summarize_eu27_source)
        eu27_avg[src_col] = eu27_avg["year"].map(src_by_yr).fillna("Missing")

    out = pd.concat([scaffold, eu27_avg], ignore_index=True)
    return out.sort_values(["geo_code", "year"]).reset_index(drop=True)


def export_ch5_artifacts(df: pd.DataFrame) -> None:
    """Write raw, processed, codebook, latest cross-section, and 6-unit comparison files."""
    ensure_directories()
    df.to_csv(DIR_RAW / "ch5_tech_health_raw.csv", index=False)
    df.to_csv(DIR_WRANGLE / "ch5_tech_health_panel.csv", index=False)

    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"],
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(df.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch5_tech_health_codebook.csv", index=False)

    md_lines = [
        "# Chapter 5 Technological & Healthcare Workforce Ageing Variable Codebook",
        "",
        "- **Dataset:** `02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv`",
        "- **Generator Script:** `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py`",
        f"- **Retrieval Timestamp (UTC):** `{RETRIEVAL_TIMESTAMP}`",
        "- **Coverage:** Italy, Germany, United States, Japan, France, EU-27 Average & comparators, 2010–2024",
        "",
        "| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for _, row in cb_df.iterrows():
        md_lines.append(
            f"| `{row['variable_name']}` | {row['institution_database']} | `{row['indicator_code']}` | {row['description']} | {row['unit']} |"
        )
    (DIR_WRANGLE / "ch5_tech_health_codebook.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    latest_df = (
        df[df["year"].between(2020, 2024)]
        .sort_values("year")
        .groupby("geo_code", as_index=False)
        .last()
    )
    latest_df.to_csv(DIR_OUTPUTS / "ch5_tech_health_cross_section_latest.csv", index=False)

    focus_ts = df[df["is_focus_6"] == True].copy()
    focus_ts.to_csv(DIR_OUTPUTS / "ch5_focus6_health_fertility_panel.csv", index=False)


if __name__ == "__main__":
    panel_df = build_ch5_panel(START_YEAR, END_YEAR)
    export_ch5_artifacts(panel_df)
    focus_check = panel_df[panel_df["is_focus_6"] == True]
    print(
        focus_check.groupby("iso3_code")[["nurses_per_100k", "doctors_per_100k", "fertility_rate_tfr"]]
        .count()
        .to_string()
    )
    print("\nProvenance counts (IT):")
    print(
        panel_df[panel_df["geo_code"] == "IT"][SOURCE_COLS]
        .apply(lambda s: s.value_counts(dropna=False))
        .to_string()
    )