"""
Chapter 3: Ageing Populations - Regional and Global Perspectives (EU & OECD)
Script: 05_Scripts/ch3_eu_oecd/01_ch3_eu_oecd_macro_ingestion_1.0.5.py
Author: Marco Crapanzano
Purpose: Pure data ingestion, harmonization, and institutional provenance tracking
         across EU-27 and OECD nations (2000–2024). All visualization is delegated
         to R (`03_Models/ch3_eu_oecd/03_ch3_eu_oecd_visualizations_1.0.0.R`).
"""

from datetime import datetime, timezone
from pathlib import Path
import requests
import numpy as np
import pandas as pd
import wbgapi as wb

try:
    import eurostat
    HAS_EUROSTAT = True
except ImportError:
    HAS_EUROSTAT = False

# -------------------------------------------------------------------------
# 1. REPOSITORY DIRECTORY SETUP
# -------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_RAW = BASE_DIR / "01_Data" / "ch3_eu_oecd"
DIR_WRANGLE = BASE_DIR / "02_Data_Wrangle" / "ch3_eu_oecd"
DIR_OUTPUTS = BASE_DIR / "04_Outputs" / "ch3_eu_oecd"

for d in [DIR_RAW, DIR_WRANGLE, DIR_OUTPUTS]:
    d.mkdir(parents=True, exist_ok=True)

RETRIEVAL_TIMESTAMP = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# -------------------------------------------------------------------------
# 2. COUNTRY GROUP DEFINITIONS (EU-27 & OECD-38 ISO3 CODES)
# -------------------------------------------------------------------------
EU_27 = {
    "AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA",
    "DEU", "GRC", "HUN", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT", "NLD",
    "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE"
}

OECD_38 = {
    "AUS", "AUT", "BEL", "CAN", "CHL", "COL", "CRI", "CZE", "DNK", "EST",
    "FIN", "FRA", "DEU", "GRC", "HUN", "ISL", "IRL", "ISR", "ITA", "JPN",
    "KOR", "LVA", "LTU", "LUX", "MEX", "NLD", "NZL", "NOR", "POL", "PRT",
    "SVK", "SVN", "ESP", "SWE", "CHE", "TUR", "GBR", "USA"
}

ISO2_TO_ISO3 = {
    "AT": "AUT", "BE": "BEL", "BG": "BGR", "HR": "HRV", "CY": "CYP",
    "CZ": "CZE", "DK": "DNK", "EE": "EST", "FI": "FIN", "FR": "FRA",
    "DE": "DEU", "EL": "GRC", "GR": "GRC", "HU": "HUN", "IE": "IRL",
    "IT": "ITA", "LV": "LVA", "LT": "LTU", "LU": "LUX", "MT": "MLT",
    "NL": "NLD", "PL": "POL", "PT": "PRT", "RO": "ROU", "SK": "SVK",
    "SI": "SVN", "ES": "ESP", "SE": "SWE", "NO": "NOR", "CH": "CHE",
    "IS": "ISL", "UK": "GBR", "TR": "TUR"
}

ALL_COUNTRIES = sorted(list(EU_27.union(OECD_38)))
START_YEAR = 2000
END_YEAR = 2024

WB_INDICATORS = {
    "SP.POP.TOTL": "pop_total",
    "SP.DYN.CBRT.IN": "birth_rate_crude",
    "SP.DYN.CDRT.IN": "death_rate_crude",
    "SP.POP.1564.TO.ZS": "pop_working_age_pct",
    "SP.POP.65UP.TO.ZS": "pop_retired_65plus_pct",
    "SP.POP.0014.TO.ZS": "pop_under_work_age_pct",
    "SP.POP.DPND": "dependency_ratio_total",
    "SP.POP.DPND.OL": "dependency_ratio_old_age",
    "NY.GDP.MKTP.CD": "gdp_current_usd",
    "NY.GDP.PCAP.PP.KD": "gdp_per_capita_ppp_const",
    "GC.DOD.TOTL.GD.ZS": "central_gov_debt_pct_gdp",
    "SP.DYN.LE00.IN": "life_expectancy_birth",
    "SP.DYN.IMRT.IN": "infant_mortality_rate",
    "SP.DYN.AMRT.MA": "adult_mortality_male",
    "SP.DYN.AMRT.FE": "adult_mortality_female",
    "SH.STA.BRTW.ZS": "infant_low_birthweight_pct",
    "SH.DYN.NCOM.ZS": "chronic_ncd_mortality_30_70_pct"
}

CODEBOOK_ENTRIES = [
    ("iso3", "ISO 3166-1 alpha-3", "ISO3", "Country identifier code", "Identifier"),
    ("country_name", "World Bank Economy Metadata", "wb.economy.list()", "Official country name", "String"),
    ("year", "Panel Time Index", "2000-2024", "Calendar observation year", "Year"),
    ("bloc_group", "Marco Crapanzano Classification", "EU_27 / OECD_38", "Institutional membership category", "Category"),
    ("is_eu27", "European Union", "EU-27", "Boolean indicator for EU-27 member state", "Boolean"),
    ("is_oecd", "OECD", "OECD-38", "Boolean indicator for OECD member state", "Boolean"),
    ("pop_total", "World Bank WDI", "SP.POP.TOTL", "Total population", "Persons"),
    ("birth_rate_crude", "World Bank WDI", "SP.DYN.CBRT.IN", "Birth rate, crude", "Per 1,000 people"),
    ("death_rate_crude", "World Bank WDI", "SP.DYN.CDRT.IN", "Death rate, crude", "Per 1,000 people"),
    ("pop_working_age_pct", "World Bank WDI", "SP.POP.1564.TO.ZS", "Population ages 15-64 (% of total)", "Percent (%)"),
    ("pop_retired_65plus_pct", "World Bank WDI", "SP.POP.65UP.TO.ZS", "Population ages 65 and above (% of total)", "Percent (%)"),
    ("pop_under_work_age_pct", "World Bank WDI", "SP.POP.0014.TO.ZS", "Population ages 0-14 (% of total)", "Percent (%)"),
    ("dependency_ratio_total", "World Bank WDI", "SP.POP.DPND", "Age dependency ratio (% of working-age population)", "Percent (%)"),
    ("dependency_ratio_old_age", "World Bank WDI", "SP.POP.DPND.OL", "Age dependency ratio, old (% of working-age population)", "Percent (%)"),
    ("gdp_current_usd", "World Bank WDI", "NY.GDP.MKTP.CD", "Gross Domestic Product (current US$)", "Current USD"),
    ("gdp_per_capita_ppp_const", "World Bank WDI", "NY.GDP.PCAP.PP.KD", "GDP per capita, PPP (constant 2021 international $)", "Constant 2021 Intl $"),
    ("central_gov_debt_pct_gdp", "World Bank WDI", "GC.DOD.TOTL.GD.ZS", "Central government debt, total (% of GDP)", "Percent of GDP (%)"),
    ("imf_gen_gov_debt_pct_gdp", "IMF World Economic Outlook (WEO)", "GGXWDG_NGDP", "General government gross debt (% of GDP)", "Percent of GDP (%)"),
    ("debt_to_gdp_harmonized", "IMF WEO & World Bank WDI", "GGXWDG_NGDP / GC.DOD.TOTL.GD.ZS", "Harmonized sovereign debt (% of GDP; IMF primary, WB fallback)", "Percent of GDP (%)"),
    ("debt_source_provenance", "Marco Crapanzano Audit Metadata", "Provenance Tag", "Exact institutional source for debt_to_gdp_harmonized per row", "String"),
    ("life_expectancy_birth", "World Bank WDI", "SP.DYN.LE00.IN", "Life expectancy at birth, total", "Years"),
    ("healthy_life_expectancy_hale", "WHO Global Health Observatory (GHO)", "WHOSIS_000002", "Healthy life expectancy (HALE) at birth, both sexes", "Years"),
    ("infant_mortality_rate", "World Bank WDI", "SP.DYN.IMRT.IN", "Mortality rate, infant", "Per 1,000 live births"),
    ("adult_mortality_male", "World Bank WDI", "SP.DYN.AMRT.MA", "Mortality rate, adult, male (ages 15-60)", "Per 1,000 male adults"),
    ("adult_mortality_female", "World Bank WDI", "SP.DYN.AMRT.FE", "Mortality rate, adult, female (ages 15-60)", "Per 1,000 female adults"),
    ("infant_low_birthweight_pct", "World Bank WDI", "SH.STA.BRTW.ZS", "Low-birthweight babies (% of births)", "Percent (%)"),
    ("chronic_ncd_mortality_30_70_pct", "World Bank WDI / WHO", "SH.DYN.NCOM.ZS", "Mortality from CVD, cancer, diabetes or CRD between exact ages 30 and 70", "Percent (%)"),
    ("eu_chronic_morbidity_pct", "Eurostat EU-SILC", "hlth_silc_04", "People having a long-standing illness or health problem (16+, total)", "Percent (%)"),
    ("eu_healthy_life_years_birth", "Eurostat Health Expectancy", "hlth_hlye (HLY_0)", "Healthy life years in absolute value at birth, total", "Years"),
    ("years_lived_with_morbidity_proxy", "Derived (World Bank WDI & WHO GHO)", "SP.DYN.LE00.IN - WHOSIS_000002", "Expected years lived in suboptimal health (LE minus HALE)", "Years"),
    ("healthy_life_share_pct", "Derived (WHO GHO & World Bank WDI)", "(WHOSIS_000002 / SP.DYN.LE00.IN) * 100", "Share of total life expectancy spent in full health", "Percent (%)"),
    ("gdp_pc_growth_pct", "Derived (World Bank WDI)", "pct_change(NY.GDP.PCAP.PP.KD)", "Annual real GDP per capita growth rate (PPP constant)", "Percent (%)"),
]


def fetch_world_bank_data(countries: list, indicators: dict, start_yr: int, end_yr: int) -> pd.DataFrame:
    print(f"Fetching {len(indicators)} World Bank indicators for {len(countries)} countries ({start_yr}-{end_yr})...")
    df_raw = wb.data.DataFrame(
        list(indicators.keys()),
        economy=countries,
        time=range(start_yr, end_yr + 1),
        labels=False,
        numericTimeKeys=True
    ).reset_index()

    df_melted = df_raw.melt(id_vars=["economy", "series"], var_name="year", value_name="value")
    df_melted["series_name"] = df_melted["series"].map(indicators)
    df_panel = (
        df_melted.pivot_table(index=["economy", "year"], columns="series_name", values="value")
        .reset_index()
        .rename(columns={"economy": "iso3"})
    )
    df_panel["year"] = df_panel["year"].astype(int)
    return df_panel


def fetch_who_hale(countries: list) -> pd.DataFrame:
    print("Fetching WHO Healthy Life Expectancy (HALE - WHOSIS_000002)...")
    url = "https://ghoapi.azureedge.net/api/WHOSIS_000002?$filter=Dim1 eq 'SEX_BTSX'"
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    records = resp.json().get("value", [])

    df_who = pd.DataFrame(records)
    if df_who.empty:
        return pd.DataFrame(columns=["iso3", "year", "healthy_life_expectancy_hale"])

    df_who = df_who[df_who["SpatialDim"].isin(countries)].copy()
    df_who["year"] = pd.to_numeric(df_who["TimeDim"], errors="coerce")
    df_who["healthy_life_expectancy_hale"] = pd.to_numeric(df_who["NumericValue"], errors="coerce")
    df_who = (
        df_who[["SpatialDim", "year", "healthy_life_expectancy_hale"]]
        .dropna()
        .rename(columns={"SpatialDim": "iso3"})
    )
    df_who["year"] = df_who["year"].astype(int)
    return df_who.groupby(["iso3", "year"], as_index=False)["healthy_life_expectancy_hale"].mean()


def fetch_imf_weo_debt(countries: list, start_yr: int, end_yr: int) -> pd.DataFrame:
    print("Fetching IMF WEO General Government Gross Debt (% of GDP - GGXWDG_NGDP)...")
    url = "https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP"
    try:
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        values_dict = resp.json().get("values", {}).get("GGXWDG_NGDP", {})

        rows = []
        for iso3, year_map in values_dict.items():
            if iso3 in countries:
                for yr_str, val in year_map.items():
                    yr = int(yr_str)
                    if start_yr <= yr <= end_yr and val is not None:
                        rows.append({"iso3": iso3, "year": yr, "imf_gen_gov_debt_pct_gdp": float(val)})
        return pd.DataFrame(rows)
    except Exception as exc:
        print(f"Warning: IMF DataMapper API fetch failed ({exc}). Continuing without IMF debt.")
        return pd.DataFrame(columns=["iso3", "year", "imf_gen_gov_debt_pct_gdp"])


def fetch_eurostat_morbidity_hly(start_yr: int, end_yr: int) -> pd.DataFrame:
    if not HAS_EUROSTAT:
        print("Info: 'eurostat' package not installed. Skipping EU-SILC pull.")
        return pd.DataFrame(columns=["iso3", "year", "eu_chronic_morbidity_pct", "eu_healthy_life_years_birth"])

    print("Fetching Eurostat EU-SILC Chronic Morbidity (hlth_silc_04) & Healthy Life Years (hlth_hlye)...")
    merged_eu = pd.DataFrame(columns=["iso3", "year"])

    try:
        df_morb = eurostat.get_data_df("hlth_silc_04", flags=False)
        if df_morb is not None and not df_morb.empty:
            geo_col = [c for c in df_morb.columns if "geo" in c.lower()][0]
            for col, val in [("sex", "T"), ("age", "Y_GE16"), ("wstatus", "POP"), ("quant_inc", "TOTAL"), ("unit", "PC")]:
                if col in df_morb.columns:
                    df_morb = df_morb[df_morb[col] == val]

            year_cols = [c for c in df_morb.columns if str(c).isdigit() and start_yr <= int(c) <= end_yr]
            df_morb_long = df_morb.melt(
                id_vars=[geo_col], value_vars=year_cols, var_name="year", value_name="eu_chronic_morbidity_pct"
            )
            df_morb_long["iso3"] = df_morb_long[geo_col].map(ISO2_TO_ISO3)
            df_morb_long["year"] = df_morb_long["year"].astype(int)
            df_morb_long["eu_chronic_morbidity_pct"] = pd.to_numeric(df_morb_long["eu_chronic_morbidity_pct"], errors="coerce")
            merged_eu = (
                df_morb_long.dropna(subset=["iso3", "eu_chronic_morbidity_pct"])[["iso3", "year", "eu_chronic_morbidity_pct"]]
                .groupby(["iso3", "year"], as_index=False)["eu_chronic_morbidity_pct"]
                .mean()
            )
    except Exception as exc:
        print(f"Warning: Eurostat hlth_silc_04 fetch failed ({exc}).")

    try:
        df_hly = eurostat.get_data_df("hlth_hlye", flags=False)
        if df_hly is not None and not df_hly.empty:
            geo_col = [c for c in df_hly.columns if "geo" in c.lower()][0]
            for col, val in [("sex", "T"), ("indic_he", "HLY_0"), ("unit", "YR")]:
                if col in df_hly.columns:
                    df_hly = df_hly[df_hly[col] == val]

            year_cols = [c for c in df_hly.columns if str(c).isdigit() and start_yr <= int(c) <= end_yr]
            df_hly_long = df_hly.melt(
                id_vars=[geo_col], value_vars=year_cols, var_name="year", value_name="eu_healthy_life_years_birth"
            )
            df_hly_long["iso3"] = df_hly_long[geo_col].map(ISO2_TO_ISO3)
            df_hly_long["year"] = df_hly_long["year"].astype(int)
            df_hly_long["eu_healthy_life_years_birth"] = pd.to_numeric(df_hly_long["eu_healthy_life_years_birth"], errors="coerce")
            df_hly_clean = (
                df_hly_long.dropna(subset=["iso3", "eu_healthy_life_years_birth"])[["iso3", "year", "eu_healthy_life_years_birth"]]
                .groupby(["iso3", "year"], as_index=False)["eu_healthy_life_years_birth"]
                .mean()
            )
            merged_eu = df_hly_clean if merged_eu.empty else pd.merge(merged_eu, df_hly_clean, on=["iso3", "year"], how="outer")
    except Exception as exc:
        print(f"Warning: Eurostat hlth_hlye fetch failed ({exc}).")

    return merged_eu


def enrich_and_wrangle(df_wb: pd.DataFrame, df_who: pd.DataFrame, df_imf: pd.DataFrame, df_eu: pd.DataFrame) -> pd.DataFrame:
    df = pd.merge(df_wb, df_who, on=["iso3", "year"], how="left")
    if not df_imf.empty:
        df = pd.merge(df, df_imf, on=["iso3", "year"], how="left")
    if not df_eu.empty:
        df = pd.merge(df, df_eu, on=["iso3", "year"], how="left")

    econ_meta = {e["id"]: e["value"] for e in wb.economy.list()}
    df["country_name"] = df["iso3"].map(econ_meta)

    df["is_eu27"] = df["iso3"].isin(EU_27)
    df["is_oecd"] = df["iso3"].isin(OECD_38)
    df["bloc_group"] = np.select(
        [df["is_eu27"] & df["is_oecd"], df["is_eu27"], df["is_oecd"]],
        ["EU & OECD", "EU Only (Non-OECD)", "OECD Only (Non-EU)"],
        default="Other"
    )

    if "imf_gen_gov_debt_pct_gdp" in df.columns:
        df["debt_to_gdp_harmonized"] = df["imf_gen_gov_debt_pct_gdp"].fillna(df["central_gov_debt_pct_gdp"])
        df["debt_source_provenance"] = np.select(
            [df["imf_gen_gov_debt_pct_gdp"].notna(), df["central_gov_debt_pct_gdp"].notna()],
            ["IMF WEO (GGXWDG_NGDP)", "World Bank WDI (GC.DOD.TOTL.GD.ZS)"],
            default="Missing"
        )
    else:
        df["debt_to_gdp_harmonized"] = df["central_gov_debt_pct_gdp"]
        df["debt_source_provenance"] = np.where(
            df["central_gov_debt_pct_gdp"].notna(), "World Bank WDI (GC.DOD.TOTL.GD.ZS)", "Missing"
        )

    df["pop_working_age_abs"] = df["pop_total"] * (df["pop_working_age_pct"] / 100.0)
    df["pop_retired_65plus_abs"] = df["pop_total"] * (df["pop_retired_65plus_pct"] / 100.0)
    df["pop_under_work_age_abs"] = df["pop_total"] * (df["pop_under_work_age_pct"] / 100.0)

    df["years_lived_with_morbidity_proxy"] = df["life_expectancy_birth"] - df["healthy_life_expectancy_hale"]
    df["healthy_life_share_pct"] = (df["healthy_life_expectancy_hale"] / df["life_expectancy_birth"]) * 100.0
    df["adult_mortality_avg"] = df[["adult_mortality_male", "adult_mortality_female"]].mean(axis=1)

    df = df.sort_values(["iso3", "year"]).reset_index(drop=True)
    df["gdp_pc_growth_pct"] = df.groupby("iso3")["gdp_per_capita_ppp_const"].pct_change(fill_method=None) * 100.0
    df["old_age_dep_change"] = df.groupby("iso3")["dependency_ratio_old_age"].diff()

    front_cols = ["iso3", "country_name", "year", "bloc_group", "is_eu27", "is_oecd"]
    other_cols = [c for c in df.columns if c not in front_cols]
    return df[front_cols + other_cols]


def export_provenance_codebook_and_summaries(df: pd.DataFrame):
    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"]
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(df.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch3_eu_oecd_codebook.csv", index=False)

    md_lines = [
        "# Chapter 3 Macro-Panel Variable & Source Provenance Codebook",
        "",
        "- **Dataset:** `02_Data_Wrangle/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv`",
        "- **Generator Script:** `05_Scripts/ch3_eu_oecd/01_ch3_eu_oecd_macro_ingestion_1.0.5.py`",
        f"- **Retrieval Timestamp (UTC):** `{RETRIEVAL_TIMESTAMP}`",
        "- **Coverage:** 43 EU-27 and OECD-38 economies, 2000–2024",
        "",
        "| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |",
        "| :--- | :--- | :--- | :--- | :--- |"
    ]
    for _, r in cb_df.iterrows():
        md_lines.append(
            f"| `{r['variable_name']}` | {r['institution_database']} | `{r['indicator_code']}` | {r['description']} | {r['unit']} |"
        )
    (DIR_WRANGLE / "ch3_eu_oecd_codebook.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    latest_df = (
        df[df["year"].between(2020, 2023)]
        .sort_values("year")
        .groupby("iso3", as_index=False)
        .last()
    )
    eu_summary = df[df["is_eu27"]].groupby("year").mean(numeric_only=True).add_prefix("EU27_mean_")
    oecd_summary = df[df["is_oecd"]].groupby("year").mean(numeric_only=True).add_prefix("OECD_mean_")
    italy_df = df[df["iso3"] == "ITA"].set_index("year").select_dtypes(include=[np.number]).add_prefix("ITA_")

    bloc_trends = pd.concat([eu_summary, oecd_summary, italy_df], axis=1).reset_index()
    bloc_trends.to_csv(DIR_OUTPUTS / "ch3_eu_oecd_italy_time_trends.csv", index=False)
    latest_df.to_csv(DIR_OUTPUTS / "ch3_eu_oecd_cross_section_latest.csv", index=False)


if __name__ == "__main__":
    wb_raw = fetch_world_bank_data(ALL_COUNTRIES, WB_INDICATORS, START_YEAR, END_YEAR)
    wb_raw.to_csv(DIR_RAW / "wb_eu_oecd_raw.csv", index=False)

    who_raw = fetch_who_hale(ALL_COUNTRIES)
    who_raw.to_csv(DIR_RAW / "who_hale_raw.csv", index=False)

    imf_raw = fetch_imf_weo_debt(ALL_COUNTRIES, START_YEAR, END_YEAR)
    imf_raw.to_csv(DIR_RAW / "imf_weo_debt_raw.csv", index=False)

    eu_raw = fetch_eurostat_morbidity_hly(START_YEAR, END_YEAR)
    if not eu_raw.empty:
        eu_raw.to_csv(DIR_RAW / "eurostat_silc_hly_raw.csv", index=False)

    panel_clean = enrich_and_wrangle(wb_raw, who_raw, imf_raw, eu_raw)
    panel_clean.to_csv(DIR_WRANGLE / "ch3_eu_oecd_macro_panel.csv", index=False)

    export_provenance_codebook_and_summaries(panel_clean)
    print(f"Ingestion & provenance complete. Clean panel saved to: {DIR_WRANGLE}")