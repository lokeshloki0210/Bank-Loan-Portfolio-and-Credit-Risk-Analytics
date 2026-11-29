import pandas as pd
import os
from pathlib import Path



# Step 1: Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Step 2: Locate the CSV dataset
file_path = project_folder / "dataset" / "dataset.csv"

# Step 3: Check whether the file exists
print("Dataset exists:", file_path.exists())

if file_path.exists():

    # Step 4: Display the file size
    size_mb = os.path.getsize(file_path) / (1024 * 1024)
    print(f"Dataset size: {size_mb:.2f} MB")

    # Step 5: Read only five records
    df = pd.read_csv(file_path, nrows=5)

    # Step 6: Display the number of columns
    print("\nTotal columns:", len(df.columns))

    # Step 7: Display column names
    print("\nColumn names:")
    print(df.columns.tolist())

    # Step 8: Display sample records
    print("\nFirst five records:")
    print(df.head().to_string(index=False))

else:
    print("Dataset not found. Check the file path.")



# Locate the dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "dataset" / "dataset.csv"

# Store our analysis results
total_rows = 0
missing_values = None
loan_status_counts = {}
unique_loan_ids = set()
duplicate_ids = 0
date_min = None
date_max = None

# Process CSV in chunks
print("Starting data quality analysis...")

print("\n========== ANALYSIS COMPLETED ==========")