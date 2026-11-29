
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "dataset" / "dataset.csv"

selected_columns = [
    "id",
    "loan_amnt",
    "funded_amnt",
    "term",
    "int_rate",
    "installment",
    "annual_inc",
    "emp_length",
    "home_ownership",
    "verification_status",
    "addr_state",
    "grade",
    "sub_grade",
    "dti",
    "fico_range_low",
    "fico_range_high",
    "delinq_2yrs",
    "loan_status",
    "out_prncp",
    "total_pymnt",
    "total_rec_prncp",
    "total_rec_int",
    "recoveries",
    "purpose",
    "issue_d",
    "last_pymnt_d"
]

total_rows = 0
missing_counts = pd.Series(0, index=selected_columns)

print("Checking selected columns...")

for chunk in pd.read_csv(
    file_path,
    usecols=selected_columns,
    chunksize=100000,
    low_memory=False
):
    total_rows += len(chunk)
    missing_counts += chunk.isna().sum()

    print(f"Processed {total_rows:,} records")

report = pd.DataFrame({
    "Missing_Values": missing_counts,
    "Available_Values": total_rows - missing_counts,
    "Missing_Percentage": (
        missing_counts / total_rows * 100
    ).round(2)
})

report = report.sort_values(
    by="Missing_Percentage",
    ascending=False
)

print("\n========== SELECTED COLUMN REPORT ==========")
print(report.to_string())
print("\nTotal records:", f"{total_rows:,}")
print("\n========== ANALYSIS COMPLETED ==========")
