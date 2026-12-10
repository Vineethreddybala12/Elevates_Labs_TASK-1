# Task 1: Data Cleaning and Preprocessing

## Objective
Clean and prepare the raw **Netflix Movies and TV Shows** dataset by handling missing values, checking duplicates, and parsing dates using Python (Pandas).

## Summary of Changes Made
1. **Column Standardization:** Cleaned column headers to lowercase and replaced spaces with underscores.
2. **Duplicate Check:** Checked for and removed duplicate rows using `.drop_duplicates()`.
3. **Missing Value Treatment:**
   - Filled missing values in `director`, `cast`, `country`, and `duration` with `"Unknown"`.
   - Filled missing values in `rating` with `"Not Rated"`.
   - Converted `date_added` with `pd.to_datetime(..., errors='coerce')` and dropped rows where `date_added` was missing.

## Files Included
- `netflix_titles.csv`: Original raw dataset.
- `cleaned_netflix_titles.csv`: Cleaned dataset saved after preprocessing.
- `data_cleaning.py`: Python script with the cleaning steps.