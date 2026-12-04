"""
Chapter 3: Ageing Populations - Regional and Global Perspectives (EU & OECD)
Script: 05_Scripts/01_ch3_eu_oecd_macro_ingestion_1.0.4.py
Purpose: Ingest, harmonize, and compare demographic, fiscal, quality-of-life,
         mortality, and chronic morbidity indicators across EU-27 and OECD nations.
         Exports standalone World Bank-standard figures with complete annotations
         and full institutional source provenance credited to Marco Crapanzano.
"""

from datetime import datetime, timezone
from pathlib import Path
import requests
import numpy as np
import pandas as pd
import wbgapi as wb
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from wb_style_viz import WB_PALETTE, MAJOR_NATIONS, apply_wb_theme, add_wb_header_and_footer

try:
    import eurostat
    HAS_EUROSTAT = True
except ImportError:
    HAS_EUROSTAT = False

# -------------------------------------------------------------------------
# 1. REPOSITORY DIRECTORY SETUP
# -------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DIR_RAW = BASE_DIR / "01_Data" / "ch3_eu_oecd"
DIR_WRANGLE = BASE_DIR / "02_Data_Wrangle"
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


def export_provenance_codebook(df: pd.DataFrame):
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
        "- **Dataset:** `02_Data_Wrangle/ch3_eu_oecd_macro_panel.csv`",
        "- **Generator Script:** `05_Scripts/01_ch3_eu_oecd_macro_ingestion_1.0.4.py`",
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


def generate_comparative_outputs(df: pd.DataFrame):
    """Generate standalone World Bank-standard figures with complete annotations."""
    apply_wb_theme()

    # Remove deprecated dual-panel trajectory file if present from v1.0.3
    old_combined_traj = DIR_OUTPUTS / "fig_ch3_dependency_vs_debt_trajectories.png"
    if old_combined_traj.exists():
        old_combined_traj.unlink()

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

    # =========================================================================
    # FIGURE 1: CROSS-SECTIONAL BUBBLE SCATTER (MAJOR NATIONS ONLY)
    # =========================================================================
    sub_debt = latest_df[
        latest_df["iso3"].isin(MAJOR_NATIONS)
    ].dropna(subset=["dependency_ratio_total", "debt_to_gdp_harmonized"]).copy()

    fig, ax = plt.subplots(figsize=(11.5, 7.6))

    med_dep = sub_debt["dependency_ratio_total"].median()
    med_debt = sub_debt["debt_to_gdp_harmonized"].median()
    ax.axvline(med_dep, color="#CBD5E0", linestyle=":", linewidth=1.1, zorder=1)
    ax.axhline(med_debt, color="#CBD5E0", linestyle=":", linewidth=1.1, zorder=1)
    ax.text(med_dep + 0.3, 224, f"Major-Nations Median Dependency ({med_dep:.1f}%)", fontsize=8.5, color="#718096")
    ax.text(40.5, med_debt + 3.0, f"Median Debt ({med_debt:.1f}% GDP)", fontsize=8.5, color="#718096")

    for bloc in ["EU & OECD", "OECD Only (Non-EU)", "EU Only (Non-OECD)"]:
        grp = sub_debt[(sub_debt["bloc_group"] == bloc) & (sub_debt["iso3"] != "ITA")]
        if not grp.empty:
            ax.scatter(
                grp["dependency_ratio_total"],
                grp["debt_to_gdp_harmonized"],
                s=grp["pop_retired_65plus_pct"] * 13,
                c=WB_PALETTE[bloc],
                alpha=0.85,
                edgecolors="white",
                linewidth=0.9,
                zorder=3
            )

    ita_row = sub_debt[sub_debt["iso3"] == "ITA"]
    if not ita_row.empty:
        ax.scatter(
            ita_row["dependency_ratio_total"],
            ita_row["debt_to_gdp_harmonized"],
            s=ita_row["pop_retired_65plus_pct"] * 15,
            c=WB_PALETTE["Italy Benchmark"],
            edgecolors="#1A202C",
            linewidth=1.5,
            zorder=5
        )

    # Zero-collision curated offsets for the 20 major nations
    label_offsets = {
        "JPN": (-8, -15), "GRC": (7, 4), "ITA": (8, 4), "USA": (7, 4),
        "FRA": (7, 4), "ESP": (-20, 6), "BEL": (-22, 6), "PRT": (8, 6),
        "GBR": (8, -10), "CAN": (7, 4), "DEU": (7, 5), "NLD": (-22, -10),
        "FIN": (7, -5), "SWE": (7, -5), "POL": (-18, 6), "AUS": (7, 5),
        "KOR": (7, -4), "ISR": (6, 5), "CHE": (-20, -10), "DNK": (7, -6)
    }

    for _, row in sub_debt.iterrows():
        iso = row["iso3"]
        dx, dy = label_offsets.get(iso, (6, 4))
        is_ita = (iso == "ITA")
        ax.annotate(
            iso,
            xy=(row["dependency_ratio_total"], row["debt_to_gdp_harmonized"]),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=9.5 if is_ita else 8.8,
            fontweight="bold",
            color=WB_PALETTE["Italy Benchmark"] if is_ita else WB_PALETTE["Text Dark"],
            arrowprops=dict(arrowstyle="-", color="#A0AEC0", lw=0.6) if abs(dx) > 12 or abs(dy) > 9 else None,
            zorder=6
        )

    legend_handles = [
        Line2D([0], [0], marker="o", color="w", label="Italy (Benchmark)",
               markerfacecolor=WB_PALETTE["Italy Benchmark"], markeredgecolor="#1A202C", markersize=9),
        Line2D([0], [0], marker="o", color="w", label="EU & OECD",
               markerfacecolor=WB_PALETTE["EU & OECD"], markersize=8.5),
        Line2D([0], [0], marker="o", color="w", label="OECD Only (Non-EU)",
               markerfacecolor=WB_PALETTE["OECD Only (Non-EU)"], markersize=8.5),
        Line2D([0], [0], marker="o", color="w", label="Bubble Size = Share Pop. 65+ (10% vs. 25%)",
               markerfacecolor="#CBD5E0", markeredgecolor="#718096", markersize=10),
    ]
    ax.legend(handles=legend_handles, loc="upper left", bbox_to_anchor=(0.0, 1.065), ncol=2, columnspacing=1.5)

    ax.set_xlabel("Total Age Dependency Ratio (% of Working-Age Population 15–64)")
    ax.set_ylabel("General Government Gross Debt (% of GDP)")
    ax.set_xlim(40, 72.5)
    ax.set_ylim(20, 236)
    ax.grid(axis="y", color=WB_PALETTE["Grid Gray"], linestyle="-", linewidth=0.7)

    add_wb_header_and_footer(
        fig, ax,
        title="Demographic Dependency and Sovereign Debt Burden (Major EU & OECD Economies)",
        subtitle="Total age dependency ratio vs. general government gross debt (% GDP), latest available 2020–2023; bubble size = population aged 65+",
        source_text="World Bank WDI (SP.POP.DPND, SP.POP.65UP.TO.ZS, GC.DOD.TOTL.GD.ZS) and IMF WEO (GGXWDG_NGDP)."
    )
    plt.subplots_adjust(left=0.07, right=0.97, top=0.82, bottom=0.10)
    plt.savefig(DIR_OUTPUTS / "fig_ch3_dependency_vs_debt.png")
    plt.close()

    # =========================================================================
    # FIGURE 2A (STANDALONE): OLD-AGE DEPENDENCY TRAJECTORY (2000-2023)
    # =========================================================================
    ts_df = df[df["year"].between(2000, 2023)].copy()
    eu_mean = ts_df[ts_df["is_eu27"]].groupby("year", as_index=False)[["dependency_ratio_old_age", "debt_to_gdp_harmonized"]].mean()

    peers = {
        "ITA": ("Italy", WB_PALETTE["Italy Benchmark"], 2.8, "-"),
        "JPN": ("Japan", "#2B6CB0", 1.9, "-"),
        "DEU": ("Germany", "#2F855A", 1.9, "-"),
        "FRA": ("France", "#805AD5", 1.7, "--"),
        "USA": ("United States", "#D69E2E", 1.7, "--"),
    }

    fig, ax = plt.subplots(figsize=(11, 6.8))
    for iso, (label, color, lw, ls) in peers.items():
        sub = ts_df[ts_df["iso3"] == iso]
        ax.plot(sub["year"], sub["dependency_ratio_old_age"], label=label, color=color, linewidth=lw, linestyle=ls)
        last_pt = sub.dropna(subset=["dependency_ratio_old_age"]).iloc[-1]
        ax.text(last_pt["year"] + 0.25, last_pt["dependency_ratio_old_age"], iso,
                fontsize=8.5, fontweight="bold", color=color, va="center")

    ax.plot(eu_mean["year"], eu_mean["dependency_ratio_old_age"], label="EU-27 Average", color="#1A202C", linewidth=2.1, linestyle=":")
    last_eu = eu_mean.iloc[-1]
    ax.text(last_eu["year"] + 0.25, last_eu["dependency_ratio_old_age"], "EU-27",
            fontsize=8.5, fontweight="bold", color="#1A202C", va="center")

    ax.set_ylabel("Old-Age Dependency Ratio (% Population 65+ / Working-Age 15–64)")
    ax.set_xlabel("Year")
    ax.set_xlim(2000, 2024.3)
    ax.grid(axis="y", color=WB_PALETTE["Grid Gray"], linewidth=0.7)
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.06), ncol=6)

    add_wb_header_and_footer(
        fig, ax,
        title="Old-Age Dependency Trajectory: Italy vs. G7 Peers & EU-27 Average (2000–2023)",
        subtitle="Ratio of population aged 65 and older to working-age population aged 15–64 (%)",
        source_text="World Bank World Development Indicators (SP.POP.DPND.OL)."
    )
    plt.subplots_adjust(left=0.07, right=0.95, top=0.83, bottom=0.10)
    plt.savefig(DIR_OUTPUTS / "fig_ch3_old_age_dependency_trajectory.png")
    plt.close()

    # =========================================================================
    # FIGURE 2B (STANDALONE): SOVEREIGN DEBT-TO-GDP TRAJECTORY (2000-2023)
    # =========================================================================
    fig, ax = plt.subplots(figsize=(11, 6.8))
    for iso, (label, color, lw, ls) in peers.items():
        sub = ts_df[ts_df["iso3"] == iso]
        ax.plot(sub["year"], sub["debt_to_gdp_harmonized"], label=label, color=color, linewidth=lw, linestyle=ls)
        last_pt = sub.dropna(subset=["debt_to_gdp_harmonized"]).iloc[-1]
        ax.text(last_pt["year"] + 0.25, last_pt["debt_to_gdp_harmonized"], iso,
                fontsize=8.5, fontweight="bold", color=color, va="center")

    ax.plot(eu_mean["year"], eu_mean["debt_to_gdp_harmonized"], label="EU-27 Average", color="#1A202C", linewidth=2.1, linestyle=":")
    last_eu_d = eu_mean.iloc[-1]
    ax.text(last_eu_d["year"] + 0.25, last_eu_d["debt_to_gdp_harmonized"], "EU-27",
            fontsize=8.5, fontweight="bold", color="#1A202C", va="center")

    ax.set_ylabel("General Government Gross Debt (% of GDP)")
    ax.set_xlabel("Year")
    ax.set_xlim(2000, 2024.3)
    ax.grid(axis="y", color=WB_PALETTE["Grid Gray"], linewidth=0.7)
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.06), ncol=6)

    add_wb_header_and_footer(
        fig, ax,
        title="Sovereign Debt-to-GDP Trajectory: Italy vs. G7 Peers & EU-27 Average (2000–2023)",
        subtitle="General government gross debt as a percentage of Gross Domestic Product (%)",
        source_text="IMF World Economic Outlook (GGXWDG_NGDP) and World Bank WDI (GC.DOD.TOTL.GD.ZS)."
    )
    plt.subplots_adjust(left=0.07, right=0.95, top=0.83, bottom=0.10)
    plt.savefig(DIR_OUTPUTS / "fig_ch3_sovereign_debt_trajectory.png")
    plt.close()

    # =========================================================================
    # FIGURE 3: DUMBBELL CHART WITH COMPLETE MORBIDITY GAP LABELS ON ALL 43 ROWS
    # =========================================================================
    hale_subset = latest_df.dropna(subset=["life_expectancy_birth", "healthy_life_expectancy_hale"]).sort_values(
        "life_expectancy_birth", ascending=True
    ).reset_index(drop=True)

    if not hale_subset.empty:
        fig, ax = plt.subplots(figsize=(10.5, 13.5))
        y_pos = np.arange(len(hale_subset))

        for idx, row in hale_subset.iterrows():
            is_ita = (row["iso3"] == "ITA")
            line_col = WB_PALETTE["Italy Benchmark"] if is_ita else "#A0AEC0"
            lw = 2.8 if is_ita else 1.5
            ax.hlines(y=idx, xmin=row["healthy_life_expectancy_hale"], xmax=row["life_expectancy_birth"],
                      color=line_col, linewidth=lw, zorder=2)

            # Annotate ALL 43 countries with their exact morbidity gap (+XX.Xy)
            gap = row["years_lived_with_morbidity_proxy"]
            ax.text(
                row["life_expectancy_birth"] + 0.30, idx,
                f"+{gap:.1f}y",
                va="center", fontsize=7.8,
                fontweight="bold" if is_ita else "normal",
                color=WB_PALETTE["Italy Benchmark"] if is_ita else WB_PALETTE["Text Muted"]
            )

        ax.scatter(hale_subset["healthy_life_expectancy_hale"], y_pos,
                   color=WB_PALETTE["OECD Only (Non-EU)"], s=40, label="Healthy Life Expectancy at Birth (HALE)", zorder=3)
        ax.scatter(hale_subset["life_expectancy_birth"], y_pos,
                   color=WB_PALETTE["EU & OECD"], s=40, label="Total Life Expectancy at Birth (LE)", zorder=3)

        ita_h = hale_subset[hale_subset["iso3"] == "ITA"]
        if not ita_h.empty:
            idx_ita = ita_h.index[0]
            ax.scatter(ita_h["healthy_life_expectancy_hale"], [idx_ita],
                       color=WB_PALETTE["Italy Benchmark"], s=72, zorder=4)
            ax.scatter(ita_h["life_expectancy_birth"], [idx_ita],
                       color=WB_PALETTE["Italy Benchmark"], s=72, zorder=4)

        ax.set_yticks(y_pos)
        ytick_labels = [f"{r['country_name']} ({r['iso3']})" for _, r in hale_subset.iterrows()]
        ax.set_yticklabels(ytick_labels, fontsize=8.3)
        for ticklabel, iso in zip(ax.get_yticklabels(), hale_subset["iso3"]):
            if iso == "ITA":
                ticklabel.set_color(WB_PALETTE["Italy Benchmark"])
                ticklabel.set_fontweight("bold")

        ax.set_xlabel("Years at Birth")
        ax.set_xlim(60, 87.5)
        ax.grid(axis="x", color=WB_PALETTE["Grid Gray"], linewidth=0.7)
        ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.035), ncol=2)

        add_wb_header_and_footer(
            fig, ax,
            title="Longevity vs. Years Lived in Suboptimal Health Across EU-27 & OECD",
            subtitle="Gap between Total Life Expectancy (LE) and Healthy Life Expectancy (HALE) at birth (latest available; all 43 economies annotated)",
            source_text="WHO Global Health Observatory (WHOSIS_000002) and World Bank WDI (SP.DYN.LE00.IN)."
        )
        plt.subplots_adjust(left=0.22, right=0.96, top=0.88, bottom=0.06)
        plt.savefig(DIR_OUTPUTS / "fig_ch3_le_vs_hale_gap.png")
        plt.close()

    # =========================================================================
    # FIGURE 4: HEALTHY LIFE SHARE VS. PREMATURE NCD MORTALITY (MAJOR NATIONS)
    # =========================================================================
    sub_health = latest_df[
        latest_df["iso3"].isin(MAJOR_NATIONS)
    ].dropna(subset=["healthy_life_share_pct", "chronic_ncd_mortality_30_70_pct"]).copy()

    if not sub_health.empty:
        fig, ax = plt.subplots(figsize=(11.5, 7.2))
        for bloc in ["EU & OECD", "OECD Only (Non-EU)", "EU Only (Non-OECD)"]:
            grp = sub_health[(sub_health["bloc_group"] == bloc) & (sub_health["iso3"] != "ITA")]
            if not grp.empty:
                ax.scatter(
                    grp["chronic_ncd_mortality_30_70_pct"],
                    grp["healthy_life_share_pct"],
                    s=80,
                    c=WB_PALETTE[bloc],
                    alpha=0.85,
                    edgecolors="white",
                    linewidth=0.8,
                    label=bloc,
                    zorder=3
                )

        ita_sh = sub_health[sub_health["iso3"] == "ITA"]
        if not ita_sh.empty:
            ax.scatter(
                ita_sh["chronic_ncd_mortality_30_70_pct"],
                ita_sh["healthy_life_share_pct"],
                s=120,
                c=WB_PALETTE["Italy Benchmark"],
                edgecolors="#1A202C",
                linewidth=1.4,
                label="Italy (Benchmark)",
                zorder=5
            )

        ncd_offsets = {
            "ITA": (6, 4), "JPN": (6, 4), "KOR": (6, -3), "ISR": (6, 4),
            "DNK": (6, 4), "GRC": (6, 4), "DEU": (6, -8), "FIN": (6, 4),
            "ESP": (6, -3), "BEL": (-20, -2), "PRT": (6, 4), "SWE": (6, 4),
            "CHE": (6, -8), "FRA": (6, -4), "NLD": (6, 4), "GBR": (6, -4),
            "AUS": (6, 4), "CAN": (6, 4), "POL": (6, 4), "USA": (6, 4)
        }

        for _, row in sub_health.iterrows():
            iso = row["iso3"]
            dx, dy = ncd_offsets.get(iso, (5, 4))
            is_ita = (iso == "ITA")
            ax.annotate(
                iso,
                xy=(row["chronic_ncd_mortality_30_70_pct"], row["healthy_life_share_pct"]),
                xytext=(dx, dy),
                textcoords="offset points",
                fontsize=9 if is_ita else 8.4,
                fontweight="bold",
                color=WB_PALETTE["Italy Benchmark"] if is_ita else WB_PALETTE["Text Dark"]
            )

        ax.set_xlabel("Premature Chronic NCD Mortality Rate, Ages 30–70 (%)")
        ax.set_ylabel("Healthy Life Expectancy Share (% of Total Life Expectancy)")
        ax.grid(axis="y", color=WB_PALETTE["Grid Gray"], linewidth=0.7)
        ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.06), ncol=3)

        add_wb_header_and_footer(
            fig, ax,
            title="Working-Age Chronic Disease Burden and Healthy Longevity Share (Major Economies)",
            subtitle="Premature mortality from cardiovascular, cancer, diabetes, or CRD (ages 30–70) vs. HALE as % of total life expectancy",
            source_text="World Bank WDI (SH.DYN.NCOM.ZS, SP.DYN.LE00.IN) and WHO Global Health Observatory (WHOSIS_000002)."
        )
        plt.subplots_adjust(left=0.07, right=0.97, top=0.83, bottom=0.10)
        plt.savefig(DIR_OUTPUTS / "fig_ch3_ncd_vs_healthy_share.png")
        plt.close()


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

    export_provenance_codebook(panel_clean)
    generate_comparative_outputs(panel_clean)
    print(f"Pipeline complete. 5 standalone World Bank-styled figures saved to: {DIR_OUTPUTS}")