# Repository Commands & Quantitative Pipeline Reference

**Repository:** `Thesis_Ageing_Analysis_R`  
**Author:** Marco Crapanzano  
**Purpose:** Single-source operational reference for inspecting directory structure, managing Python/R dependencies, executing Chapters 2–6 sequentially, verifying data integrity, and maintaining clean Git history without guesswork.

---

## 1. Directory & File Inspection (`ls` / `find`)

Run these commands from the repository root (`Thesis_Ageing_Analysis_R/`):

```bash
# List top-level files and folders with permissions and timestamps
ls -la

# List all scripts across Data Scripts (05_Scripts) and Econometric/Viz Models (03_Models)
ls -R 05_Scripts 03_Models

# List all generated outputs across Chapters 2–6
ls -R 04_Outputs

# Clean recursive file tree excluding .git, .venv, and macOS metadata
find . -not -path '*/.git*' -not -path '*/.venv*' -not -name '.DS_Store' | sort
```

---

## 2. Environment Setup & Dependency Verification

### Python Virtual Environment (`.venv`)

```bash
# Activate local virtual environment (macOS / Linux)
source .venv/bin/activate

# Install / verify required Python packages for Eurostat, World Bank, and data wrangling
pip install pandas numpy eurostat wbgapi requests
```

### R Packages & Conflict Check

```bash
# Verify core R packages (tidyverse, conflicted, fixest, ragg, scales)
Rscript -e 'pkgs <- c("tidyverse", "conflicted", "fixest", "ragg", "scales"); for (p in pkgs) cat(p, ":", requireNamespace(p, quietly = TRUE), "\n")'
```

*(Optional R header snippet to silence startup banners and enforce deterministic namespace resolution at the top of R scripts)*:

```r
suppressPackageStartupMessages({
  library(tidyverse)
  library(conflicted)
})

conflict_prefer("filter", "dplyr")
conflict_prefer("lag", "dplyr")
conflict_prefer("col_factor", "scales")
```

---

## 3. Sequential Pipeline Execution (Chapters 2 → 6)

Always execute from the **repository root** so relative paths (`01_Data/`, `02_Data_Wrangle/`, `03_Models/`, `04_Outputs/`, `05_Scripts/`) resolve accurately.

### Chapter 2: Italy Regional Micro-Perspective & Workforce Ageing

```bash
python 05_Scripts/ch2_italy_regional/01_ch2_italy_regional_ingestion_1.0.1.py
Rscript 03_Models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R
Rscript 03_Models/ch2_italy_regional/02_ch2_italy_regional_visualizations_1.0.0.R
Rscript 03_Models/ch2_italy_regional/03_ch2_italy_workforce_ageing_viz_1.0.0.R
```

### Chapter 3: EU & OECD Macro-Fiscal & Health Sustainability

```bash
python 05_Scripts/ch3_eu_oecd/01_ch3_eu_oecd_macro_ingestion_1.0.5.py
Rscript 03_Models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R
Rscript 03_Models/ch3_eu_oecd/03_ch3_eu_oecd_visualizations_1.0.0.R
```

### Chapter 4: Cross-National & Sectoral Workforce Ageing

```bash
python 05_Scripts/ch4_workforce_ageing/01_ch4_workforce_ageing_ingestion_1.0.0.py
Rscript 03_Models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R
Rscript 03_Models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R
```

### Chapter 5: Technological Adaptation & Healthcare Workforce Capacity

```bash
python 05_Scripts/ch5_tech_health_workforce/01_ch5_tech_health_workforce_ingestion_1.0.0.py
Rscript 03_Models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R
Rscript 03_Models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R
```

### Chapter 6: Synthesis & Integrated Policy Roadmap

```bash
python 05_Scripts/ch6_conclusions/01_ch6_conclusions_synthesis_1.0.0.py
Rscript 03_Models/ch6_conclusions/01_ch6_conclusions_visualizations_1.0.0.R
Rscript 03_Models/ch6_conclusions/02_ch6_policy_roadmap_visualization_1.0.0.R
```

---

## 4. Data Integrity & Non-Null Diagnostics

Use these one-liners after ingestion if a chart renders empty or a regression drops unexpected observations:

```bash
# Check non-null row counts per column in Chapter 2 panel
python -c "import pandas as pd; df = pd.read_csv('02_Data_Wrangle/ch2_italy_regional/ch2_italy_regional_panel.csv'); print(df.notna().sum())"

# Check non-null row counts per column in Chapter 3 panel
python -c "import pandas as pd; df = pd.read_csv('02_Data_Wrangle/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv'); print(df.notna().sum())"

# Inspect available Eurostat age codes for a given dataset (e.g., lfst_r_lfp2act)
python -c "import eurostat; df = eurostat.get_data_df('lfst_r_lfp2act', flags=False); age_col = [c for c in df.columns if 'age' in c.lower()][0]; print(sorted(df[age_col].dropna().unique()))"
```

---

## 5. Repository Maintenance & Git Hygiene

```bash
# Remove macOS .DS_Store clutter before staging changes
find . -name '.DS_Store' -delete

# Check modified and untracked files
git status

# Stage, commit, and push verified updates
git add -A
git commit -m "Update pipeline scripts, outputs, and command reference"
git push origin main
```