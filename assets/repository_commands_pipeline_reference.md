
# Repository Commands & Quantitative Pipeline Reference

**Project:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives* (LM-56, Sapienza University of Rome)  
**Repository:** `Thesis_Ageing_Analysis_R`  
**Author:** Marco Crapanzano  
**Purpose:** Single-source operational reference for inspecting directory structure, managing Python and R dependencies, executing Chapters 2–6 sequentially or in batch, verifying data and 600-DPI output integrity, and maintaining clean Git history on macOS.

---

## 1. Shell & Directory Inspection (`zsh` / `ls` / `find`)

Always execute commands from the **repository root** (`Thesis_Ageing_Analysis_R/`).  
*(Tip for macOS `zsh`: run `setopt interactivecomments` once per terminal session—or add it to `~/.zshrc`—so pasted `#` comment lines do not trigger `zsh: command not found: #`.)*

```bash
setopt interactivecomments

# List top-level files and folders with permissions and timestamps
ls -la

# List all scripts across Data Scripts (05_scripts) and Econometric/Viz Models (03_models)
ls -R 05_scripts 03_models

# List all generated outputs across Chapters 2–6
ls -R 04_outputs

# Clean recursive file tree excluding .git, .venv, and macOS metadata
find . -not -path '*/.git*' -not -path '*/.venv*' -not -name '.DS_Store' | sort

```

---

## 2. Environment Setup & Code Quality Checks

### Python Virtual Environment (`.venv`) & PEP 8 Verification

```bash
# Activate local virtual environment (macOS / Linux)
source .venv/bin/activate

# Install project and dev dependencies (e.g., ruff) from pyproject.toml
pip install -e ".[dev]"

# Compile-check Python syntax and run PEP 8 / style lint checks
python3 -m py_compile $(find 05_scripts -maxdepth 2 -name "*.py" | sort)
ruff check 05_scripts/

```

### R Packages & Namespace Conflict Header

```bash
# Verify core R packages (tidyverse, conflicted, fixest, modelsummary, ragg, scales, ggrepel, systemfonts)
Rscript -e 'pkgs <- c("tidyverse", "conflicted", "fixest", "modelsummary", "ragg", "scales", "ggrepel", "systemfonts"); for (p in pkgs) cat(p, ":", requireNamespace(p, quietly = TRUE), "\n")'

```

*(Standard R header to silence startup banners and lock deterministic namespace resolution in `03_models/` scripts)*:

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

## 3. Pipeline Execution (Chapters 2 → 6)

### Full End-to-End Batch Execution (Fail-Fast with `&&`)

Runs every ingestion, econometric, and 600-DPI visualization script across Chapters 2–6 sequentially, halting immediately on the first error:

```bash
python 05_scripts/ch2_italy_regional/italy_regional_ingestion.py && \
Rscript 03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R && \
Rscript 03_models/ch2_italy_regional/02_ch2_italy_regional_visualizations_1.0.0.R && \
Rscript 03_models/ch2_italy_regional/03_ch2_italy_workforce_ageing_viz_1.0.0.R && \
python 05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py && \
Rscript 03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R && \
Rscript 03_models/ch3_eu_oecd/03_ch3_eu_oecd_visualizations_1.0.0.R && \
python 05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py && \
Rscript 03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R && \
Rscript 03_models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R && \
python 05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py && \
Rscript 03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R && \
Rscript 03_models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R && \
python 05_scripts/ch6_conclusions/conclusions_synthesis.py && \
Rscript 03_models/ch6_conclusions/01_ch6_conclusions_visualizations_1.0.0.R && \
Rscript 03_models/ch6_conclusions/02_ch6_policy_roadmap_visualization_1.0.0.R

```

### Individual Chapter Execution

#### Chapter 2: Italy Regional Micro-Perspective & Workforce Ageing

```bash
python 05_scripts/ch2_italy_regional/italy_regional_ingestion.py
Rscript 03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R
Rscript 03_models/ch2_italy_regional/02_ch2_italy_regional_visualizations_1.0.0.R
Rscript 03_models/ch2_italy_regional/03_ch2_italy_workforce_ageing_viz_1.0.0.R

```

#### Chapter 3: EU & OECD Macro-Fiscal & Health Sustainability

```bash
python 05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py
Rscript 03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R
Rscript 03_models/ch3_eu_oecd/03_ch3_eu_oecd_visualizations_1.0.0.R

```

#### Chapter 4: Cross-National & Sectoral Workforce Ageing

```bash
python 05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py
Rscript 03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R
Rscript 03_models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R

```

#### Chapter 5: Technological Adaptation & Healthcare Workforce Capacity

```bash
python 05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py
Rscript 03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R
Rscript 03_models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R

```

#### Chapter 6: Synthesis & Integrated Policy Roadmap

```bash
python 05_scripts/ch6_conclusions/conclusions_synthesis.py
Rscript 03_models/ch6_conclusions/01_ch6_conclusions_visualizations_1.0.0.R
Rscript 03_models/ch6_conclusions/02_ch6_policy_roadmap_visualization_1.0.0.R

```

---

## 4. Data Integrity, Path Audit & Figure Diagnostics

### Panel Coverage & Eurostat Dimension Inspection

```bash
# Check non-null row counts per column across Chapters 2–6 panels
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch2_italy_regional/ch2_italy_regional_panel.csv'); print(df.notna().sum())"
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv'); print(df.notna().sum())"
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch4_workforce_ageing/ch4_workforce_panel.csv'); print(df.notna().sum())"
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv'); print(df.notna().sum())"
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch6_conclusions/ch6_draghi_thesis_panel.csv'); print(df.notna().sum())"

# Inspect available Eurostat age codes for a given dataset (e.g., lfst_r_lfp2act)
python -c "import eurostat; df = eurostat.get_data_df('lfst_r_lfp2act', flags=False); age_col = [c for c in df.columns if 'age' in c.lower()][0]; print(sorted(df[age_col].dropna().unique()))"

```

### Verify 600-DPI Print Resolution & Check for Stale Path Strings

```bash
# Inspect DPI and pixel dimensions on a rendered 600-DPI PNG output
sips -g dpiWidth -g dpiHeight -g pixelWidth -g pixelHeight 04_outputs/ch6_conclusions/fig_ch6_integrated_policy_roadmap.png

# Audit active scripts and docs for any un-renamed legacy paths
grep -rn --exclude-dir={past_versions,.git,.venv} "01_Data\|02_Data_Wrangle\|03_Models\|04_Outputs\|05_Scripts" 05_scripts/ 03_models/ docs/ assets/ README.md

```

---

## 5. Git Maintenance, Branching & macOS Refactoring Workflow

### 1. Daily Hygiene, Staging & Commits

```bash
# Remove macOS .DS_Store and R .Rhistory clutter
find . \(-name '.DS_Store' -o -name '.Rhistory'\) -delete

# Check current branch, staged/unstaged changes, and untracked files
git status -s

# Review diff against main
git diff main --stat

# Stage and commit verified changes with a structured message
git add -A
git commit -m "refactor(pep8): align directories, scripts, and project metadata with PEP 8"

# View concise commit history and branch graph
git log --oneline --graph --decorate -n 15

```

### 2. Feature & Refactor Branch Lifecycle

```bash
# List all local and remote branches
git branch -a

# Create and switch to a new branch from clean main
git checkout main
git checkout -b refactor/pep8-naming

# Merge completed refactor branch back into main (no-fast-forward preserves milestone history)
git checkout main
git merge --no-ff refactor/pep8-naming

# Delete merged local branch
git branch -d refactor/pep8-naming

```

### 3. PEP 8 File & Directory Renaming on Case-Insensitive macOS Volumes

```bash
# Rename a file while preserving Git rename history
git mv 05_scripts/old_name.py 05_scripts/new_name.py

# Purge stale index entries and perform a two-step rename on case-insensitive macOS APFS/HFS+ volumes
git rm --cached --ignore-unmatch 03_Models/.DS_Store 03_Models/.Rhistory
git mv 03_Models _tmp_03_models && git mv _tmp_03_models 03_models
git status -s

```

### 4. Local Worktree Management (Side-by-Side Sandboxes on SSD)

```bash
# Create an isolated sibling worktree on the external SSD
git worktree add ../Thesis_Ageing_Analysis_R_pep8 -b refactor/pep8-naming

# List active worktrees
git worktree list

# Remove a finished worktree cleanly
git worktree remove ../Thesis_Ageing_Analysis_R_pep8
git worktree prune

```

### 5. Trunk-Based Remote Sync & Rollback Safety

```bash
# Push a branch to origin on demand (e.g., for opening a Pull Request)
git push -u origin refactor/pep8-naming

# Sync local main with remote origin and prune deleted remote branches
git fetch --prune origin
git checkout main
git pull --ff-only origin main

# Delete remote feature/refactor branch after PR merge
git push origin --delete refactor/pep8-naming
git branch --unset-upstream

# Unstage files or restore working-directory/main versions safely
git reset HEAD <path>
git checkout -- <path>
git checkout main -- <path>

