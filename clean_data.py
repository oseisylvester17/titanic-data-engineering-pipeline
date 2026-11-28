import pandas as pd

titanic_data = pd.read_csv("titanic.csv")

# check the original shape
print("\nOriginal Shape : ", titanic_data.shape)

# Removing duplicate rows
titanic_data = titanic_data.drop_duplicates()

# make column names clean and lowercase
titanic_data.columns = titanic_data.columns.str.strip().str.lower()

print("\nColumns after cleaning")
print(titanic_data.columns.to_list())

# Remove extra spaces from text columns
text_columns = ["name", "sex", "ticket", "cabin", "embarked"]
for col in text_columns:
    if col in titanic_data.columns:
       titanic_data[col] =  titanic_data[col].astype("string").str.strip()


# fill missing age with meadian
median_age = titanic_data["age"].median()
titanic_data["age"] = titanic_data["age"].fillna(median_age)


# drop cabin because too much values are missing
titanic_data = titanic_data.drop(columns = ["cabin"])
print(titanic_data.columns.to_list())


#  filling missing embarked with most
most_common_embark = titanic_data["embarked"].mode()[0]
titanic_data["embarked"] =  titanic_data["embarked"].fillna(most_common_embark)

# change datatypes
titanic_data["passengerid"] = titanic_data["passengerid"].astype(int)
titanic_data["survived"] = titanic_data["survived"].astype(int)
titanic_data["pclass"] = titanic_data["pclass"].astype(int)
titanic_data["sibsp"] = titanic_data["sibsp"].astype(int)
titanic_data["parch"] = titanic_data["parch"].astype(int)
titanic_data["age"] = titanic_data["age"].astype(float)
titanic_data["fare"] = titanic_data["fare"].astype(float)

# check result
print("\nMissing values after cleaning")
print(titanic_data.isnull().sum())

print("\nData Types")
print(titanic_data.dtypes)

print("\nCleaned Shape : ", titanic_data.shape)

print("\nFirst 5 cleaned rows")
print(titanic_data.head(5))

# saved clean data
titanic_data.to_csv("titanic_cleaned_data.csv", index=False)
print("\nClean file saved as titanic_cleaned_data.csv")
