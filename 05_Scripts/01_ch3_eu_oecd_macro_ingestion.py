"""
Chapter 3: Ageing Populations - Regional and Global Perspectives (EU & OECD)
Script: 05_Scripts/01_ch3_eu_oecd_macro_ingestion.py
Purpose: Ingest, harmonize, and compare demographic, fiscal, quality-of-life,
         mortality, and chronic morbidity indicators across EU-27 and OECD nations.
"""

import os
from pathlib import Path
import requests
import numpy as np
import pandas as pd
import wbgapi as wb
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------------------------------------------------
# 1. REPOSITORY DIRECTORY SETUP (Aligned with README.md)
# -------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DIR_RAW = BASE_DIR / "01_Data" / "ch3_eu_oecd"
DIR_WRANGLE = BASE_DIR / "02_Data_Wrangle"
DIR_OUTPUTS = BASE_DIR / "04_Outputs" / "ch3_eu_oecd"

for d in [DIR_RAW, DIR_WRANGLE, DIR_OUTPUTS]:
    d.mkdir(parents=True, exist_ok=True)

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

ALL_COUNTRIES = sorted(list(EU_27.union(OECD_38)))
START_YEAR = 2000
END_YEAR = 2024

# -------------------------------------------------------------------------
# 3. WORLD BANK WDI INDICATOR MAPPING
# -------------------------------------------------------------------------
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
    "SH.STA.BRTW.ZS": "infant_low_birthweight_pct",  # Infant morbidity proxy
    "SH.DYN.NCOM.ZS": "chronic_ncd_mortality_30_70_pct"  # Chronic disease burden
}


def fetch_world_bank_data(countries: list, indicators: dict, start_yr: int, end_yr: int) -> pd.DataFrame:
    """Pull panel data from World Bank WDI API and reshape to long country-year format."""
    print(f"Fetching {len(indicators)} World Bank indicators for {len(countries)} countries ({start_yr}-{end_yr})...")
    df_raw = wb.data.DataFrame(
        list(indicators.keys()),
        economy=countries,
        time=range(start_yr, end_yr + 1),
        labels=False,
        numericTimeKeys=True
    )
    # Reset index: levels are typically ('economy', 'series')
    df_raw = df_raw.reset_index()
    df_melted = df_raw.melt(
        id_vars=["economy", "series"],
        var_name="year",
        value_name="value"
    )
    df_melted["series_name"] = df_melted["series"].map(indicators)
    df_panel = df_melted.pivot_table(
        index=["economy", "year"],
        columns="series_name",
        values="value"
    ).reset_index()

    df_panel.rename(columns={"economy": "iso3"}, inplace=True)
    df_panel["year"] = df_panel["year"].astype(int)
    return df_panel


def fetch_who_hale(countries: list) -> pd.DataFrame:
    """Pull Healthy Life Expectancy (HALE) at birth (both sexes) from WHO GHO OData API."""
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
    df_who = df_who[["SpatialDim", "year", "healthy_life_expectancy_hale"]].dropna()
    df_who.rename(columns={"SpatialDim": "iso3"}, inplace=True)
    df_who["year"] = df_who["year"].astype(int)
    return df_who.groupby(["iso3", "year"], as_index=False)["healthy_life_expectancy_hale"].mean()


def enrich_and_wrangle(df_wb: pd.DataFrame, df_who: pd.DataFrame) -> pd.DataFrame:
    """Merge sources, add bloc flags, absolute population counts, and derived morbidity proxies."""
    df = pd.merge(df_wb, df_who, on=["iso3", "year"], how="left")

    # Country names via World Bank economy metadata
    econ_meta = {e["id"]: e["value"] for e in wb.economy.list()}
    df["country_name"] = df["iso3"].map(econ_meta)

    # Bloc classification
    df["is_eu27"] = df["iso3"].isin(EU_27)
    df["is_oecd"] = df["iso3"].isin(OECD_38)
    df["bloc_group"] = np.select(
        [df["is_eu27"] & df["is_oecd"], df["is_eu27"], df["is_oecd"]],
        ["EU & OECD", "EU Only (Non-OECD)", "OECD Only (Non-EU)"],
        default="Other"
    )

    # Absolute population counts from shares
    df["pop_working_age_abs"] = df["pop_total"] * (df["pop_working_age_pct"] / 100.0)
    df["pop_retired_65plus_abs"] = df["pop_total"] * (df["pop_retired_65plus_pct"] / 100.0)
    df["pop_under_work_age_abs"] = df["pop_total"] * (df["pop_under_work_age_pct"] / 100.0)

    # Derived Morbidity & Quality-of-Life Gap Metrics
    # Years Lived in Poor Health = Total Life Expectancy - Healthy Life Expectancy (HALE)
    df["years_lived_with_morbidity_proxy"] = df["life_expectancy_birth"] - df["healthy_life_expectancy_hale"]
    df["healthy_life_share_pct"] = (df["healthy_life_expectancy_hale"] / df["life_expectancy_birth"]) * 100.0

    # Average Adult Mortality Rate (mean of male & female per 1,000)
    df["adult_mortality_avg"] = df[["adult_mortality_male", "adult_mortality_female"]].mean(axis=1)

    # Reorder columns logically
    front_cols = ["iso3", "country_name", "year", "bloc_group", "is_eu27", "is_oecd"]
    other_cols = [c for c in df.columns if c not in front_cols]
    return df[front_cols + other_cols].sort_values(["iso3", "year"]).reset_index(drop=True)


def generate_comparative_outputs(df: pd.DataFrame):
    """Create summary cross-sectional table (latest available year) and comparative plots."""
    # Latest valid observation per country (e.g., 2022/2023)
    latest_df = (
        df[df["year"].between(2020, 2023)]
        .sort_values("year")
        .groupby("iso3", as_index=False)
        .last()
    )

    # 1. Bloc Summary Statistics Table (EU-27 vs OECD-38 vs Italy benchmark)
    eu_summary = df[df["is_eu27"]].groupby("year").mean(numeric_only=True).add_prefix("EU27_mean_")
    oecd_summary = df[df["is_oecd"]].groupby("year").mean(numeric_only=True).add_prefix("OECD_mean_")
    italy_df = df[df["iso3"] == "ITA"].set_index("year").select_dtypes(include=[np.number]).add_prefix("ITA_")

    bloc_trends = pd.concat([eu_summary, oecd_summary, italy_df], axis=1).reset_index()
    bloc_trends.to_csv(DIR_OUTPUTS / "ch3_eu_oecd_italy_time_trends.csv", index=False)
    latest_df.to_csv(DIR_OUTPUTS / "ch3_eu_oecd_cross_section_latest.csv", index=False)

    # 2. Plot A: Dependency Ratio vs. Central Government Debt (% GDP)
    plt.figure(figsize=(11, 7))
    sns.scatterplot(
        data=latest_df.dropna(subset=["dependency_ratio_total", "central_gov_debt_pct_gdp"]),
        x="dependency_ratio_total",
        y="central_gov_debt_pct_gdp",
        hue="bloc_group",
        size="pop_retired_65plus_pct",
        sizes=(50, 350),
        alpha=0.8
    )
    for _, row in latest_df.iterrows():
        if row["iso3"] in {"ITA", "JPN", "DEU", "FRA", "USA", "GRC", "ESP", "KOR", "SWE"}:
            if pd.notna(row["dependency_ratio_total"]) and pd.notna(row["central_gov_debt_pct_gdp"]):
                plt.text(
                    row["dependency_ratio_total"] + 0.4,
                    row["central_gov_debt_pct_gdp"] + 1.0,
                    row["iso3"],
                    fontsize=9,
                    fontweight="bold"
                )
    plt.title("Demographic Dependency vs. Sovereign Debt Burden (EU-27 & OECD)")
    plt.xlabel("Total Age Dependency Ratio (% of Working-Age Population 15–64)")
    plt.ylabel("Central Government Debt (% of GDP)")
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(DIR_OUTPUTS / "fig_ch3_dependency_vs_debt.png", dpi=300)
    plt.close()

    # 3. Plot B: Life Expectancy vs. Healthy Life Expectancy (HALE) & Chronic NCD Mortality
    hale_subset = latest_df.dropna(subset=["life_expectancy_birth", "healthy_life_expectancy_hale"]).sort_values(
        "life_expectancy_birth", ascending=True
    )
    if not hale_subset.empty:
        plt.figure(figsize=(10, 12))
        y_pos = np.arange(len(hale_subset))
        plt.hlines(
            y=y_pos,
            xmin=hale_subset["healthy_life_expectancy_hale"],
            xmax=hale_subset["life_expectancy_birth"],
            color="gray",
            alpha=0.6,
            linewidth=2
        )
        plt.scatter(
            hale_subset["healthy_life_expectancy_hale"],
            y_pos,
            color="#2b8cbe",
            label="Healthy Life Expectancy (HALE)",
            zorder=3
        )
        plt.scatter(
            hale_subset["life_expectancy_birth"],
            y_pos,
            color="#e34a33",
            label="Total Life Expectancy at Birth",
            zorder=3
        )
        plt.yticks(y_pos, hale_subset["iso3"], fontsize=8)
        plt.xlabel("Years")
        plt.title("Longevity vs. Morbidity Burden (LE minus HALE Gap) across EU & OECD")
        plt.legend(loc="lower right")
        plt.grid(axis="x", linestyle="--", alpha=0.4)
        plt.tight_layout()
        plt.savefig(DIR_OUTPUTS / "fig_ch3_le_vs_hale_gap.png", dpi=300)
        plt.close()


if __name__ == "__main__":
    wb_raw = fetch_world_bank_data(ALL_COUNTRIES, WB_INDICATORS, START_YEAR, END_YEAR)
    wb_raw.to_csv(DIR_RAW / "wb_eu_oecd_raw.csv", index=False)

    who_raw = fetch_who_hale(ALL_COUNTRIES)
    who_raw.to_csv(DIR_RAW / "who_hale_raw.csv", index=False)

    panel_clean = enrich_and_wrangle(wb_raw, who_raw)
    panel_clean.to_csv(DIR_WRANGLE / "ch3_eu_oecd_macro_panel.csv", index=False)

    generate_comparative_outputs(panel_clean)
    print(f"Pipeline complete. Clean panel saved to: {DIR_WRANGLE / 'ch3_eu_oecd_macro_panel.csv'}")