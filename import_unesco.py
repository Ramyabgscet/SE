"""
Import selected Karnataka-related UNESCO World Heritage records
into the existing Karnataka Heritage Connect SQLite database.

Place this file and whc001.xlsx in your project root:
karnataka_heritage/
    app.py
    instance/heritage.db
    whc001.xlsx
    import_unesco.py

Run:
    python import_unesco.py
"""

import json
import sqlite3
from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
EXCEL_FILE = PROJECT_DIR / "whc001.xlsx"
DATABASE = PROJECT_DIR / "instance" / "heritage.db"

# These are the Karnataka records/components selected from this workbook.
# Hampi, Belur and Halebidu are already in the user's database, so they are
# intentionally not inserted again.
RECORDS_TO_IMPORT = [
    {
        "slug": "pattadakal",
        "name_en": "Group of Monuments at Pattadakal",
        "name_kn": "ಪಟ್ಟದಕಲ್ಲಿನ ಸ್ಮಾರಕ ಸಮೂಹ",
        "district_en": "Bagalkot",
        "district_kn": "ಬಾಗಲಕೋಟೆ",
        "description_en": None,  # Filled from the UNESCO workbook below.
        "description_kn": (
            "ಪಟ್ಟದಕಲ್ಲು ಚಾಲುಕ್ಯರ ಕಾಲದ ವಿಶಿಷ್ಟ ಸ್ಮಾರಕ ಸಮೂಹವಾಗಿದ್ದು, "
            "ಉತ್ತರ ಮತ್ತು ದಕ್ಷಿಣ ಭಾರತದ ದೇವಾಲಯ ವಾಸ್ತುಶೈಲಿಗಳ ಸುಂದರ ಸಂಯೋಜನೆಯನ್ನು ತೋರಿಸುತ್ತದೆ."
        ),
        "latitude": 15.9492496667,
        "longitude": 75.8136276667,
        "unesco_year": 1987,
        "unesco_id": "239",
        "source_url": "https://whc.unesco.org/en/list/239/",
        "unesco_name": "Group of Monuments at Pattadakal",
    },
    {
        "slug": "somanathapura-keshava-temple",
        "name_en": "Keshava Temple, Somanathapura",
        "name_kn": "ಸೋಮನಾಥಪುರದ ಚೆನ್ನಕೇಶವ ದೇವಾಲಯ",
        "district_en": "Mysuru",
        "district_kn": "ಮೈಸೂರು",
        "description_en": None,  # Filled from the UNESCO workbook below.
        "description_kn": (
            "ಸೋಮನಾಥಪುರದ ಚೆನ್ನಕೇಶವ ದೇವಾಲಯವು ಹೊಯ್ಸಳ ವಾಸ್ತುಶೈಲಿಯ ಪ್ರಮುಖ ಉದಾಹರಣೆಯಾಗಿದೆ. "
            "ಇದು ಹೊಯ್ಸಳರ ಪವಿತ್ರ ಸ್ಮಾರಕ ಸಮೂಹದ ಭಾಗವಾಗಿದೆ."
        ),
        "latitude": 12.2759694445,
        "longitude": 76.8817916667,
        "unesco_year": 2023,
        "unesco_id": "1670",
        "source_url": "https://whc.unesco.org/en/list/1670/",
        "unesco_name": "Sacred Ensembles of the Hoysalas",
    },
]


def add_column_if_missing(connection, table, column, sql_type):
    existing = {
        row[1] for row in connection.execute(f"PRAGMA table_info({table})")
    }
    if column not in existing:
        connection.execute(f"ALTER TABLE {table} ADD COLUMN {column} {sql_type}")


def main():
    if not EXCEL_FILE.exists():
        raise FileNotFoundError(
            f"Excel file not found: {EXCEL_FILE}\n"
            "Copy whc001.xlsx into the same folder as import_unesco.py."
        )

    if not DATABASE.exists():
        raise FileNotFoundError(
            f"Database not found: {DATABASE}\n"
            "Make sure your existing Flask project has instance/heritage.db."
        )

    df = pd.read_excel(EXCEL_FILE, sheet_name=0)
    required_columns = {"Name (English)", "Description (English)", "Short description (English)"}
    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Expected UNESCO columns are missing: {sorted(missing)}")

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    try:
        # Add map and UNESCO metadata columns without deleting existing data.
        add_column_if_missing(connection, "heritage_sites", "latitude", "REAL")
        add_column_if_missing(connection, "heritage_sites", "longitude", "REAL")
        add_column_if_missing(connection, "heritage_sites", "unesco_year", "INTEGER")
        add_column_if_missing(connection, "heritage_sites", "unesco_id", "TEXT")

        inserted = 0
        skipped = 0

        for item in RECORDS_TO_IMPORT:
            source_rows = df[df["Name (English)"] == item["unesco_name"]]
            if source_rows.empty:
                print(f"SKIPPED: UNESCO row not found: {item['unesco_name']}")
                skipped += 1
                continue

            source = source_rows.iloc[0]
            description = source.get("Description (English)")
            if pd.isna(description) or not str(description).strip():
                description = source.get("Short description (English)")
            if pd.isna(description):
                description = "UNESCO World Heritage property in Karnataka."
            description = str(description).strip()

            exists = connection.execute(
                "SELECT id FROM heritage_sites WHERE slug = ?",
                (item["slug"],),
            ).fetchone()

            if exists:
                print(f"ALREADY EXISTS: {item['name_en']} (slug: {item['slug']})")
                skipped += 1
                continue

            connection.execute(
                """
                INSERT INTO heritage_sites (
                    slug, name_en, name_kn, district_en, district_kn,
                    description_en, description_kn, image, source_url,
                    latitude, longitude, unesco_year, unesco_id
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    item["slug"],
                    item["name_en"],
                    item["name_kn"],
                    item["district_en"],
                    item["district_kn"],
                    description,
                    item["description_kn"],
                    None,  # Add a locally stored image later.
                    item["source_url"],
                    item["latitude"],
                    item["longitude"],
                    item["unesco_year"],
                    item["unesco_id"],
                ),
            )
            inserted += 1
            print(f"IMPORTED: {item['name_en']}")

        connection.commit()
        print("\nImport finished.")
        print(f"New records inserted: {inserted}")
        print(f"Records skipped: {skipped}")
        print("Existing heritage records were not deleted or overwritten.")

    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


if __name__ == "__main__":
    main()
