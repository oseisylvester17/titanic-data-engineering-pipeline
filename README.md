# Titanic Data Engineering and Analytics Project

## Project Overview

This project demonstrates an end-to-end data engineering and analytics workflow using the Titanic passenger dataset.

The project covers data inspection, data cleaning, Python-based data processing, PostgreSQL database integration, and interactive dashboard development using Metabase.

The objective is to transform raw passenger data into structured, analysis-ready information and use SQL and business intelligence visualizations to uncover patterns associated with passenger survival.

## Project Objectives

- Inspect and understand the structure and quality of raw Titanic data.
- Identify and handle missing values and inconsistencies.
- Clean and prepare data using Python.
- Load processed data into PostgreSQL.
- Perform analytical queries using SQL.
- Build interactive visualizations and dashboards with Metabase.
- Communicate findings through data-driven insights.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data inspection and cleaning |
| Pandas | Data manipulation and preprocessing |
| PostgreSQL | Relational database storage |
| SQL | Data analysis and querying |
| Metabase | Data visualization and dashboard development |
| Docker | Running Metabase |
| Git and GitHub | Version control and project hosting |

## Project Structure

```text
titanic_project/
│
├── README.md
├── clean_data.py
├── inspect_data.py
├── load_data.py
├── push_to_postgres.py
│
├── titanic.csv
├── titanic_cleaned_data.csv
│
└── metabase_data/
        └── dashboard screenshots
```

## Project Workflow

### 1. Data Inspection

The raw Titanic dataset is inspected to understand:

- Number of records and columns.
- Data types.
- Missing values.
- Duplicate records.
- General statistical summaries.

Script: `inspect_data.py`

### 2. Data Cleaning

Python is used to prepare the dataset for analysis.

The cleaning process is implemented in:

`clean_data.py`

The cleaned dataset is saved as:

`titanic_cleaned_data.csv`

### 3. Database Integration

PostgreSQL is used to store and manage the processed Titanic dataset.

The project includes scripts for loading and transferring data into PostgreSQL:

- `load_data.py`
- `push_to_postgres.py`

### 4. SQL Analysis

SQL queries are used to investigate passenger survival patterns, including:

- Overall survival and death counts.
- Overall survival rate.
- Survival by gender.
- Survival by passenger class.
- Survival by age group.
- Survival by embarkation port.
- Survival by family size.
- Survival by fare category.
- Survival by gender and passenger class.
- Passenger distribution by class.
- Dataset missing-value analysis.

### 5. Data Visualization with Metabase

Metabase is used to build interactive visualizations and a Titanic Analytics Dashboard.

The dashboard presents key performance indicators, passenger survival comparisons, and demographic analysis.

## Key Findings

The standard Titanic dataset contains 891 passenger records.

| Metric | Result |
|---|---:|
| Total passengers | 891 |
| Survivors | 342 |
| Deaths | 549 |
| Overall survival rate | 38.38% |

Further analysis investigates how survival rates vary across gender, passenger class, age, family size, fare categories, and embarkation ports.

## Dashboard Screenshots

Screenshots of the Metabase visualizations and dashboard are available in the `metabase_data/` directory.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/titanic_project.git
cd titanic_project
```

### 2. Create a Python virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install the project dependencies

Install the dependencies required by the Python scripts.

### 4. Run the data inspection script

```bash
python inspect_data.py
```

### 5. Run the data cleaning script

```bash
python clean_data.py
```

### 6. Load the data into PostgreSQL

Configure your PostgreSQL connection details securely, then run the relevant loading scripts.

### 7. Connect Metabase

Connect Metabase to the PostgreSQL database and execute the SQL analyses to reproduce the dashboard.

## Learning Outcomes

This project demonstrates practical experience in:

- Python-based data processing.
- Data quality assessment and cleaning.
- Relational database management.
- SQL aggregation and analytical queries.
- PostgreSQL integration.
- Business intelligence and dashboard development.
- End-to-end data workflow development.

## Future Improvements

- Automate the data pipeline using Apache Airflow or Prefect.
- Introduce dbt for SQL transformation and data modelling.
- Containerize the complete application using Docker Compose.
- Implement automated data quality checks.
- Add more advanced statistical and predictive analyses.

## Author

Sylvester Osei

BSc Statistical Data Science (First Class Honours)
University of Mines and Technology (UMaT), Ghana


Interests: Data Engineering and Analytics, Data Science.

