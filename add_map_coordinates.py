
import sqlite3

db = sqlite3.connect("instance/heritage.db")

tables = [
    "temples",
    "dance_forms",
    "festivals"
]

for table in tables:

    columns = [
        row[1] for row in db.execute(
            f"PRAGMA table_info({table})"
        ).fetchall()
    ]

    if "latitude" not in columns:
        db.execute(
            f"ALTER TABLE {table} ADD COLUMN latitude REAL"
        )

    if "longitude" not in columns:
        db.execute(
            f"ALTER TABLE {table} ADD COLUMN longitude REAL"
        )

    print(f"Coordinates added/verified for {table}")

db.commit()
db.close()

print("\nMap database preparation completed!")
