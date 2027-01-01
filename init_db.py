
import sqlite3
from pathlib import Path

# Create the database folder
BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "instance"
DATABASE_DIR.mkdir(exist_ok=True)

DATABASE = DATABASE_DIR / "heritage.db"

# Connect to SQLite database
connection = sqlite3.connect(DATABASE)

# Create heritage sites table
connection.execute("""
CREATE TABLE IF NOT EXISTS heritage_sites (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug TEXT UNIQUE NOT NULL,
    name_en TEXT NOT NULL,
    name_kn TEXT NOT NULL,
    district_en TEXT,
    district_kn TEXT,
    description_en TEXT,
    description_kn TEXT,
    image TEXT,
    source_url TEXT
)
""")

# Insert sample heritage sites
sites = [
    (
        "hampi",
        "Hampi",
        "ಹಂಪಿ",
        "Vijayanagara",
        "ವಿಜಯನಗರ",
        "Hampi is famous for its historic ruins,monuments and Vijayanagara architecture.",
        "ಹಂಪಿ ತನ್ನ ಐತಿಹಾಸಿಕ ಅವಶೇಷಗಳು,ಸ್ಮಾರಕಗಳು ಮತ್ತು ವಿಜಯನಗರ ವಾಸ್ತುಶಿಲ್ಪಕ್ಕೆ ಪ್ರಸಿದ್ಧವಾಗಿದೆ.",
        "hampi.jpg",
        "https://whc.unesco.org/en/list/241/"
    ),
    (
        "badami",
        "Badami Cave Temples",
        "ಬಾದಾಮಿ ಗುಹಾ ದೇವಾಲಯಗಳು",
        "Bagalkot",
        "ಬಾಗಲಕೋಟೆ",
        "Badami is known for its rock-cut cave temples and historic Chalukya architecture.",
        "ಬಾದಾಮಿ ತನ್ನ ಬಂಡೆಗಳಲ್ಲಿ ಕೆತ್ತಲಾದ ಗುಹಾ ದೇವಾಲಯಗಳು ಮತ್ತು ಚಾಲುಕ್ಯರ ವಾಸ್ತುಶಿಲ್ಪಕ್ಕೆ ಪ್ರಸಿದ್ಧವಾಗಿದೆ.",
        "badami.jpg",
        ""
    ),
    (
        "mysore-palace",
        "Mysore Palace",
        "ಮೈಸೂರು ಅರಮನೆ",
        "Mysuru",
        "ಮೈಸೂರು",
        "Mysore Palace is a famous royal landmark known for its architecture and cultural significance.",
        "ಮೈಸೂರು ಅರಮನೆಯು ತನ್ನ ವಾಸ್ತುಶಿಲ್ಪ ಮತ್ತು ಸಾಂಸ್ಕೃತಿಕ ಮಹತ್ವಕ್ಕೆ ಪ್ರಸಿದ್ಧವಾಗಿದೆ.",
        "mysore_palace.jpg",
        ""
    )
]

connection.executemany("""
INSERT OR IGNORE INTO heritage_sites
(slug, name_en, name_kn, district_en, district_kn,
 description_en, description_kn, image, source_url)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", sites)

connection.commit()
connection.close()

print("Database created successfully!")
print("Heritage sites added successfully!")
print("Database location:", DATABASE)
