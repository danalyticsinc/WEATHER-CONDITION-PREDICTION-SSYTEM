# WEATHER CONDITION PREDICTION SYSTEM - Week 3 - Data Preprocessing

## Goal
Cleanse raw data, handle invalid or missing values, scale features, and export sanitized datasets.

## New Work This Week
- Preprocessing pipeline in `src/preprocessing/clean_data.py`
- Sanitized CSV output in `data/processed/`

## Step-by-Step Execution
1. Run the data preprocessing module:
   ```bash
   python src/preprocessing/clean_data.py
   ```
2. Verify the processed CSV created inside `data/processed/`.
3. Compare raw values with processed values to observe transformations.

## Student Task
Verify that humidity and cloud percentages are bounded within [0, 100].

## How This Builds on Previous Weeks
Includes raw data and summary tools from Week 2 and requirements from Week 1.

