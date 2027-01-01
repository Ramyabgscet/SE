
import sqlite3
from pathlib import Path

db_path = Path("instance") / "heritage.db"

print("Database path:", db_path.resolve())
print("Database exists:", db_path.exists())

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

cursor.execute("""
    SELECT name FROM sqlite_master
    WHERE type='table' AND name='temples'
""")

print("Temple table:", cursor.fetchone())

cursor.execute("SELECT * FROM temples")
temples = cursor.fetchall()

print("Number of temples:", len(temples))

for temple in temples:
    print(temple)

connection.close()
