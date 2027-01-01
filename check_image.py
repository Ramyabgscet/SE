import sqlite3

db = sqlite3.connect("instance/heritage.db")

result = db.execute("""
SELECT slug, name_en, image
FROM heritage_sites
WHERE slug = 'somanathapura-keshava-temple'
""").fetchone()

print(result)

db.close()