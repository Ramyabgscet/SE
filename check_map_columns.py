
import sqlite3

db = sqlite3.connect("instance/heritage.db")

tables = [
    "heritage_sites",
    "temples",
    "dance_forms",
    "festivals"
]

for table in tables:
    print("\nTABLE:", table)

    columns = db.execute(
        f"PRAGMA table_info({table})"
    ).fetchall()

    for column in columns:
        print(column[1])

db.close()
