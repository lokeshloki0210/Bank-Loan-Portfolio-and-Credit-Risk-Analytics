
import pandas as pd
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
input_file = project_folder / "dataset" / "dataset.csv"
output_file = project_folder / "dataset" / "cleaned_loans.csv"

total_rows = 0
valid_rows = 0

print("Starting dataset cleaning...")

# Read the original CSV in chunks
first_chunk = True

for chunk in pd.read_csv(
    input_file,
    chunksize=100000,
    low_memory=False
):

    total_rows += len(chunk)

    # Keep only rows with numeric loan IDs
    numeric_ids = pd.to_numeric(
        chunk["id"],
        errors="coerce"
    )

    clean_chunk = chunk[numeric_ids.notna()].copy()

    valid_rows += len(clean_chunk)

    # Write cleaned records to output CSV
    clean_chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    first_chunk = False

    print(f"Processed {total_rows:,} records")

print("\n========== CLEANING REPORT ==========")
print(f"Original records: {total_rows:,}")
print(f"Valid loan records: {valid_rows:,}")
print(f"Removed summary rows: {total_rows - valid_rows:,}")
print(f"Cleaned file: {output_file}")
print("\n========== CLEANING COMPLETED ==========")
