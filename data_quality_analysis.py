
import pandas as pd
from pathlib import Path

# Locate the dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "dataset" / "dataset.csv"

# Variables to store results
total_rows = 0
missing_values = None
loan_status_counts = {}
unique_loan_ids = set()
duplicate_ids = 0
date_min = None
date_max = None

print("Starting data quality analysis...")

# Read dataset in chunks
for chunk in pd.read_csv(file_path, chunksize=100000, low_memory=False):

    total_rows += len(chunk)

    # 1. Count missing values
    current_missing = chunk.isna().sum()

    if missing_values is None:
        missing_values = current_missing
    else:
        missing_values += current_missing

    # 2. Check duplicate loan IDs
    ids = chunk["id"].dropna()

    for loan_id in ids:
        if loan_id in unique_loan_ids:
            duplicate_ids += 1
        else:
            unique_loan_ids.add(loan_id)

    # 3. Count loan statuses
    status_counts = chunk["loan_status"].value_counts(dropna=False)

    for status, count in status_counts.items():
        loan_status_counts[status] = (
            loan_status_counts.get(status, 0) + count
        )

    # 4. Find earliest and latest issue dates
    dates = pd.to_datetime(
        chunk["issue_d"],
        format="%b-%Y",
        errors="coerce"
    ).dropna()

    if not dates.empty:
        chunk_min = dates.min()
        chunk_max = dates.max()

        if date_min is None or chunk_min < date_min:
            date_min = chunk_min

        if date_max is None or chunk_max > date_max:
            date_max = chunk_max

    print(f"Processed {total_rows:,} records")

# Display final report
print("\n========== DATA QUALITY REPORT ==========")

print("\n1. TOTAL RECORDS")
print(f"Total rows: {total_rows:,}")

print("\n2. MISSING VALUES")
print(missing_values.sort_values(ascending=False).to_string())

print("\n3. DUPLICATE LOAN IDs")
print(f"Duplicate IDs: {duplicate_ids:,}")

print("\n4. LOAN STATUS DISTRIBUTION")
for status, count in sorted(
    loan_status_counts.items(),
    key=lambda item: item[1],
    reverse=True
):
    print(f"{status}: {count:,}")

print("\n5. ISSUE DATE RANGE")
print("Earliest:", date_min)
print("Latest:", date_max)

print("\n========== ANALYSIS COMPLETED ==========")
