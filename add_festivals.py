
import sqlite3
from pathlib import Path

DATABASE = Path(__file__).parent / "instance" / "heritage.db"

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS festivals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug TEXT UNIQUE NOT NULL,
    name_en TEXT NOT NULL,
    name_kn TEXT NOT NULL,
    region_en TEXT,
    region_kn TEXT,
    description_en TEXT,
    description_kn TEXT,
    image TEXT,
    source_url TEXT
)
""")

festivals = [
    (
        "mysuru-dasara",
        "Mysuru Dasara",
        "ಮೈಸೂರು ದಸರಾ",
        "Mysuru",
        "ಮೈಸೂರು",
        "Mysuru Dasara is one of Karnataka's best-known cultural festivals. Celebrated during Navaratri, it features palace illumination, cultural programmes, traditional music and dance, and a grand procession known as Jamboo Savari.",
        "ಮೈಸೂರು ದಸರಾ ಕರ್ನಾಟಕದ ಪ್ರಸಿದ್ಧ ಸಾಂಸ್ಕೃತಿಕ ಹಬ್ಬಗಳಲ್ಲಿ ಒಂದಾಗಿದೆ. ನವರಾತ್ರಿಯ ಸಂದರ್ಭದಲ್ಲಿ ಅರಮನೆಯ ದೀಪಾಲಂಕಾರ, ಸಾಂಸ್ಕೃತಿಕ ಕಾರ್ಯಕ್ರಮಗಳು, ಸಂಗೀತ ಮತ್ತು ನೃತ್ಯ ಪ್ರದರ್ಶನಗಳು ಹಾಗೂ ಜಂಬೂ ಸವಾರಿ ಮೆರವಣಿಗೆ ನಡೆಯುತ್ತದೆ.",
        "mysuru_dasara.jpg",
        ""
    ),
    (
        "ugadi",
        "Ugadi",
        "ಯುಗಾದಿ",
        "Across Karnataka",
        "ಕರ್ನಾಟಕದಾದ್ಯಂತ",
        "Ugadi marks the traditional New Year in Karnataka and several other parts of India. Families decorate their homes, prepare special dishes such as Bevu-Bella, and celebrate new beginnings.",
        "ಯುಗಾದಿಯು ಕರ್ನಾಟಕದಲ್ಲಿ ಮತ್ತು ಭಾರತದ ಹಲವು ಭಾಗಗಳಲ್ಲಿ ಆಚರಿಸುವ ಸಾಂಪ್ರದಾಯಿಕ ಹೊಸ ವರ್ಷದ ಹಬ್ಬವಾಗಿದೆ. ಜನರು ಮನೆಗಳನ್ನು ಅಲಂಕರಿಸಿ, ಬೇವು-ಬೆಲ್ಲದಂತಹ ವಿಶೇಷ ಆಹಾರಗಳನ್ನು ತಯಾರಿಸಿ ಹೊಸ ಆರಂಭವನ್ನು ಸ್ವಾಗತಿಸುತ್ತಾರೆ.",
        "ugadi.jpg",
        ""
    ),
    (
        "makara-sankranti",
        "Makara Sankranti",
        "ಮಕರ ಸಂಕ್ರಾಂತಿ",
        "Across Karnataka",
        "ಕರ್ನಾಟಕದಾದ್ಯಂತ",
        "Makara Sankranti is a harvest festival celebrated in Karnataka. People exchange Ellu-Bella, prepare traditional foods, and express gratitude for the harvest and the changing season.",
        "ಮಕರ ಸಂಕ್ರಾಂತಿಯು ಕರ್ನಾಟಕದಲ್ಲಿ ಆಚರಿಸುವ ಸುಗ್ಗಿಯ ಹಬ್ಬವಾಗಿದೆ. ಜನರು ಎಳ್ಳು-ಬೆಲ್ಲವನ್ನು ವಿನಿಮಯ ಮಾಡಿಕೊಂಡು, ಸಾಂಪ್ರದಾಯಿಕ ಆಹಾರಗಳನ್ನು ತಯಾರಿಸಿ ಬೆಳೆ ಮತ್ತು ಋತು ಬದಲಾವಣೆಗೆ ಕೃತಜ್ಞತೆ ಸಲ್ಲಿಸುತ್ತಾರೆ.",
        "makara_sankranti.jpg",
        ""
    ),
    (
        "bengaluru-karaga",
        "Bengaluru Karaga",
        "ಬೆಂಗಳೂರು ಕರಗ",
        "Bengaluru",
        "ಬೆಂಗಳೂರು",
        "Bengaluru Karaga is a traditional festival associated with the historic Dharmaraya Swamy Temple. Its central event is a night procession carrying the Karaga, accompanied by traditional rituals and cultural celebrations.",
        "ಬೆಂಗಳೂರು ಕರಗವು ಐತಿಹಾಸಿಕ ಧರ್ಮರಾಯ ಸ್ವಾಮಿ ದೇವಾಲಯಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಸಾಂಪ್ರದಾಯಿಕ ಹಬ್ಬವಾಗಿದೆ. ಕರಗವನ್ನು ಹೊತ್ತು ಸಾಗುವ ರಾತ್ರಿ ಮೆರವಣಿಗೆ ಈ ಹಬ್ಬದ ಪ್ರಮುಖ ಆಕರ್ಷಣೆಯಾಗಿದ್ದು, ಸಾಂಪ್ರದಾಯಿಕ ಆಚರಣೆಗಳು ಮತ್ತು ಸಾಂಸ್ಕೃತಿಕ ಕಾರ್ಯಕ್ರಮಗಳು ನಡೆಯುತ್ತವೆ.",
        "bengaluru_karaga.jpg",
        ""
    )
]

cursor.executemany("""
INSERT OR IGNORE INTO festivals
(slug, name_en, name_kn, region_en, region_kn,
 description_en, description_kn, image, source_url)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", festivals)

conn.commit()

count = cursor.execute(
    "SELECT COUNT(*) FROM festivals"
).fetchone()[0]

print("Festivals table created successfully!")
print("Number of festivals:", count)

conn.close()