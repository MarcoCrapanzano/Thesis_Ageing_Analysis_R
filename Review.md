First I created the whole structure: the main folder, than folders 01, 02, 03, 04, 05.

Then I created the LICENSE file, the README.md and added Marco_Crapanzano-Working_Index_3.0.md and Thesis_Coding_Analysis_Roadmap.md.

Then I created Environment_Setup.md and inserted this changes to the enviroment:

2026-12-04

pip install --upgrade pip
pip install pandas numpy wbgapi requests pycountry matplotlib seaborn
"/Volumes/Samsung SSD 990 Pro 1TB Media/GitHub_Offline/Thesis_Ageing_Analysis_R_dev/.venv/bin/pip" install pandas numpy wbgapi requests eurostat matplotlib seaborn

After setting up the environment i created 01_ch3_eu_oecd_macro_ingestion.py and launched it. As a result 02_Data_Wrangle/ch3_eu_oecd_macro_panel.csv, 01_Data/ch3_eu_oecd/wb_eu_oecd_raw.csv and 01_Data/ch3_eu_oecd/who_hale_raw.csv were created.

Then I created them a companion: 02_ch3_eu_oecd_panel_econometrics.R