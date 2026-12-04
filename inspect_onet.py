
import csv
from pathlib import Path

FILE_PATH = Path("data/external/onet/software_skills.csv")

if not FILE_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found: {FILE_PATH.resolve()}"
    )

print("=" * 60)
print("O*NET SOFTWARE SKILLS DATASET INSPECTION")
print("=" * 60)

with open(FILE_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    columns = reader.fieldnames

    print("\n1. COLUMN NAMES")
    print("-" * 60)

    for column in columns:
        print(column)

    print("\n2. FIRST FIVE RECORDS")
    print("-" * 60)

    row_count = 0

    for row in reader:
        if row_count < 5:
            print(row)

        row_count += 1

    print("\n3. DATASET STATISTICS")
    print("-" * 60)
    print("Total records:", row_count)
    print("Total columns:", len(columns))
