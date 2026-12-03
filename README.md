# Thesis Analysis Repository: Ageing Populations

**License:** Apache License, Version 2.0

## Project Overview

This repository serves as the complete analytical foundation for a Master's thesis titled: *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*.

This repository contains all the R code, data processing pipelines, statistical models, and visualizations developed to address the three core dimensions of the research: **Economics, Workforce, and Technological Dimensions** of ageing societies.

The goal of this repository is to demonstrate the analytical methodology used to synthesize diverse international and national data into coherent, actionable insights regarding the impacts of demographic change.

## Research Focus

The analysis is structured around the following three interconnected pillars, addressing the key unanswered questions identified in Chapter 1.2:

1.  **Economics:** Analyzing the impact of ageing on national budgets, GDP, fiscal policy, and market structures.
2.  **Workforce:** Investigating the dynamics of labor supply, retention strategies, cultural expectations, and intergenerational knowledge transfer.
3.  **Technological Dimension:** Evaluating the potential and feasibility of using AI, robotics, and information technology to mitigate demographic challenges and enhance quality of life.

## Data Sources

The repository integrates data from a wide range of international and national sources to ensure a broad comparative perspective:

*   **Macro-Economic Data:** World Bank, IMF, OECD, Istat, Eurostat.
*   **Social & Quality of Life Data:** Eurofound, National Statistics Offices (e.g., Istat, INAIL, etc.).

## Repository Structure

The repository is organized logically to allow for clear tracing of the data flow from raw input to final conclusion.

*   **`01_Data/`**: Contains all raw, downloaded, and external data files.
*   **`02_Data_Wrangle/`**: Contains cleaned, merged, and prepared data frames used for analysis.
*   **`03_Models/`**: Contains all R scripts and saved objects used to run statistical tests and predictive models.
*   **`04_Outputs/`**: Contains all final visualizations (plots), statistical tables, and exported results.
*   **`05_Scripts/`**: Contains the modular R scripts for specific analytical tasks (e.g., workforce retention, fiscal analysis).

## Setup and Installation

This repository requires the R environment to execute the contained code.

1.  **Clone the Repository:** Clone the repository to your local machine.
2.  **Open in RStudio:** Open the project folder within RStudio.
3.  **Install Packages:** Ensure all necessary packages are installed (e.g., `tidyverse`, `ggplot2`, `lm`).
4.  **Load Data:** Execute the data loading scripts within the `05_Scripts/` folder to load the data into the workspace.

## How to Use This Repository

This repository is designed for both internal thesis review and external scholarly engagement.

*   **For Thesis Review:** Review the `04_Outputs/` folder for the final visualizations and `03_Models/` for the statistical evidence.
*   **For External Research:** Researchers interested in the intersection of demographics, economics, and technology can use the code to replicate the analytical process and test alternative hypotheses.

---

**Next Steps:**

1.  **Commit the Structure:** Create the folders (`01_Data`, `02_Data_Wrangle`, etc.) immediately.
2.  **Start the Data Pull:** Begin downloading the data identified in the previous step.
3.  **Start the First Script:** Begin with a simple script in `05_Scripts/` to load one small data source and confirm that your environment is working correctly.
