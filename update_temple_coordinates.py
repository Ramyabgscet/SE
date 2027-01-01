
import sqlite3
from pathlib import Path

DATABASE = Path("instance") / "heritage.db"

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

temple_coordinates = [
    ("virupaksha", 15.3350, 76.4600),
    ("chennakeshava", 13.1627, 75.8650),
    ("hoysaleswara", 13.2155, 75.9947),
    ("murudeshwar", 14.0945, 74.4845)
]

for slug, latitude, longitude in temple_coordinates:
    cursor.execute("""
        UPDATE temples
        SET latitude = ?, longitude = ?
        WHERE slug = ?
    """, (latitude, longitude, slug))

conn.commit()

print("Temple coordinates updated successfully!")

cursor.execute("""
    SELECT name_en, latitude, longitude
    FROM temples
""")

for row in cursor.fetchall():
    print(row)

conn.close()
