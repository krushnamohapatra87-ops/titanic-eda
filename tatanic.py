import pandas as pd
import seaborn as sns

# 1. Load the Titanic dataset
print("Loading the Titanic dataset...\n")
df = sns.load_dataset('titanic')

# 2. View the first 5 rows
print("--- First 5 Rows (df.head()) ---")
print(df.head())
print("\n" + "="*50 + "\n")

# 3. View the structural info (data types, missing values)
print("--- Dataset Info (df.info()) ---")
df.info()
print("\n" + "="*50 + "\n")

# 4. View the statistical summary
print("--- Statistical Breakdown (df.describe()) ---")
print(df.describe())