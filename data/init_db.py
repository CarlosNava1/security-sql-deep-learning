import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def run_sql_file(cursor, filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        sql = f.read()
    cursor.executescript(sql)

def main():
    db_path = BASE_DIR / "security.db"
    schema_path = BASE_DIR / "schema" / "create_tables.sql"
    data_path = BASE_DIR / "data" / "insert_sample_data.sql"

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    run_sql_file(cursor, schema_path)
    run_sql_file(cursor, data_path)

    conn.commit()
    conn.close()

    print("Database created and populated successfully.")

if __name__ == "__main__":
    main()
