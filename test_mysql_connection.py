
import mysql.connector
from getpass import getpass

password = getpass("Enter your MySQL password: ")

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="bank_loan_analytics"
    )

    print("MySQL connection successful!")
    print("Connected database: bank_loan_analytics")

    connection.close()

except mysql.connector.Error as error:
    print("Connection failed:", error)
