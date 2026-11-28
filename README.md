# Titanic Data Engineering and Analytics Pipeline

## Project Overview

This project demonstrates an end-to-end data engineering and analytics workflow using the Titanic passenger dataset.

It covers data inspection, data cleaning, PostgreSQL database integration, SQL-based analysis, and interactive data visualization using Metabase.

The project transforms raw passenger data into a structured dataset that can be queried and used to generate meaningful analytical insights.

## Project Objectives

- Inspect and understand raw datasets using Python.
- Identify and handle missing values and data quality issues.
- Clean and prepare data for database storage.
- Load structured data into PostgreSQL.
- Perform analytical queries using SQL.
- Build interactive dashboards and visualizations using Metabase.
- Demonstrate a reproducible data engineering workflow.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and automation |
| Pandas | Data inspection and cleaning |
| PostgreSQL | Relational database storage |
| SQL | Data querying and analysis |
| Metabase | Data visualization and dashboards |
| Docker | Containerization |
| Git and GitHub | Version control and project hosting |

## Project Structure

```text
titanic-data-engineering-pipeline/
│
├── metabase_data/
│   ├── Passenger Distribution by Class.png
│   ├── Passenger Survival Comparison.png
│   ├── Survival Rate by Age Group.png
│   ├── Survival Rate by Embarkation Port.png
│   ├── Survival Rate by Family Size.png
│   ├── Survival Rate by Fare Category.png
│   ├── Survival Rate by Passenger Class.png
│   └── Survival by Gender.png
│
├── clean_data.py
├── inspect_data.py
├── load_data.py
├── push_to_postgres.py
├── titanic.csv
├── titanic_cleaned_data.csv
├── README.md
└── .gitignore
```

## Data Pipeline

### 1. Data Inspection

The raw Titanic dataset was inspected using Python and Pandas to understand:

- Dataset dimensions and structure.
- Data types.
- Missing values.
- Duplicate records.
- Unique categorical values.
- Descriptive statistics.

### 2. Data Cleaning

The dataset was cleaned using Pandas.

The process included:

- Handling missing values.
- Correcting data types.
- Preparing columns for analysis.
- Exporting the cleaned dataset to CSV.

### 3. Database Integration

PostgreSQL was used to store the cleaned Titanic dataset.

Python scripts were developed to support data loading and database integration.

### 4. SQL Analytics

SQL queries were used to investigate passenger survival patterns, including:

- Overall survival and death counts.
- Survival rates by gender.
- Survival rates by passenger class.
- Survival rates by age group.
- Survival rates by embarkation port.
- Survival rates by family size.
- Survival rates by fare category.
- Survival patterns across gender and passenger class.
- Passenger distribution by class.
- Missing-value analysis.

### 5. Data Visualization

Metabase was used to create visualizations and dashboards to communicate analytical findings.

## Dashboard Screenshots

The following screenshots showcase selected visualizations created in Metabase.

### Passenger Survival Comparison

![Passenger Survival Comparison](metabase_data/Metabase-Titanic Passenger Survival Comparison-28_11_2026, 13_43_12.png)

### Survival by Gender

![Survival by Gender](metabase_data/Metabase-Titanic Survival by Gender-28_11_2026, 13_43_18.png)

### Survival Rate by Passenger Class

![Survival Rate by Passenger Class](metabase_data/Metabase-Titanic Survival Rate by Passenger Class.-28_11_2026, 13_43_26.png)

### Survival Rate by Age Group

![Survival Rate by Age Group](metabase_data/Metabase-Titanic Survival Rate by Age Group-28_11_2026, 13_44_45.png)

### Survival Rate by Fare Category

![Survival Rate by Fare Category](metabase_data/Metabase-Titanic Survival Rate by Fare Category-28_11_2026, 13_44_06.png)

### Survival Rate by Embarkation Port

![Survival Rate by Embarkation Port](metabase_data/Metabase-Titanic Survival Rate by Embarkation Port-28_11_2026, 13_45_07.png)

### Survival Rate by Family Size

![Survival Rate by Family Size](metabase_data/Metabase-Titanic Survival Rate by Family Size-28_11_2026, 13_44_58.png)

### Passenger Distribution by Class

![Passenger Distribution by Class](metabase_data/Metabase-Titanic Passenger Distribution by Class-28_11_2026, 13_44_52.png)

### Additional Passenger Class Visualization

![Passenger Class Analysis](metabase_data/Metabase-Titanic Survival Rate by Passenger Class.-28_11_2026, 13_45_13.png)

## Key Findings

The Titanic dataset contains 891 passenger records.

| Metric | Result |
|---|---:|
| Total passengers | 891 |
| Survivors | 342 |
| Deaths | 549 |
| Overall survival rate | 38.38% |

The analysis provides insights into how passenger characteristics such as gender, age, passenger class, fare, and family size relate to survival outcomes.

## Installation and Setup

### Prerequisites

Before running this project, ensure you have installed:

- Python 3
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/oseisylvester17/titanic-data-engineering-pipeline.git
```

### 2. Navigate into the Project Directory

```bash
cd titanic-data-engineering-pipeline
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

On Ubuntu/Linux:

```bash
source venv/bin/activate
```

### 5. Install Required Packages

```bash
pip install pandas sqlalchemy psycopg2-binary
```

### 6. Run the Python Scripts

Inspect the dataset:

```bash
python inspect_data.py
```

Clean the dataset:

```bash
python clean_data.py
```

Run the database loading script:

```bash
python load_data.py
```

Run the PostgreSQL integration script:

```bash
python push_to_postgres.py
```

**Note:** Configure your PostgreSQL database connection details before running the database scripts. Do not publish database passwords or other credentials.

## Skills Demonstrated

- Python programming.
- Data inspection and preprocessing.
- Data quality management.
- Relational database concepts.
- PostgreSQL integration.
- SQL analytics.
- Data visualization.
- Dashboard development.
- Git and GitHub version control.
- Reproducible data workflows.

## Future Improvements

- Automate the pipeline with Apache Airflow or Prefect.
- Introduce dbt for SQL-based transformations.
- Implement data validation and quality checks.
- Containerize the complete pipeline using Docker Compose.
- Build automated reporting and monitoring.

## Author

**Sylvester Osei**

BSc Statistical Data Science (First Class Honours)  
University of Mines and Technology (UMaT), Ghana

GitHub: [oseisylvester17](https://github.com/oseisylvester17)

## Acknowledgements

The Titanic dataset is a widely used educational dataset for data analysis and machine learning practice. This project uses it to demonstrate practical data engineering and analytics concepts.
