# SmartStay – Data Quality Framework

## 1. Overview

SmartStay is an Airbnb listing data engineering project using the London Inside Airbnb public dataset.

The data quality framework validates transformed listing records, generates quality reports, and separates records that violate critical validation rules.

The current implementation uses Python and Pandas for local processing.

## 2. Data Quality Workflow

1. Load the raw Airbnb dataset.
2. Clean price values and convert them into numeric values.
3. Validate and normalize listing ratings.
4. Check listing IDs for missing and duplicate values.
5. Run reusable data quality checks.
6. Generate a data quality report.
7. Separate invalid records into quarantine.
8. Save validated records for downstream processing.
9. Stop the pipeline with a failure status if critical checks fail.

## 3. Validation Rules

| Field | Rule | Severity |
|---|---|---|
| Listing ID | Must not be null | Error |
| Listing ID | Must be unique | Error |
| Price | Must be positive when present | Error |
| Rating | Must be between 1 and 5 when present | Error |
| Accommodates | Must be positive when present | Error |
| Price | Missing values are monitored | Warning |
| Cleaned rating | Missing values are monitored | Warning |

## 4. Missing Value Strategy

- Missing prices remain NULL.
- Missing ratings remain NULL.
- Zero ratings are normalized to NULL in the cleaned rating field.
- Optional host and listing information is retained where available.
- Missing values are not automatically imputed.

## 5. Quarantine Strategy

Records violating critical validation rules are identified and written to a separate quarantine dataset.

Each quarantined record receives a `quarantine_reason` field describing the validation failure.

The original raw dataset is preserved and is not modified by the cleaning process.

## 6. Quality Report

The framework generates a CSV report containing:

- Quality check name
- Number of affected records
- Severity
- Validation status

The report distinguishes between:
- PASS – No affected records.
- WARNING – A non-critical issue was detected.
- FAIL – A critical validation issue was detected.

## 7. Full Dataset Results

Dataset: London Airbnb listings, December 3, 2026.

| Metric | Result |
|---|---:|
| Total records processed | 92,417 |
| Missing listing IDs | 0 |
| Duplicate listing IDs | 0 |
| Invalid prices | 0 |
| Invalid cleaned ratings | 0 |
| Invalid accommodation values | 0 |
| Missing prices | 31,229 |
| Missing cleaned ratings | 20,739 |
| Quarantined records | 0 |

Missing prices and ratings are reported as warnings rather than treated as automatic failures.

## 8. Automated Testing

The framework includes unit tests and integration tests.

Run the complete test suite:

```bash
python -m pytest tests -v
```

Latest test result: 16 passed.

Integration tests cover:
- Successful pipeline execution.
- Pipeline failure when duplicate listing IDs are detected.

## 9. Project Limitations and Future Enhancements

The current implementation is a local Python/Pandas prototype.

Planned enhancements include:
- Distributed processing using AWS Glue and PySpark.
- Cloud storage using Amazon S3.
- Data warehouse integration with Amazon Redshift.
- SQL transformation and testing using dbt.
- Workflow orchestration using Apache Airflow.
- Automated CI/CD and monitoring.

These components will be added and documented as they are implemented.

## 10. Dataset Attribution

Dataset source: Inside Airbnb  
https://insideairbnb.com/get-the-data/

The dataset is provided under the Creative Commons Attribution 4.0 International (CC BY 4.0) licence. Attribution should be retained when redistributing or publishing derived data.