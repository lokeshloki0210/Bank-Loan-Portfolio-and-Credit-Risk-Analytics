
import csv
import mysql.connector
from getpass import getpass
from pathlib import Path

# Locate the project folder and cleaned dataset
project_folder = Path(__file__).resolve().parent.parent
csv_file = project_folder / "dataset" / "cleaned_loans.csv"

# Map CSV column names to your existing MySQL table columns
column_mapping = {
    "id": "id",
    "loan_amnt": "loan_amount",
    "funded_amnt": "funded_amount",
    "term": "term",
    "int_rate": "intrest_rate",
    "installment": "installement",
    "annual_inc": "annual_income",
    "emp_length": "emp_lenght",
    "home_ownership": "home_ownership",
    "verification_status": "verification_status",
    "addr_state": "address_state",
    "grade": "grade",
    "sub_grade": "sub_grade",
    "dti": "ddti",
    "fico_range_low": "fico_range_low",
    "fico_range_high": "fico_range_high",
    "delinq_2yrs": "delinq_2yrs",
    "loan_status": "loan_status",
    "out_prncp": "out_prncp",
    "total_pymnt": "total_pymnt",
    "total_rec_prncp": "total_rec_prncp",
    "total_rec_int": "total_rec_int",
    "recoveries": "recoveries",
    "purpose": "purpose",
    "issue_d": "issue_d",
    "last_pymnt_d": "last_paymnt_d"
}

BATCH_SIZE = 5000
connection = None

try:
    # Ask for MySQL password securely
    password = getpass("Enter your MySQL password: ")

    print("Connecting to MySQL...")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="bank_loan_analytics"
    )

    cursor = connection.cursor()

    # Prevent accidental duplicate imports
    cursor.execute("SELECT COUNT(*) FROM loans")
    existing_records = cursor.fetchone()[0]

    if existing_records > 0:
        raise Exception(
            f"Table already contains {existing_records:,} records. "
            "Import stopped to prevent duplicates."
        )

    # Prepare INSERT query
    mysql_columns = list(column_mapping.values())
    placeholders = ", ".join(["%s"] * len(mysql_columns))
    column_names = ", ".join(f"`{col}`" for col in mysql_columns)

    insert_query = (
        f"INSERT INTO loans ({column_names}) "
        f"VALUES ({placeholders})"
    )

    batch = []
    total_inserted = 0

    print("Starting CSV import...")

    with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:
            values = []

            for csv_column in column_mapping:
                value = row[csv_column]

                if value == "":
                    value = None

                values.append(value)

            batch.append(tuple(values))

            if len(batch) >= BATCH_SIZE:
                cursor.executemany(insert_query, batch)
                connection.commit()

                total_inserted += len(batch)

                print(f"Imported {total_inserted:,} records")

                batch.clear()

        # Insert remaining records
        if batch:
            cursor.executemany(insert_query, batch)
            connection.commit()
            total_inserted += len(batch)

    print("\n========== IMPORT COMPLETED ==========")
    print(f"Total imported records: {total_inserted:,}")

except Exception as error:
    if connection and connection.is_connected():
        connection.rollback()

    print("\nImport failed:", error)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("MySQL connection closed.")
