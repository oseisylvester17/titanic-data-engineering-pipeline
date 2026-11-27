# Titanic Passenger Survival Analysis

This project analyzes the Kaggle Titanic dataset using Python, pandas, PostgreSQL, and Metabase.

## Tools used

- Ubuntu Linux
- Python 3
- pandas
- PostgreSQL
- SQLAlchemy
- psycopg2
- Git and GitHub

## Project workflow

1. Downloaded the Titanic dataset.
2. Loaded and inspected the dataset using pandas.
3. Cleaned missing values and standardized column names.
4. Converted columns to appropriate data types.
5. Saved the cleaned dataset as `titanic_clean.csv`.
6. Created a PostgreSQL database named `titanic_db`.
7. Loaded the cleaned data into a PostgreSQL table named `passengers`.

## Analysis questions

- How many passengers survived?
- What was the survival rate by sex?
- What was the survival rate by passenger class?
- What was the average age of survivors and non-survivors?
- How did survival differ by embarkation port?

## Files

- `load_data.py`: loads and inspects the raw Titanic dataset.
- `clean_data.py`: cleans the dataset and saves `titanic_clean.csv`.
- `push_to_postgres.py`: loads the cleaned dataset into PostgreSQL.
- `README.md`: project documentation.

## How to run

1. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install pandas sqlalchemy psycopg2-binary
```

3. Clean the dataset:

```bash
python3 clean_data.py
```

4. Push the cleaned dataset to PostgreSQL:

```bash
python3 push_to_postgres.py
```

## Database

```text
Database: titanic_db
Table: passengers
```


