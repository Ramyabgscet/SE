import sqlite3

conn = sqlite3.connect("instance/heritage.db")
cursor = conn.cursor()

rows = cursor.execute(
    "SELECT name_en, region_en FROM dance_forms"
).fetchall()

for row in rows:
    print(row)

conn.close()