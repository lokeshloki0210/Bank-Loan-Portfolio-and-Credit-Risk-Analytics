
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "dataset" / "dataset.csv"

important_columns = [
    "id",
    "loan_amnt",
    "funded_amnt",
    "loan_status",
    "issue_d",
    "grade",
    "annual_inc"
]

print("Inspecting incomplete loan records...")

df = pd.read_csv(
    file_path,
    usecols=important_columns,
    low_memory=False
)

incomplete = df[df[important_columns].isna().any(axis=1)]

print("\nIncomplete records:", len(incomplete))
print("\nIncomplete record details:")
print(incomplete.to_string(index=False))

print("\n========== INSPECTION COMPLETED ==========")
