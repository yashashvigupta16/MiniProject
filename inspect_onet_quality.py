
import pandas as pd

FILE_PATH = "data/external/onet/software_skills.csv"

df = pd.read_csv(FILE_PATH)

print("=" * 60)
print("O*NET DATA QUALITY ANALYSIS")
print("=" * 60)

# 1. Dataset shape
print("\n1. DATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Missing values
print("\n2. MISSING VALUES")
print(df.isnull().sum())

# 3. Duplicate records
print("\n3. DUPLICATE RECORDS")
print("Total duplicates:", df.duplicated().sum())

# 4. Unique occupations
print("\n4. UNIQUE OCCUPATIONS")
print("Total occupations:", df["Title"].nunique())

# 5. Unique software examples
print("\n5. UNIQUE SOFTWARE EXAMPLES")
print("Total software examples:", df["Workplace Example"].nunique())

# 6. Most common software examples
print("\n6. TOP 15 SOFTWARE EXAMPLES")
print(
    df["Workplace Example"]
    .value_counts()
    .head(15)
)

# 7. Hot technology distribution
print("\n7. HOT TECHNOLOGY DISTRIBUTION")
print(df["Hot Technology"].value_counts(dropna=False))

# 8. In-demand distribution
print("\n8. IN-DEMAND DISTRIBUTION")
print(df["In Demand"].value_counts(dropna=False))

print("\n" + "=" * 60)
print("INSPECTION COMPLETED")
print("=" * 60)
