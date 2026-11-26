
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "database", "sales.db")

SQL_PATH = os.path.join(BASE_DIR, "sql", "analysis.sql")


def run_analysis():

    print("\n========== SALES SQL ANALYSIS ==========")

    connection = sqlite3.connect(DB_PATH)

    with open(SQL_PATH, "r") as file:
        sql_content = file.read()

    queries = [
        query.strip()
        for query in sql_content.split(";")
        if query.strip()
    ]

    for index, query in enumerate(queries, start=1):

        print(f"\n--- Analysis {index} ---")

        cursor = connection.execute(query)

        columns = [description[0] for description in cursor.description]

        print(" | ".join(columns))

        for row in cursor.fetchall():
            print(" | ".join(str(value) for value in row))

    connection.close()

    print("\n========== ANALYSIS COMPLETED ==========")


if __name__ == "__main__":
    run_analysis()
