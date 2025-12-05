Data Cleaning Project: Marketing Campaign Data
🚀 Project Summary
This repository outlines an end-to-end data cleaning workflow for a raw Marketing Campaign Dataset. The goal is to transform messy, inconsistent data into a structured, analysis-ready format using Python's Pandas and NumPy libraries.

🛠️ Key Technologies
Python

Pandas (Data Manipulation)

NumPy (Numerical Operations)


1. Header CleanupAll ColumnsStrip whitespace, convert to lowercase, replace spaces with underscores.Standardize column names.
2. Numeric ConversionspendRemove non-digit characters (e.g., '$'), then convert to numeric type.Prepare for calculations.
3. Categorical StandardizationchannelUse mapping/replace to correct typos (e.g., tick talk $\rightarrow$ Tik Tok).Ensure consistency in categories.
4. Boolean StandardizationactiveMap mixed values (yes, 1, Y, 0) to standard True/False.Enforce boolean data type.
5. Date Type Conversionstart_date, end_dateConvert Object type columns to the datetime format.Enable date-based calculations.
6. Logical Integrity Checkclicks, impressionsDrop duplicate columns; validate that clicks $\le$ impressions.Ensure data quality metrics are sound.
7. Time Integrity Checkstart_date, end_dateIdentify and fix rows where end_date $<$ start_date (e.g., set end_date = start_date + 30 days).Correct chronological errors.
8. Outlier HandlingspendCalculate Interquartile Range (IQR) and cap extreme high values at a determined upper limit.Mitigate the impact of extreme outliers.
9. Feature Extractioncampaign_name $\rightarrow$ seasonExtract relevant text features (e.g., 'summer', 'winter') from the campaign name.Enrich the dataset for analysis.

Setup & Usage
Dependencies: Ensure you have Pandas and NumPy installed.

Data: Load your raw data file (e.g., marketing_campaign_data_messy.csv).

Run: Execute the Python script containing the 9 cleaning steps sequentially.
