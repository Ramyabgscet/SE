
import sqlite3
from pathlib import Path

DATABASE = Path(__file__).parent / "instance" / "heritage.db"

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS dance_forms (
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

dance_forms = [
    (
        "yakshagana",
        "Yakshagana",
        "ಯಕ್ಷಗಾನ",
        "Coastal Karnataka",
        "ಕರಾವಳಿ ಕರ್ನಾಟಕ",
        "Yakshagana is a traditional dance-drama of Karnataka. It combines dance, music, dialogue and colourful costumes to present stories from Indian epics such as the Ramayana and Mahabharata.",
        "ಯಕ್ಷಗಾನವು ಕರ್ನಾಟಕದ ಸಾಂಪ್ರದಾಯಿಕ ನೃತ್ಯ ನಾಟಕವಾಗಿದೆ. ಇದು ನೃತ್ಯ, ಸಂಗೀತ, ಸಂಭಾಷಣೆ ಮತ್ತು ವರ್ಣರಂಜಿತ ವೇಷಭೂಷಣಗಳ ಮೂಲಕ ರಾಮಾಯಣ ಮತ್ತು ಮಹಾಭಾರತದ ಕಥೆಗಳನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ.",
        "yakshagana.jpg",
        ""
    ),
    (
        "dollu-kunitha",
        "Dollu Kunitha",
        "ಡೊಳ್ಳು ಕುಣಿತ",
        "North Karnataka",
        "ಉತ್ತರ ಕರ್ನಾಟಕ",
        "Dollu Kunitha is a popular folk dance performed with large drums called Dollu. Dancers perform energetic rhythmic movements to the beats of the drums.",
        "ಡೊಳ್ಳು ಕುಣಿತವು ಡೊಳ್ಳು ಎಂಬ ದೊಡ್ಡ ವಾದ್ಯಗಳನ್ನು ಬಳಸಿ ಪ್ರದರ್ಶಿಸುವ ಜನಪ್ರಿಯ ಜಾನಪದ ನೃತ್ಯವಾಗಿದೆ. ಕಲಾವಿದರು ಡೊಳ್ಳಿನ ತಾಳಕ್ಕೆ ಅನುಗುಣವಾಗಿ ಉತ್ಸಾಹಭರಿತ ಚಲನೆಗಳನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತಾರೆ.",
        "dollu_kunitha.jpg",
        ""
    ),
    (
        "veeragase",
        "Veeragase",
        "ವೀರಗಾಸೆ",
        "Karnataka",
        "ಕರ್ನಾಟಕ",
        "Veeragase is a traditional devotional folk dance associated with Lord Shiva. Performers wear distinctive costumes and present energetic movements accompanied by traditional music.",
        "ವೀರಗಾಸೆಯು ಶಿವನಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಾಂಪ್ರದಾಯಿಕ ಭಕ್ತಿಪರ ಜಾನಪದ ನೃತ್ಯವಾಗಿದೆ. ಕಲಾವಿದರು ವಿಶೇಷ ವೇಷಭೂಷಣಗಳನ್ನು ಧರಿಸಿ ಸಾಂಪ್ರದಾಯಿಕ ಸಂಗೀತದೊಂದಿಗೆ ಉತ್ಸಾಹಭರಿತ ನೃತ್ಯವನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತಾರೆ.",
        "veeragase.jpg",
        ""
    ),
    (
        "kamsale",
        "Kamsale",
        "ಕಂಸಾಳೆ",
        "Mysuru and surrounding regions",
        "ಮೈಸೂರು ಮತ್ತು ಸುತ್ತಮುತ್ತಲಿನ ಪ್ರದೇಶಗಳು",
        "Kamsale is a traditional devotional folk performance associated with the worship of Male Mahadeshwara. Performers use paired metal instruments called Kamsale while singing and dancing.",
        "ಕಂಸಾಳೆಯು ಮಲೆ ಮಹದೇಶ್ವರನ ಆರಾಧನೆಗೆ ಸಂಬಂಧಿಸಿದ ಸಾಂಪ್ರದಾಯಿಕ ಭಕ್ತಿಪರ ಜಾನಪದ ಕಲೆಯಾಗಿದೆ. ಕಲಾವಿದರು ಕಂಸಾಳೆ ಎಂಬ ಜೋಡಿ ಲೋಹದ ವಾದ್ಯಗಳನ್ನು ಬಳಸಿ ಹಾಡುತ್ತಾ ನೃತ್ಯ ಮಾಡುತ್ತಾರೆ.",
        "kamsale.jpg",
        ""
    )
]

cursor.executemany("""
INSERT OR IGNORE INTO dance_forms
(slug, name_en, name_kn, region_en, region_kn,
 description_en, description_kn, image, source_url)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", dance_forms)

conn.commit()

print("Dance forms table created successfully!")
print("Number of dance forms:", cursor.execute(
    "SELECT COUNT(*) FROM dance_forms"
).fetchone()[0])

conn.close()
