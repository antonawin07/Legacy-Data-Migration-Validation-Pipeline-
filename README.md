# SQL Data Migration & Validation Pipeline

An end-to-end data migration pipeline built with **Python, Pandas, SQL and MySQL** to simulate the migration of legacy CSV data into a relational database.

The project focuses on **data profiling, data quality checks, cleaning, rejected-record handling, automated migration and source-to-target validation**.

---

## Project Overview

Legacy systems often contain data-quality issues such as:

- Duplicate records
- Missing values
- Invalid prices
- Invalid quantities
- Invalid customer references
- Invalid product references

This project simulates a real-world migration workflow where raw legacy data is first analyzed and cleaned before being migrated into a structured MySQL database.

The complete process is automated using Python.

```text
Legacy CSV Data
      |
      v
Data Profiling
      |
      v
Data Cleaning
      |
      +--------------------+
      |                    |
      v                    v
Cleaned Data          Rejected Records
      |
      v
MySQL Migration
      |
      v
Source-to-Target Validation
      |
      v
PASS / FAIL