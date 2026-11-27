import pandas as pd
from sqlalchemy import create_engine

# 1. Read cleaned CSV
titanic_data = pd.read_csv("titanic_cleaned_data.csv")

print("Rows loaded from CSV:", len(titanic_data))
print(titanic_data.head())

# 2. Connect to PostgreSQL
# Format:
# postgresql+psycopg2://username:password@localhost:5432/database_name
engine = create_engine(
    "postgresql+psycopg2://postgres:Sylvester1717,@localhost:5432/titanic_db"
)

# 3. Push DataFrame into PostgreSQL
titanic_data.to_sql(
    name="passengers",
    con=engine,
    if_exists="replace",
    index=False
)

print("\nData successfully pushed to PostgreSQL!")
print("Table name: passengers")
print("Database name: titanic_db")
