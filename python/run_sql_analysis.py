import sqlite3
from pathlib import Path

DB_FILE = "data/customer_churn.db"

SQL_FILES = [
    "sql/01_data_quality.sql",
    "sql/02_customer_analysis.sql",
    "sql/03_churn_analysis.sql",
    "sql/04_retention_analysis.sql"
]

conn = sqlite3.connect(DB_FILE)

print("\n========================================")
print("SQL BUSINESS ANALYSIS")
print("========================================")

for sql_file in SQL_FILES:

    print("\n========================================")
    print(f"RUNNING: {sql_file}")
    print("========================================")

    sql = Path(sql_file).read_text(encoding="utf-8")

    statements = [
        statement.strip()
        for statement in sql.split(";")
        if statement.strip()
    ]

    for number, statement in enumerate(statements, start=1):

        print(f"\n--- Query {number} ---")

        try:
            cursor = conn.execute(statement)

            if cursor.description:
                columns = [
                    column[0]
                    for column in cursor.description
                ]

                rows = cursor.fetchall()

                print(" | ".join(columns))

                for row in rows:
                    print(" | ".join(str(value) for value in row))

        except Exception as error:
            print("ERROR:", error)

conn.close()

print("\n========================================")
print("SQL ANALYSIS EXECUTION COMPLETED")
print("========================================")