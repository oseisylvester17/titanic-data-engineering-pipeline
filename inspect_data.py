import pandas as pd

titanic_data = pd.read_csv("titanic.csv")

# checking for missing values
missingness_per_column = " Missingness Per Column"
print(missingness_per_column)
print(titanic_data.isnull().sum())

# checking for duplicates
duplications =  "Duplications"
duplicated_row = titanic_data.duplicated().sum()
print("\nduplications")
print(duplicated_row) 

# checking for unique sex
unique_sex = "Unique Sex"
print("\n unique_sex")
print(titanic_data["Sex"].unique())
print("\nSex Statistics")
print(titanic_data["Sex"].value_counts())

# checking for unique Embarkation
unique_embarkation = "Unique Embarkation"
print("\nunique_embarkation")
print(titanic_data["Embarked"].unique())
print("\nEmbarkation Statistics")
print(titanic_data["Embarked"].value_counts())

# getting information about Age 
print("\nAge Statistics")
print(titanic_data["Age"].describe())
