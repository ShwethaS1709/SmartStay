
# SmartStay – End-to-End Data Engineering Platform

## 1. Project Objective

Build a production-style Airbnb Data Engineering
platform using Python, PySpark, Apache Airflow
and AWS cloud services.

## 2. High-Level Architecture

```mermaid
flowchart TB
    A["Airbnb Public Data"]
    B["Python Ingestion"]
    C[("Amazon S3 - Bronze")]
    D["AWS Glue + PySpark"]
    E[("Amazon S3 - Silver")]
    F[("Amazon S3 - Gold")]
    G[("Amazon Redshift")]
    H["dbt - SQL Models"]
    I["Amazon QuickSight"]

    A --> B --> C --> D
    D --> E --> F --> G --> H --> I

    J["Apache Airflow"]
    J -. Orchestrates .-> B
    J -. Orchestrates .-> D
    J -. Orchestrates .-> G
    J -. Orchestrates .-> H

    K["GitHub + GitHub Actions"]
    K -. CI/CD .-> J
    K -. CI/CD .-> D

    L["Amazon CloudWatch"]
    L -. Monitoring .-> J
    L -. Monitoring .-> D
    L -. Monitoring .-> G
```

## 3. Technology Stack

- Python: Data ingestion and automation
- PySpark: Distributed data processing
- AWS S3: Data lake storage
- AWS Glue: Managed ETL processing
- Glue Data Catalog: Metadata management
- Apache Airflow: Pipeline orchestration
- Amazon Redshift: Data warehouse
- dbt: SQL transformations and testing
- QuickSight: Business intelligence
- CloudWatch: Monitoring
- GitHub: Version control
- GitHub Actions: CI/CD

## 4. Data Lake Architecture

Bronze:
Raw source data.

Silver:
Cleaned, validated and standardized data.

Gold:
Business-ready analytical datasets.

## 5. Engineering Requirements

- Modular Python code
- Reusable PySpark transformations
- Incremental data processing
- Schema validation
- Duplicate detection
- Logging and exception handling
- Airflow retries and dependencies
- Automated testing
- CI/CD workflows
- Secure credential management

## 6. Development Environment

Local:
VS Code, Python, Git, Docker.

Cloud:
AWS S3, Glue, Redshift, QuickSight.

Orchestration:
Apache Airflow.

## 7. Expected Deliverables

A working end-to-end data pipeline,
documented source code, automated tests,
data warehouse and business dashboards.
