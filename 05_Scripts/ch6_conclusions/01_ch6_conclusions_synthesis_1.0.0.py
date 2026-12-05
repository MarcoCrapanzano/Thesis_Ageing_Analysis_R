"""
Chapter 6: Conclusions, Draghi Parallel & Policy Agenda
Script: 05_Scripts/ch6_conclusions/01_ch6_conclusions_synthesis_1.0.0.py
Author: Marco Crapanzano
Purpose: Synthesize cross-national country-level indicators from Chapter 4
         (active ageing, adult training, mature workforce share) and Chapter 5
         (older-adult digital skills, generational digital gap, healthcare
         capacity) into a unified benchmark dataset and policy summary table
         framing the parallel with Mario Draghi's competitiveness report.
         All visualization is delegated to R.
"""

from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_CH4_WRANGLE = BASE_DIR / "02_Data_Wrangle" / "ch4_workforce_ageing"
DIR_CH5_WRANGLE = BASE_DIR / "02_Data_Wrangle" / "ch5_tech_health_workforce"

DIR_RAW = BASE_DIR / "01_Data" / "ch6_conclusions"
DIR_WRANGLE = BASE_DIR / "02_Data_Wrangle" / "ch6_conclusions"
DIR_OUTPUTS = BASE_DIR / "04_Outputs" / "ch6_conclusions"

for d in [DIR_RAW, DIR_WRANGLE, DIR_OUTPUTS]:
    d.mkdir(parents=True, exist_ok=True)

RETRIEVAL_TIMESTAMP = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

CODEBOOK_ENTRIES = [
    ("geo_code", "Master Country Registry", "ISO-2 / Eurostat geo", "2-letter country / territory code", "Identifier"),
    ("iso3_code", "Master Country Registry", "ISO-3166 alpha-3", "3-letter country code", "Identifier"),
    ("country_name", "Master Country Registry", "Country Name", "Standardized country name", "String"),
    ("group_category", "Marco Crapanzano Classification", "Policy Cohort", "Country group (Italy, EU & OECD, OECD Only)", "Category"),
    ("older_emp_rate_55_64_pct", "Chapter 4 / Eurostat LFS", "lfsi_emp_a (Y55-64, 2021–2024)", "Employment rate of older workers aged 55–64 (%)", "Percent (%)"),
    ("training_rate_55_64_pct", "Chapter 4 / Eurostat Adult Learning", "trng_lfse_01 (Y55-64, 2021–2024)", "Adult learning participation rate, ages 55–64 (%)", "Percent (%)"),
    ("mature_workforce_share_pct", "Chapter 4 / Eurostat LFS", "lfsa_egan2 (TOTAL, 55+, 2021–2024)", "Mature workforce share aged 55+ in total employment (%)", "Percent (%)"),
    ("dig_skills_55_74_pct", "Chapter 5 / Eurostat Digital Society", "isoc_sk_dskl_i21 (Y55_74, I_DSK2_BAB)", "Share of older adults (55–74) with basic/above-basic digital skills (%)", "Percent (%)"),
    ("dig_skills_25_54_pct", "Chapter 5 / Eurostat Digital Society", "isoc_sk_dskl_i21 (Y25_54, I_DSK2_BAB)", "Share of prime-age adults (25–54) with basic/above-basic digital skills (%)", "Percent (%)"),
    ("digital_age_gap_pp", "Chapter 5 Derived", "dig_skills_25_54_pct - dig_skills_55_74_pct", "Prime-age minus older-adult (55–74) digital skills gap (pp)", "Percentage points"),
    ("nurses_per_100k", "Chapter 5 / Eurostat Health Care Resources", "hlth_rs_prsns (P_HTHAB, 2021–2024)", "Practicing nurses per 100,000 inhabitants", "Per 100,000 pop."),
    ("hospital_beds_per_100k", "Chapter 5 / Eurostat Health Care Resources", "hlth_rs_bdsrg (P_HTHAB, HBEDT, 2021–2024)", "Available hospital beds per 100,000 inhabitants", "Per 100,000 pop."),
]

PILLAR_META = [
    ("older_emp_rate_55_64_pct", "Labor Mobilization", "Employment Rate, Ages 55–64 (%)", "Higher is stronger retention"),
    ("training_rate_55_64_pct", "Human Capital & Reskilling", "Adult Training Rate, Ages 55–64 (%)", "Higher is stronger upskilling"),
    ("mature_workforce_share_pct", "Demographic Composition", "Mature Workforce Share, Ages 55+ (%)", "Structural ageing exposure"),
    ("dig_skills_55_74_pct", "Digital & AI Readiness", "Older-Adult Digital Skills, Ages 55–74 (%)", "Higher is stronger readiness"),
    ("digital_age_gap_pp", "Skills Mismatch / SBTC Risk", "Generational Digital Gap: 25–54 vs. 55–74 (pp)", "Lower gap is narrower divide"),
    ("nurses_per_100k", "Strategic Care Capacity", "Practicing Nurses per 100,000 Inhabitants", "Higher is stronger care supply"),
    ("hospital_beds_per_100k", "Strategic Care Capacity", "Hospital Beds per 100,000 Inhabitants", "Structural inpatient capacity"),
]


def _latest_country_values(df: pd.DataFrame, cols: list[str], min_yr: int = 2021, max_yr: int = 2024) -> pd.DataFrame:
    sub = df[df["year"].between(min_yr, max_yr)].sort_values(["geo_code", "year"])
    out = pd.DataFrame({"geo_code": sorted(df["geo_code"].dropna().unique())})
    for col in cols:
        if col not in sub.columns:
            out[col] = np.nan
            continue
        valid = sub.dropna(subset=[col]).groupby("geo_code", as_index=False).last()[["geo_code", col]]
        out = out.merge(valid, on="geo_code", how="left")
    return out


def build_ch6_synthesis() -> pd.DataFrame:
    ch4_path = DIR_CH4_WRANGLE / "ch4_workforce_panel.csv"
    ch5_path = DIR_CH5_WRANGLE / "ch5_tech_health_panel.csv"

    if not ch4_path.exists() or not ch5_path.exists():
        raise FileNotFoundError("Missing Chapter 4 or Chapter 5 wrangled panel CSVs.")

    ch4 = pd.read_csv(ch4_path)
    ch5 = pd.read_csv(ch5_path)

    meta = (
        ch5[["geo_code", "iso3_code", "country_name", "group_category"]]
        .drop_duplicates(subset=["geo_code"])
        .sort_values("geo_code")
    )

    ch4_tot = ch4[ch4["nace_r2"] == "TOTAL"] if "nace_r2" in ch4.columns else ch4
    ch4_latest = _latest_country_values(
        ch4_tot,
        ["older_emp_rate_55_64_pct", "training_rate_55_64_pct", "mature_workforce_share_pct"],
    )
    ch5_latest = _latest_country_values(
        ch5,
        [
            "dig_skills_55_74_pct",
            "dig_skills_25_54_pct",
            "digital_age_gap_pp",
            "nurses_per_100k",
            "hospital_beds_per_100k",
        ],
    )

    synth = (
        meta.merge(ch4_latest, on="geo_code", how="left")
        .merge(ch5_latest, on="geo_code", how="left")
        .sort_values("country_name")
        .reset_index(drop=True)
    )
    return synth


def export_ch6_artifacts(synth: pd.DataFrame):
    synth.to_csv(DIR_RAW / "ch6_draghi_thesis_raw.csv", index=False)
    synth.to_csv(DIR_WRANGLE / "ch6_draghi_thesis_panel.csv", index=False)

    cb_df = pd.DataFrame(
        CODEBOOK_ENTRIES,
        columns=["variable_name", "institution_database", "indicator_code", "description", "unit"],
    )
    cb_df["retrieved_utc"] = RETRIEVAL_TIMESTAMP
    cb_df["present_in_panel"] = cb_df["variable_name"].isin(synth.columns)
    cb_df.to_csv(DIR_WRANGLE / "ch6_draghi_thesis_codebook.csv", index=False)

    italy_row = synth[synth["geo_code"] == "IT"]
    bench_rows = []

    for col, pillar, label, direction in PILLAR_META:
        it_val = float(italy_row[col].iloc[0]) if not italy_row.empty and pd.notna(italy_row[col].iloc[0]) else np.nan
        eu_oecd_mean = float(synth[synth["group_category"] == "EU & OECD"][col].mean())
        all_peers_mean = float(synth[synth["geo_code"] != "IT"][col].mean())
        top_q = float(synth[col].quantile(0.75))

        bench_rows.append({
            "draghi_thesis_pillar": pillar,
            "indicator": label,
            "italy_latest": round(it_val, 2) if pd.notna(it_val) else np.nan,
            "eu_oecd_mean": round(eu_oecd_mean, 2) if pd.notna(eu_oecd_mean) else np.nan,
            "all_peers_mean": round(all_peers_mean, 2) if pd.notna(all_peers_mean) else np.nan,
            "top_quartile_p75": round(top_q, 2) if pd.notna(top_q) else np.nan,
            "italy_vs_peers": round(it_val - all_peers_mean, 2) if pd.notna(it_val) and pd.notna(all_peers_mean) else np.nan,
            "interpretation_note": direction,
        })

    bench_df = pd.DataFrame(bench_rows)
    bench_df.to_csv(DIR_OUTPUTS / "table_ch6_draghi_thesis_synthesis.csv", index=False)

    md_lines = [
        "# Table 6.1: Chapter 6 Synthesis — Empirical Benchmarks & Draghi Competitiveness Parallel",
        "",
        f"- **Generated (UTC):** `{RETRIEVAL_TIMESTAMP}`",
        "- **Sources:** Marco Crapanzano's elaboration on Eurostat LFS, Adult Learning, Digital Society, and Health Care Resources (latest available 2021–2024) mapped to Mario Draghi (2024), *The Future of European Competitiveness*.",
        "",
        "| Pillar | Indicator | Italy | EU & OECD Mean | All Peers Mean | Top Quartile (P75) | Italy − Peers | Benchmark Note |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |"
    ]
    for _, r in bench_df.iterrows():
        md_lines.append(
            f"| {r['draghi_thesis_pillar']} | {r['indicator']} | {r['italy_latest']:.2f} | {r['eu_oecd_mean']:.2f} | {r['all_peers_mean']:.2f} | {r['top_quartile_p75']:.2f} | {r['italy_vs_peers']:+.2f} | {r['interpretation_note']} |"
        )
    (DIR_OUTPUTS / "table_ch6_draghi_thesis_synthesis.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    panel_synth = build_ch6_synthesis()
    export_ch6_artifacts(panel_synth)
    print(f"Chapter 6 Draghi-Thesis synthesis (v1.0.0) complete: {len(panel_synth)} country rows exported.")