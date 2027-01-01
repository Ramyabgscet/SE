
import sqlite3
from pathlib import Path

DATABASE = Path("instance/heritage.db")

connection = sqlite3.connect(DATABASE)

connection.execute("""
UPDATE heritage_sites
SET image = ?
WHERE slug = ?
""", ("pattadakal.jpg", "pattadakal"))

connection.execute("""
UPDATE heritage_sites
SET image = ?
WHERE slug = ?
""", ("somanathapura.jpg", "somanathapura-keshava-temple"))

connection.commit()

print("Image values updated successfully!")

connection.close()
