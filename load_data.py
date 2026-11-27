
# importing the necessary library

import pandas as pd

titanic_data = pd.read_csv("titanic.csv")

print("Titanic Data loaded successfully")
print("\n=========================================")
print("\nThe shape of the titanic data is : ",titanic_data.shape)
print("\nStatistical Summary of the data ")
print("\n=========================================")
print(titanic_data.describe())
print("\nInformation about the data")
print("\n=========================================")
print(titanic_data.info())
print("\n=========================================")
print("\nFirst 5 Rows of the data")
print(titanic_data.head())
