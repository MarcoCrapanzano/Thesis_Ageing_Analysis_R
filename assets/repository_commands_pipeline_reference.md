# Repository Commands, Tooling & Maintenance Reference

**Project:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives* (LM-56, Sapienza University of Rome)  
**Repository:** `Thesis_Ageing_Analysis_R`  
**Author:** Marco Crapanzano  
**Purpose:** Single-source operational manual for navigating the repository, running the Python & R quantitative pipeline (Chapters 2–6), working with VSCodium (`codium`), managing Git and GitHub (`gh`), performing repository maintenance on macOS, compiling the final manuscript via Pandoc, and enforcing reproducibility best practices.

---

## 1. Shell & Directory Inspection (`zsh` / `ls` / `find`)

Always execute commands from the **repository root** (`Thesis_Ageing_Analysis_R/`).  
*(Tip for macOS `zsh`: run `setopt interactivecomments` once per terminal session—or add it to `~/.zshrc`—so pasted `#` comment lines do not trigger `zsh: command not found: #`.)*

```bash
setopt interactivecomments

# Confirm working directory is the repository root
pwd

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
# Create virtual environment if missing (run once)
python3 -m venv .venv

# Activate local virtual environment (macOS / Linux)
source .venv/bin/activate

# Upgrade pip and install project + dev dependencies (e.g., ruff) from pyproject.toml
pip install --upgrade pip
pip install -e ".[dev]"

# Verify installed Python packages
pip list

# Compile-check Python syntax and run PEP 8 / style lint checks
python3 -m py_compile $(find 05_scripts -maxdepth 2 -name "*.py" | sort)
ruff check 05_scripts/
ruff format --check 05_scripts/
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

## 3. Quantitative Pipeline Execution (Chapters 2 → 6)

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

## 4. VSCodium (`codium`) CLI & Editor Workflows

### Enabling & Opening the Repository in VSCodium

If `codium` is not yet in your `PATH`, open VSCodium, press `Cmd+Shift+P`, and run **`Shell Command: Install 'codium' command in PATH`** (or install via Homebrew: `brew install --cask vscodium`).

```bash
# Open the entire repository root in VSCodium
codium .

# Open the repository in a brand-new window (ignoring previous session windows)
codium -n .

# Open a specific file in the existing VSCodium window without spawning a new window
codium -r docs/working_index_3.0.md

# Open a file directly at a specific line and column (file:line:column)
codium -g 03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R:45:1

# Compare two files side-by-side in VSCodium's diff editor
codium -d 04_outputs/ch3_eu_oecd/table_ch3_panel_regressions.md 04_outputs/ch4_workforce_ageing/table_ch4_workforce_regressions.md

# Perform a 3-way merge conflict resolution in VSCodium (modified1 modified2 base output)
codium -m file_local.md file_remote.md file_base.md file_merged.md
```

### Managing VSCodium Extensions & Using VSCodium as Git Editor/Diff Tool

```bash
# List all installed VSCodium extensions (useful for documenting environment setup)
codium --list-extensions --show-versions

# Install core extensions for Python, R, Markdown, and Git workflows
codium --install-extension ms-python.python
codium --install-extension charliermarsh.ruff
codium --install-extension REditorSupport.r
codium --install-extension yzhang.markdown-all-in-one
codium --install-extension bierner.markdown-preview-github-styles

# Update all installed VSCodium extensions from the terminal
codium --update-extensions

# Configure Git to use VSCodium for commit messages, interactive rebases, and diffs
git config --global core.editor "codium --wait"
git config --global diff.tool vscodium
git config --global difftool.vscodium.cmd 'codium --wait --diff "$LOCAL" "$REMOTE"'
git config --global merge.tool vscodium
git config --global mergetool.vscodium.cmd 'codium --wait --merge "$REMOTE" "$LOCAL" "$BASE" "$MERGED"'
```

---

## 5. Git Workflows: Daily Hygiene, Branching & History Control

### 1. Daily Status, Diff Inspection & Structured Commits

```bash
# Check current branch, staged/unstaged changes, and untracked files
git status -s

# Inspect unstaged changes line-by-line
git diff

# Inspect already-staged changes before committing
git diff --staged

# Compare current branch against main (file summary)
git diff main --stat

# Stage specific files or all changes and commit with Conventional Commits style
git add docs/ assets/
git commit -m "docs(audit): update reference guides and methodological alignment"

# View concise commit history and branch graph
git log --oneline --graph --decorate -n 20

# Inspect what changed in a specific commit
git show <commit_sha> --stat
```

### 2. Feature & Refactor Branch Lifecycle

```bash
# List all local and remote branches
git branch -a

# Create and switch to a new branch from clean main
git switch main
git switch -c feat/appendix-robustness

# Merge completed branch back into main (--no-ff preserves milestone history)
git switch main
git merge --no-ff feat/appendix-robustness

# Delete merged local branch
git branch -d feat/appendix-robustness
```

### 3. Safe Rollbacks, Stashing & Undoing Mistakes

```bash
# Temporarily shelve uncommitted work (including untracked files) to switch branches cleanly
git stash push -u -m "wip: chapter 6 prose edits"
git stash list
git stash pop

# Unstage files without losing working-directory edits
git reset HEAD <path>

# Discard local uncommitted changes in a tracked file (irreversible)
git restore <path>

# Restore a file from a specific commit or branch without altering history
git restore --source=main -- <path>

# Safely undo a pushed commit by creating a new inverse commit (never rewrites public history)
git revert <commit_sha>
```

### 4. Local Worktree Management (Side-by-Side Sandboxes on SSD)

```bash
# Create an isolated sibling worktree for parallel experimentation without touching main
git worktree add ../Thesis_Ageing_Analysis_R_sandbox -b exp/robustness-checks

# List active worktrees
git worktree list

# Remove a finished worktree cleanly and prune stale metadata
git worktree remove ../Thesis_Ageing_Analysis_R_sandbox
git worktree prune
```

---

## 6. GitHub (`gh` CLI) & Remote Synchronization

*(Authenticate once with `gh auth login` and verify anytime with `gh auth status`.)*

### Remote Sync & Repository Inspection

```bash
# Check configured GitHub remotes and authentication status
git remote -v
gh auth status

# View repository summary, description, and branch info in terminal
gh repo view

# Sync local main with GitHub origin and prune deleted remote branches
git fetch --prune origin
git switch main
git pull --ff-only origin main

# Push local commits on main to GitHub
git push origin main
```

### Pull Requests, Issues & Releases from the Terminal

```bash
# Push a feature branch to origin and open a Pull Request
git push -u origin feat/appendix-robustness
gh pr create --fill --base main

# List, inspect, check CI status, and merge Pull Requests
gh pr list
gh pr view <pr_number>
gh pr checks <pr_number>
gh pr merge <pr_number> --merge --delete-branch

# Track thesis milestones or action items via GitHub Issues
gh issue list
gh issue create --title "Appendix B: Wild cluster bootstrap checks" --body "Run fwildclusterboot on Ch. 2 and Ch. 5 models."
gh issue close <issue_number>

# Tag and publish a submission milestone release (e.g., pre-defense freeze)
git tag -a v1.0.0-submission -m "Complete MSc thesis pipeline and 24 600-DPI figures"
git push origin v1.0.0-submission
gh release create v1.0.0-submission --title "Thesis Submission v1.0.0" --generate-notes
```

---

## 7. Repository Maintenance, Integrity Audits & macOS Hygiene

### 1. macOS Metadata Cleanup & Case-Insensitive Rename Protocol

```bash
# Purge macOS .DS_Store and R .Rhistory clutter across the repository
find . \( -name '.DS_Store' -o -name '.Rhistory' \) -delete

# Rename a tracked file while preserving Git rename history
git mv 05_scripts/old_name.py 05_scripts/new_name.py

# Two-step rename required on case-insensitive macOS APFS/HFS+ volumes when changing letter case
git rm --cached --ignore-unmatch 03_Models/.DS_Store 03_Models/.Rhistory
git mv 03_Models _tmp_03_models && git mv _tmp_03_models 03_models
git status -s
```

### 2. Data Integrity, Stale-Path & 600-DPI Verification

```bash
# Check non-null row counts per column across Chapters 2–6 processed panels
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch2_italy_regional/ch2_italy_regional_panel.csv'); print(df.notna().sum())"
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv'); print(df.notna().sum())"
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch4_workforce_ageing/ch4_workforce_panel.csv'); print(df.notna().sum())"
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv'); print(df.notna().sum())"
python -c "import pandas as pd; df = pd.read_csv('02_data_processed/ch6_conclusions/ch6_draghi_thesis_panel.csv'); print(df.notna().sum())"

# Audit active scripts and docs for any stale legacy paths or placeholders
grep -rn --exclude-dir={past_versions,.git,.venv} "01_Data\|02_Data_Wrangle\|03_Models\|04_Outputs\|05_Scripts" 05_scripts/ 03_models/ docs/ assets/ README.md

# Verify 24/24 figures exist and check 600-DPI print resolution
find 04_outputs -name "fig_ch*.png" | wc -l
sips -g dpiWidth -g dpiHeight -g pixelWidth -g pixelHeight 04_outputs/ch6_conclusions/fig_ch6_integrated_policy_roadmap.png
```

### 3. Git Database Optimization & Repository Size Audit

```bash
# Inspect repository object count and disk footprint
git count-objects -vH

# List the 15 largest files tracked in Git history (guard against accidental binary bloat)
git rev-list --objects --all | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' | awk '/^blob/ {print $3, $4}' | sort -rn | head -n 15

# Verify repository integrity and optimize local packfiles / prune unreachable objects
git fsck --full
git gc --prune=now --aggressive
```

### 4. Manuscript Compilation via Pandoc

```bash
# Compile Markdown manuscript chapters into a formatted Word (.docx) document with resource paths resolved
pandoc manuscript/*.md \
  --from markdown+tex_math_dollars+pipe_tables \
  --resource-path=.:04_outputs/ch2_italy_regional:04_outputs/ch3_eu_oecd:04_outputs/ch4_workforce_ageing:04_outputs/ch5_tech_health_workforce:04_outputs/ch6_conclusions \
  --toc --toc-depth=3 \
  -o thesis_crapanzano_draft.docx
```

---

## 8. Repository & Reproducibility Best Practices

1. **Immutable Raw Inputs (`01_data_raw/`):** Never manually edit CSVs inside `01_data_raw/`. Every cleaning rule, missing-value filter, or derived indicator must live inside `05_scripts/` so raw extracts remain verifiable against official repositories (`ISTAT`, `Eurostat`, `WHO GHO`, `World Bank WDI`, `IMF WEO`).
2. **No Silent Interpolation of Missing Waves:** Preserve structural gaps (`NA` / `nan`)—such as off-survey years in biennial Eurostat digital-skills surveys (`2022`, `2024`) or post-2021 regional hospital-bed series—explicitly in processed panels rather than imputing synthetic values.
3. **Deterministic Execution & Relative Paths:** Never hardcode `/Users/...` or external volume paths in Python or R scripts. Always run from the repository root using relative paths and fixed random seeds (`set.seed(42)` for `ggrepel` label placement).
4. **Atomic, Conventional Commits:** Group related changes into logical commits using Conventional Commit prefixes (`feat:`, `fix:`, `docs:`, `refactor:`, `chore:`) and verify `git status -s` and `git diff --staged` before every commit.
5. **Never Rewrite Shared History on `main`:** Avoid `git push --force` or `git rebase` on commits already pushed to `origin/main`. Use `git revert` to undo errors safely while preserving a transparent audit trail.
6. **Clean `.gitignore` Hygiene:** Keep `.venv/`, `.DS_Store`, `.Rhistory`, `.RData`, and temporary Pandoc build artifacts excluded in `.gitignore`, while tracking processed panels, codebooks, regression tables, and final 600-DPI figures for full thesis auditability.
7. **Pre-Submission Freeze Protocol:** Before final Pandoc compilation and Sapienza submission, run the full fail-fast pipeline (`Section 3`), verify `24/24` 600-DPI figures and `5/5` tables (`Section 7.2`), ensure `git status -s` is completely clean, and tag the release (`Section 6`).