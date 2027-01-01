
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "instance" / "heritage.db"

sites = [
    {
        "slug": "hampi",
        "name_en": "Hampi",
        "name_kn": "ಹಂಪಿ",
        "district_en": "Vijayanagara",
        "district_kn": "ವಿಜಯನಗರ",
        "description_en": """
Hampi was the capital of the Vijayanagara Empire,
which flourished between the 14th and 16th centuries.
It was once a prosperous city known for its temples,
markets, royal buildings and impressive architecture.

The site is situated along the Tungabhadra River and
is surrounded by rocky hills. Important monuments
include the Virupaksha Temple, Vittala Temple,
Stone Chariot, Lotus Mahal and Elephant Stables.

Hampi is internationally recognised as a UNESCO
World Heritage Site. Its monuments provide valuable
evidence of the political, religious, artistic and
economic achievements of the Vijayanagara Empire.
""",
        "description_kn": """
ಹಂಪಿಯು 14ನೇ ಶತಮಾನದಿಂದ 16ನೇ ಶತಮಾನದವರೆಗೆ
ಅಭಿವೃದ್ಧಿ ಹೊಂದಿದ ವಿಜಯನಗರ ಸಾಮ್ರಾಜ್ಯದ ರಾಜಧಾನಿಯಾಗಿತ್ತು.
ಇದು ದೇವಾಲಯಗಳು, ಮಾರುಕಟ್ಟೆಗಳು, ಅರಮನೆಗಳು ಮತ್ತು
ಅದ್ಭುತ ವಾಸ್ತುಶಿಲ್ಪಕ್ಕೆ ಪ್ರಸಿದ್ಧವಾಗಿತ್ತು.

ಹಂಪಿಯು ತುಂಗಭದ್ರಾ ನದಿಯ ದಡದಲ್ಲಿದ್ದು, ಸುತ್ತಲೂ
ಬಂಡೆಗಳಿಂದ ಕೂಡಿದ ಬೆಟ್ಟಗಳನ್ನು ಹೊಂದಿದೆ. ವಿರೂಪಾಕ್ಷ
ದೇವಾಲಯ, ವಿಠ್ಠಲ ದೇವಾಲಯ, ಕಲ್ಲಿನ ರಥ, ಕಮಲ ಮಹಲ್
ಮತ್ತು ಆನೆ ಲಾಯಗಳು ಇಲ್ಲಿನ ಪ್ರಮುಖ ಸ್ಮಾರಕಗಳಾಗಿವೆ.

ಹಂಪಿಯು ಯುನೆಸ್ಕೋ ವಿಶ್ವ ಪರಂಪರೆಯ ತಾಣವಾಗಿದೆ.
ಇಲ್ಲಿನ ಸ್ಮಾರಕಗಳು ವಿಜಯನಗರ ಸಾಮ್ರಾಜ್ಯದ ರಾಜಕೀಯ,
ಧಾರ್ಮಿಕ, ಕಲಾತ್ಮಕ ಮತ್ತು ಆರ್ಥಿಕ ಸಾಧನೆಗಳನ್ನು
ಪ್ರತಿಬಿಂಬಿಸುತ್ತವೆ.
""",
        "image": "hampi.jpg",
        "source_url": "https://whc.unesco.org/en/list/241/"
    },
    {
        "slug": "badami",
        "name_en": "Badami Cave Temples",
        "name_kn": "ಬಾದಾಮಿ ಗುಹಾ ದೇವಾಲಯಗಳು",
        "district_en": "Bagalkot",
        "district_kn": "ಬಾಗಲಕೋಟೆ",
        "description_en": """
Badami, historically known as Vatapi, was an important
capital of the Early Chalukya dynasty. The Chalukyas
developed the town as a major centre of art and
architecture during the 6th and 7th centuries CE.

The famous Badami Cave Temples are carved into
the sandstone cliffs. The four principal caves
include Hindu and Jain religious sculptures.
They contain remarkable depictions of Shiva,
Vishnu, Mahavira and other religious figures.

The caves demonstrate the artistic skill of
Chalukya craftsmen and the development of
rock-cut architecture in Karnataka. Badami Fort
and Agastya Lake are other important landmarks
in the surrounding heritage landscape.
""",
        "description_kn": """
ಬಾದಾಮಿಯನ್ನು ಪ್ರಾಚೀನ ಕಾಲದಲ್ಲಿ ವಾತಾಪಿ ಎಂದು ಕರೆಯಲಾಗುತ್ತಿತ್ತು.
ಇದು ಆರಂಭಿಕ ಚಾಲುಕ್ಯರ ಪ್ರಮುಖ ರಾಜಧಾನಿಯಾಗಿತ್ತು.
ಕ್ರಿ.ಶ. 6ನೇ ಮತ್ತು 7ನೇ ಶತಮಾನಗಳಲ್ಲಿ ಚಾಲುಕ್ಯರು
ಇದನ್ನು ಕಲೆ ಮತ್ತು ವಾಸ್ತುಶಿಲ್ಪದ ಪ್ರಮುಖ ಕೇಂದ್ರವನ್ನಾಗಿ
ಅಭಿವೃದ್ಧಿಪಡಿಸಿದರು.

ಪ್ರಸಿದ್ಧ ಬಾದಾಮಿ ಗುಹಾ ದೇವಾಲಯಗಳನ್ನು ಮರಳುಗಲ್ಲಿನ
ಬೆಟ್ಟಗಳಲ್ಲಿ ಕೆತ್ತಲಾಗಿದೆ. ಇಲ್ಲಿ ನಾಲ್ಕು ಪ್ರಮುಖ ಗುಹೆಗಳಿದ್ದು,
ಹಿಂದೂ ಮತ್ತು ಜೈನ ಧರ್ಮಗಳಿಗೆ ಸಂಬಂಧಿಸಿದ ಶಿಲ್ಪಗಳಿವೆ.
ಶಿವ, ವಿಷ್ಣು, ಮಹಾವೀರ ಮತ್ತು ಇತರ ಧಾರ್ಮಿಕ ವ್ಯಕ್ತಿಗಳ
ಸುಂದರ ಕೆತ್ತನೆಗಳನ್ನು ಇಲ್ಲಿ ಕಾಣಬಹುದು.

ಈ ಗುಹೆಗಳು ಚಾಲುಕ್ಯ ಶಿಲ್ಪಿಗಳ ಕಲಾತ್ಮಕ ಕೌಶಲ್ಯ ಮತ್ತು
ಕರ್ನಾಟಕದ ಬಂಡೆ ಕೆತ್ತನೆಯ ವಾಸ್ತುಶಿಲ್ಪದ ಬೆಳವಣಿಗೆಯನ್ನು
ಪ್ರತಿಬಿಂಬಿಸುತ್ತವೆ. ಬಾದಾಮಿ ಕೋಟೆ ಮತ್ತು ಅಗಸ್ತ್ಯ ಸರೋವರ
ಇಲ್ಲಿನ ಇತರ ಪ್ರಮುಖ ಐತಿಹಾಸಿಕ ಸ್ಥಳಗಳಾಗಿವೆ.
""",
        "image": "badami.jpg",
        "source_url": "https://bagalkot.nic.in/en/tourist-place/badami-caves/"
    },
    {
        "slug": "mysore-palace",
        "name_en": "Mysore Palace",
        "name_kn": "ಮೈಸೂರು ಅರಮನೆ",
        "district_en": "Mysuru",
        "district_kn": "ಮೈಸೂರು",
        "description_en": """
Mysore Palace, also known as Amba Vilas Palace,
is one of the most famous royal landmarks in
Karnataka. It was the principal residence of the
Wadiyar dynasty, which played an important role
in the history of the Mysuru Kingdom.

The present palace was designed by British
architect Henry Irwin and completed in 1912.
Its architectural style combines Indo-Saracenic
features with elements of Hindu, Muslim, Rajput
and Gothic architecture.

The palace is known for its grand halls,
ornamental ceilings, decorated pillars,
intricate doors and royal collections.
It is especially admired for its illumination
during the Mysuru Dasara celebrations.
""",
        "description_kn": """
ಮೈಸೂರು ಅರಮನೆಯು ಅಂಬಾ ವಿಲಾಸ ಅರಮನೆ ಎಂದೂ
ಪ್ರಸಿದ್ಧವಾಗಿದೆ. ಇದು ಕರ್ನಾಟಕದ ಅತ್ಯಂತ ಪ್ರಸಿದ್ಧ
ರಾಜಮನೆತನದ ಸ್ಮಾರಕಗಳಲ್ಲಿ ಒಂದಾಗಿದೆ. ಮೈಸೂರು
ರಾಜ್ಯದ ಇತಿಹಾಸದಲ್ಲಿ ಪ್ರಮುಖ ಪಾತ್ರ ವಹಿಸಿದ
ಒಡೆಯರ್ ರಾಜವಂಶದ ಮುಖ್ಯ ನಿವಾಸವಾಗಿತ್ತು.

ಪ್ರಸ್ತುತ ಅರಮನೆಯನ್ನು ಬ್ರಿಟಿಷ್ ವಾಸ್ತುಶಿಲ್ಪಿ
ಹೆನ್ರಿ ಇರ್ವಿನ್ ವಿನ್ಯಾಸಗೊಳಿಸಿದರು. ಇದರ ನಿರ್ಮಾಣ
1912ರಲ್ಲಿ ಪೂರ್ಣಗೊಂಡಿತು. ಇಂಡೋ-ಸಾರಸೆನಿಕ್
ವಾಸ್ತುಶಿಲ್ಪದ ಜೊತೆಗೆ ಹಿಂದೂ, ಮುಸ್ಲಿಂ, ರಾಜಪೂತ
ಮತ್ತು ಗೋಥಿಕ್ ಶೈಲಿಗಳ ಅಂಶಗಳನ್ನು ಇದು ಹೊಂದಿದೆ.

ಭವ್ಯ ಸಭಾಂಗಣಗಳು, ಅಲಂಕೃತ ಛಾವಣಿಗಳು,
ಕೆತ್ತನೆಯ ಕಂಬಗಳು, ಸುಂದರ ಬಾಗಿಲುಗಳು ಮತ್ತು
ರಾಜಮನೆತನದ ಸಂಗ್ರಹಗಳು ಅರಮನೆಯ ವಿಶೇಷತೆಗಳಾಗಿವೆ.
ಮೈಸೂರು ದಸರಾ ಸಂದರ್ಭದಲ್ಲಿ ಅರಮನೆಯ
ದೀಪಾಲಂಕಾರ ವಿಶೇಷ ಆಕರ್ಷಣೆಯಾಗಿದೆ.
""",
        "image": "mysore_palace.jpg",
        "source_url": "https://mysore.nic.in/en/"
    },
    {
        "slug": "belur",
        "name_en": "Belur - Chennakeshava Temple",
        "name_kn": "ಬೇಲೂರು - ಚೆನ್ನಕೇಶವ ದೇವಾಲಯ",
        "district_en": "Hassan",
        "district_kn": "ಹಾಸನ",
        "description_en": """
Belur was an important early capital of the
Hoysala dynasty. Its most famous monument is
the Chennakeshava Temple, commissioned by
Hoysala King Vishnuvardhana and consecrated
in 1117 CE.

The temple is dedicated to Lord Vishnu and is
renowned for its detailed soapstone carvings.
Its sculptures depict scenes from Hindu epics,
mythological figures, animals and dancers.
The beautifully carved Madanika figures are
among its most admired features.

The temple represents the artistic excellence
of Hoysala architecture. Along with the
Hoysalesvara Temple at Halebidu and the
Keshava Temple at Somanathapura, it forms
part of the UNESCO-listed Sacred Ensembles
of the Hoysalas.
""",
        "description_kn": """
ಬೇಲೂರು ಹೊಯ್ಸಳ ರಾಜವಂಶದ ಆರಂಭಿಕ ಪ್ರಮುಖ
ರಾಜಧಾನಿಗಳಲ್ಲಿ ಒಂದಾಗಿತ್ತು. ಇಲ್ಲಿನ ಪ್ರಸಿದ್ಧ
ಸ್ಮಾರಕವೆಂದರೆ ಚೆನ್ನಕೇಶವ ದೇವಾಲಯ. ಇದನ್ನು
ಹೊಯ್ಸಳ ರಾಜ ವಿಷ್ಣುವರ್ಧನನು ನಿರ್ಮಿಸಲು ಆದೇಶಿಸಿದನು.
ಈ ದೇವಾಲಯವು ಕ್ರಿ.ಶ. 1117ರಲ್ಲಿ ಪ್ರತಿಷ್ಠಾಪಿಸಲಾಯಿತು.

ಈ ದೇವಾಲಯವು ವಿಷ್ಣುವಿಗೆ ಸಮರ್ಪಿತವಾಗಿದೆ.
ಮೃದುವಾದ ಶಿಲೆಯಲ್ಲಿ ಮಾಡಲಾದ ಸೂಕ್ಷ್ಮ ಕೆತ್ತನೆಗಳು
ಇದರ ಪ್ರಮುಖ ಆಕರ್ಷಣೆಯಾಗಿವೆ. ಹಿಂದೂ ಮಹಾಕಾವ್ಯಗಳ
ದೃಶ್ಯಗಳು, ಪೌರಾಣಿಕ ಪಾತ್ರಗಳು, ಪ್ರಾಣಿಗಳು ಮತ್ತು
ನರ್ತಕಿಯರ ಶಿಲ್ಪಗಳನ್ನು ಇಲ್ಲಿ ಕಾಣಬಹುದು.
ಮದನಿಕೆ ಶಿಲ್ಪಗಳು ವಿಶೇಷವಾಗಿ ಪ್ರಸಿದ್ಧವಾಗಿವೆ.

ಈ ದೇವಾಲಯವು ಹೊಯ್ಸಳ ವಾಸ್ತುಶಿಲ್ಪದ ಕಲಾತ್ಮಕ
ಶ್ರೇಷ್ಠತೆಯನ್ನು ತೋರಿಸುತ್ತದೆ. ಹಳೇಬೀಡಿನ
ಹೊಯ್ಸಳೇಶ್ವರ ದೇವಾಲಯ ಮತ್ತು ಸೋಮನಾಥಪುರದ
ಕೇಶವ ದೇವಾಲಯದೊಂದಿಗೆ ಇದು ಯುನೆಸ್ಕೋ
ವಿಶ್ವ ಪರಂಪರೆಯ ಹೊಯ್ಸಳ ದೇವಾಲಯ ಸಮೂಹದ ಭಾಗವಾಗಿದೆ.
""",
        "image": "belur.jpg",
        "source_url": "https://hassan.nic.in/en/tourist-place/chennakeshava-temple-belur/"
    },
    {
        "slug": "halebidu",
        "name_en": "Halebidu - Hoysalesvara Temple",
        "name_kn": "ಹಳೇಬೀಡು - ಹೊಯ್ಸಳೇಶ್ವರ ದೇವಾಲಯ",
        "district_en": "Hassan",
        "district_kn": "ಹಾಸನ",
        "description_en": """
Halebidu, historically known as Dorasamudra,
served as an important capital of the Hoysala
dynasty. The town is famous for the Hoysalesvara
Temple, a major example of 12th-century
Hoysala architecture.

The temple is dedicated to Lord Shiva and is
celebrated for its richly decorated exterior.
Its walls contain detailed carvings of deities,
animals, scenes from Hindu epics and ornamental
patterns. The temple complex also includes
Nandi shrines.

The Hoysalesvara Temple demonstrates the
exceptional craftsmanship of Hoysala sculptors.
Together with the Chennakeshava Temple at
Belur and the Keshava Temple at Somanathapura,
it forms part of the UNESCO World Heritage
property Sacred Ensembles of the Hoysalas.
""",
        "description_kn": """
ಹಳೇಬೀಡನ್ನು ಪ್ರಾಚೀನ ಕಾಲದಲ್ಲಿ ದ್ವಾರಸಮುದ್ರ
ಎಂದು ಕರೆಯಲಾಗುತ್ತಿತ್ತು. ಇದು ಹೊಯ್ಸಳ
ರಾಜವಂಶದ ಪ್ರಮುಖ ರಾಜಧಾನಿಯಾಗಿತ್ತು.
ಇಲ್ಲಿನ ಹೊಯ್ಸಳೇಶ್ವರ ದೇವಾಲಯವು 12ನೇ
ಶತಮಾನದ ಹೊಯ್ಸಳ ವಾಸ್ತುಶಿಲ್ಪದ ಪ್ರಮುಖ
ಉದಾಹರಣೆಯಾಗಿದೆ.

ಈ ದೇವಾಲಯವು ಶಿವನಿಗೆ ಸಮರ್ಪಿತವಾಗಿದೆ.
ಇದರ ಹೊರಗೋಡೆಗಳಲ್ಲಿ ದೇವತೆಗಳು, ಪ್ರಾಣಿಗಳು,
ಹಿಂದೂ ಮಹಾಕಾವ್ಯಗಳ ದೃಶ್ಯಗಳು ಮತ್ತು
ಅಲಂಕಾರಿಕ ವಿನ್ಯಾಸಗಳ ಸೂಕ್ಷ್ಮ ಕೆತ್ತನೆಗಳಿವೆ.
ದೇವಾಲಯದ ಆವರಣದಲ್ಲಿ ನಂದಿ ಮಂಟಪಗಳೂ ಇವೆ.

ಹೊಯ್ಸಳೇಶ್ವರ ದೇವಾಲಯವು ಹೊಯ್ಸಳ ಶಿಲ್ಪಿಗಳ
ಅದ್ಭುತ ಕಲಾಕೌಶಲ್ಯವನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ.
ಬೇಲೂರಿನ ಚೆನ್ನಕೇಶವ ದೇವಾಲಯ ಮತ್ತು
ಸೋಮನಾಥಪುರದ ಕೇಶವ ದೇವಾಲಯದೊಂದಿಗೆ
ಇದು ಯುನೆಸ್ಕೋ ವಿಶ್ವ ಪರಂಪರೆಯ
ಹೊಯ್ಸಳ ದೇವಾಲಯ ಸಮೂಹದ ಭಾಗವಾಗಿದೆ.
""",
        "image": "halebidu.jpg",
        "source_url": "https://whc.unesco.org/en/list/1670/"
    },
    {
        "slug": "chitradurga-fort",
        "name_en": "Chitradurga Fort",
        "name_kn": "ಚಿತ್ರದುರ್ಗ ಕೋಟೆ",
        "district_en": "Chitradurga",
        "district_kn": "ಚಿತ್ರದುರ್ಗ",
        "description_en": """
Chitradurga Fort is a historic hill fort in
Karnataka, famous for its massive granite
boulders and seven concentric fortification
walls. The fort is also known as
Chitrakaladurga.

The fort developed over several periods
under different rulers. The Nayakas of
Chitradurga played a major role in
strengthening and expanding its defences
during the Vijayanagara and post-Vijayanagara
periods.

The fort complex contains gateways,
watchtowers, temples, water reservoirs,
granaries and other structures that reveal
the military planning and daily life of
its historical inhabitants.

The fort is also associated with the
courageous story of Onake Obavva, who
is remembered in local history for her
bravery in defending the fort.
""",
        "description_kn": """
ಚಿತ್ರದುರ್ಗ ಕೋಟೆಯು ಕರ್ನಾಟಕದ ಪ್ರಸಿದ್ಧ
ಐತಿಹಾಸಿಕ ಬೆಟ್ಟದ ಕೋಟೆಯಾಗಿದೆ. ಬೃಹತ್
ಗ್ರಾನೈಟ್ ಬಂಡೆಗಳು ಮತ್ತು ಏಳು ಸುತ್ತಿನ
ರಕ್ಷಣಾ ಗೋಡೆಗಳು ಇದರ ವಿಶೇಷತೆಗಳಾಗಿವೆ.
ಇದನ್ನು ಚಿತ್ರಕಲ್ಲುದುರ್ಗ ಎಂದೂ ಕರೆಯಲಾಗುತ್ತದೆ.

ವಿವಿಧ ರಾಜವಂಶಗಳ ಆಳ್ವಿಕೆಯ ಅವಧಿಯಲ್ಲಿ
ಈ ಕೋಟೆಯು ಹಂತ ಹಂತವಾಗಿ ಅಭಿವೃದ್ಧಿಗೊಂಡಿತು.
ವಿಜಯನಗರ ಮತ್ತು ವಿಜಯನಗರೋತ್ತರ ಕಾಲದಲ್ಲಿ
ಚಿತ್ರದುರ್ಗದ ಪಾಳೇಗಾರ ನಾಯಕರು ಕೋಟೆಯ
ರಕ್ಷಣಾ ವ್ಯವಸ್ಥೆಯನ್ನು ಬಲಪಡಿಸುವಲ್ಲಿ
ಪ್ರಮುಖ ಪಾತ್ರ ವಹಿಸಿದರು.

ಕೋಟೆಯ ಆವರಣದಲ್ಲಿ ಪ್ರವೇಶ ದ್ವಾರಗಳು,
ಕಾವಲು ಗೋಪುರಗಳು, ದೇವಾಲಯಗಳು,
ನೀರಿನ ಸಂಗ್ರಹಾಗಾರಗಳು, ಧಾನ್ಯಾಗಾರಗಳು
ಮತ್ತು ಇತರ ಐತಿಹಾಸಿಕ ಕಟ್ಟಡಗಳಿವೆ.
ಇವು ಅಂದಿನ ರಕ್ಷಣಾ ವ್ಯವಸ್ಥೆ ಮತ್ತು
ಜನಜೀವನದ ಬಗ್ಗೆ ತಿಳಿಸುತ್ತವೆ.

ಒನಕೆ ಓಬವ್ವ ಅವರ ಧೈರ್ಯದ ಕಥೆಯೂ
ಚಿತ್ರದುರ್ಗ ಕೋಟೆಯ ಇತಿಹಾಸದೊಂದಿಗೆ
ಸಂಬಂಧಿಸಿದೆ. ಕೋಟೆಯನ್ನು ರಕ್ಷಿಸುವಲ್ಲಿ
ಅವರು ತೋರಿದ ಸಾಹಸವನ್ನು ಇಂದಿಗೂ
ಗೌರವದಿಂದ ಸ್ಮರಿಸಲಾಗುತ್ತದೆ.
""",
        "image": "chitradurga.jpg",
        "source_url": "https://chitradurga.nic.in/en/tourist-place/fort-of-chitradurga/"
    }
]


def update_database():

    if not DATABASE.exists():
        print("Database not found:", DATABASE)
        return

    connection = sqlite3.connect(DATABASE)

    try:
        connection.executemany("""
            INSERT INTO heritage_sites (
                slug, name_en, name_kn,
                district_en, district_kn,
                description_en, description_kn,
                image, source_url
            )
            VALUES (
                :slug, :name_en, :name_kn,
                :district_en, :district_kn,
                :description_en, :description_kn,
                :image, :source_url
            )
            ON CONFLICT(slug) DO UPDATE SET
                name_en = excluded.name_en,
                name_kn = excluded.name_kn,
                district_en = excluded.district_en,
                district_kn = excluded.district_kn,
                description_en = excluded.description_en,
                description_kn = excluded.description_kn,
                image = excluded.image,
                source_url = excluded.source_url
        """, sites)

        connection.commit()

        count = connection.execute(
            "SELECT COUNT(*) FROM heritage_sites"
        ).fetchone()[0]

        print("Heritage information updated successfully!")
        print("Total heritage sites:", count)

    except sqlite3.Error as error:
        connection.rollback()
        print("Database error:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    update_database()
