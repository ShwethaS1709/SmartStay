
# SmartStay - Data Quality Rules

## 1. Purpose

Define validation rules to ensure Airbnb listing data is
accurate, consistent, complete where required, and reliable
for downstream analytics.

## 2. Data Quality Dimensions

- Completeness: Check missing values.
- Uniqueness: Identify duplicate listing records.
- Validity: Verify values against accepted rules.
- Consistency: Check relationships between fields.
- Accuracy: Identify suspicious values for investigation.

## 3. Validation Rules

| Column | Validation | Severity |
|---|---|---|
| id | Must not be null | Error |
| id | Must be unique | Error |
| price_numeric | Must be greater than zero when present | Error |
| rating_clean | Must be between 1 and 5 when present | Error |
| accommodates | Must be greater than zero | Error |
| host_name | Missing values allowed | Warning |
| description | Missing values allowed | Warning |
| price_numeric | Missing values monitored | Warning |

## 4. Missing Value Policy

- Missing prices will remain NULL.
- Missing ratings will remain NULL.
- Missing optional host information will be retained.
- No automatic imputation will be performed.

## 5. Duplicate Policy

- Listing IDs must be unique.
- Duplicate listing records will be flagged.
- Original raw records will never be modified.

## 6. Error Handling

- Critical validation failures will be reported.
- Invalid records will be separated into quarantine.
- Warnings will be recorded without automatically
  rejecting records.
- Validation results will be included in a quality report.

## 7. Expected Outcome

The framework will validate transformed Airbnb listing
data before it moves into downstream data processing.
