
import pandas as pd
from pathlib import Path

# File paths
INPUT_PATH = Path("data/external/onet/software_skills.csv")
OUTPUT_PATH = Path("data/processed/onet_software_skills.csv")

print("=" * 60)
print("O*NET DATASET PREPROCESSING")
print("=" * 60)

# 1. Load dataset
df = pd.read_csv(INPUT_PATH)

print("\nOriginal shape:", df.shape)

# 2. Standardize column names
df.columns = [
    column.strip()
    .lower()
    .replace(" ", "_")
    for column in df.columns
]

# 3. Remove unnecessary whitespace from text columns
text_columns = df.select_dtypes(include="object").columns

for column in text_columns:
    df[column] = df[column].str.strip()

# 4. Standardize technology flags
df["hot_technology"] = df["hot_technology"].map({
    "Y": True,
    "N": False
})

df["in_demand"] = df["in_demand"].map({
    "Y": True,
    "N": False
})

# 5. Create normalized software names
df["software_normalized"] = (
    df["workplace_example"]
    .str.lower()
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

# 6. Validate important columns
required_columns = [
    "o*net-soc_code",
    "title",
    "workplace_example",
    "element_name",
    "hot_technology",
    "in_demand",
    "software_normalized"
]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")

if df[required_columns].isnull().any().any():
    raise ValueError("Unexpected missing values found after preprocessing.")

# 7. Save processed dataset
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)

# 8. Display results
print("\nPreprocessing completed successfully.")

print("\nProcessed shape:", df.shape)

print("\nProcessed columns:")
for column in df.columns:
    print("-", column)

print("\nSample processed records:")
print(df.head(5).to_string(index=False))

print("\nOutput saved to:", OUTPUT_PATH)

print("\n" + "=" * 60)
