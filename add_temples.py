
import sqlite3
from pathlib import Path

# Connect to the existing database
DATABASE = Path(__file__).parent / "instance" / "heritage.db"

conn = sqlite3.connect(str(DATABASE))
cursor = conn.cursor()

# Create temples table
cursor.execute("""
CREATE TABLE IF NOT EXISTS temples (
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

# Initial temple records
temples = [
    (
        "virupaksha",
        "Virupaksha Temple",
        "ವಿರೂಪಾಕ್ಷ ದೇವಾಲಯ",
        "Vijayanagara",
        "ವಿಜಯನಗರ",
        "Virupaksha Temple is an important historic temple "
        "located in Hampi. Dedicated to Lord Shiva, it is "
        "known for its religious significance and association "
        "with the Vijayanagara period.",
        "ವಿರೂಪಾಕ್ಷ ದೇವಾಲಯವು ಹಂಪಿಯಲ್ಲಿರುವ ಪ್ರಮುಖ ಐತಿಹಾಸಿಕ "
        "ದೇವಾಲಯವಾಗಿದೆ. ಶಿವನಿಗೆ ಸಮರ್ಪಿತವಾಗಿರುವ ಈ ದೇವಾಲಯವು "
        "ಧಾರ್ಮಿಕ ಮಹತ್ವ ಮತ್ತು ವಿಜಯನಗರ ಕಾಲದ ಸಂಬಂಧಕ್ಕಾಗಿ ಪ್ರಸಿದ್ಧವಾಗಿದೆ.",
        "virupaksha.jpg",
        ""
    ),
    (
        "chennakeshava",
        "Chennakeshava Temple",
        "ಚೆನ್ನಕೇಶವ ದೇವಾಲಯ",
        "Hassan",
        "ಹಾಸನ",
        "Chennakeshava Temple is located in Belur and is "
        "renowned for its Hoysala architecture, detailed "
        "stone carvings and sculptural decorations.",
        "ಚೆನ್ನಕೇಶವ ದೇವಾಲಯವು ಬೇಲೂರಿನಲ್ಲಿದೆ. ಹೊಯ್ಸಳ ವಾಸ್ತುಶಿಲ್ಪ, "
        "ಸೂಕ್ಷ್ಮ ಶಿಲಾಕಲೆಗಳು ಮತ್ತು ಶಿಲ್ಪಾಲಂಕಾರಗಳಿಗೆ ಇದು ಪ್ರಸಿದ್ಧವಾಗಿದೆ.",
        "chennakeshava.jpg",
        ""
    ),
    (
        "hoysaleswara",
        "Hoysaleswara Temple",
        "ಹೊಯ್ಸಳೇಶ್ವರ ದೇವಾಲಯ",
        "Hassan",
        "ಹಾಸನ",
        "Hoysaleswara Temple is located in Halebidu. "
        "It is famous for its elaborate stone sculptures "
        "and distinctive Hoysala architectural style.",
        "ಹೊಯ್ಸಳೇಶ್ವರ ದೇವಾಲಯವು ಹಳೇಬೀಡಿನಲ್ಲಿದೆ. ವಿಸ್ತೃತ ಶಿಲ್ಪಕಲೆ "
        "ಮತ್ತು ವಿಶಿಷ್ಟ ಹೊಯ್ಸಳ ವಾಸ್ತುಶೈಲಿಗೆ ಇದು ಪ್ರಸಿದ್ಧವಾಗಿದೆ.",
        "hoysaleswara.jpg",
        ""
    ),
    (
        "murudeshwar",
        "Murudeshwar Temple",
        "ಮುರುಡೇಶ್ವರ ದೇವಾಲಯ",
        "Uttara Kannada",
        "ಉತ್ತರ ಕನ್ನಡ",
        "Murudeshwar Temple is located on the coast of "
        "Uttara Kannada district. It is known for its "
        "coastal setting and its prominent Shiva statue.",
        "ಮುರುಡೇಶ್ವರ ದೇವಾಲಯವು ಉತ್ತರ ಕನ್ನಡ ಜಿಲ್ಲೆಯ ಕರಾವಳಿ ಪ್ರದೇಶದಲ್ಲಿದೆ. "
        "ಇದು ತನ್ನ ಕರಾವಳಿ ಪರಿಸರ ಮತ್ತು ಭವ್ಯವಾದ ಶಿವನ ಪ್ರತಿಮೆಗೆ ಪ್ರಸಿದ್ಧವಾಗಿದೆ.",
        "murudeshwar.jpg",
        ""
    )
]

cursor.executemany("""
INSERT OR IGNORE INTO temples (
    slug, name_en, name_kn,
    district_en, district_kn,
    description_en, description_kn,
    image, source_url
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", temples)

conn.commit()
conn.close()

print("Temples table created successfully!")
print("Four temple records added.")
