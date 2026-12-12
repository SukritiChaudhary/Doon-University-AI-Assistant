import sqlite3


# ==========================================
# DATABASE PATH
# ==========================================

database_path = "../../database/university.db"


# ==========================================
# CONNECT TO DATABASE
# ==========================================

connection = sqlite3.connect(database_path)
cursor = connection.cursor()


# ==========================================
# CREATE UNIVERSITY INFO TABLE
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS university_info (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    title TEXT NOT NULL UNIQUE,
    information TEXT NOT NULL,
    source_id INTEGER,
    last_updated TEXT,
    FOREIGN KEY (source_id)
        REFERENCES information_sources(id)
)
""")


# ==========================================
# OFFICIAL SOURCE
# ==========================================

source_title = "Doon University Official About and Contact Information"

source_url = "https://doonuniversity.ac.in/about_us"


cursor.execute("""
INSERT OR IGNORE INTO information_sources
(
    title,
    url,
    source_type,
    last_updated
)
VALUES (?, ?, ?, ?)
""", (
    source_title,
    source_url,
    "Official University Website",
    "2026"
))


# ==========================================
# GET SOURCE ID
# ==========================================

cursor.execute("""
SELECT id
FROM information_sources
WHERE title = ?
""", (source_title,))

source_result = cursor.fetchone()

if source_result:
    source_id = source_result[0]
else:
    source_id = None


# ==========================================
# UNIVERSITY BASIC INFORMATION
# ==========================================

university_information = [

    (
        "About",
        "About Doon University",
        "Doon University is a state government university located in the foothills of the Shivalik range in Dehradun, Uttarakhand. It is a unitary and residential university offering multidisciplinary academic programmes at undergraduate, postgraduate and doctoral levels."
    ),

    (
        "University Type",
        "Type of University",
        "Doon University is a State Government University."
    ),

    (
        "Establishment",
        "Established By",
        "Doon University was established by the Government of Uttarakhand through the Doon University Act, 2005 (Uttaranchal Adhiniyam Sankhaya 18 of 2005)."
    ),

    (
        "Recognition",
        "UGC Recognition",
        "Doon University is recognized under Section 12(B) of the UGC Act."
    ),

    (
        "Academic Session",
        "First Academic Session",
        "Doon University started its first academic session in August 2009."
    ),

    (
        "Location",
        "University Location",
        "Doon University is located in Dehradun, Uttarakhand, in the foothills of the Shivalik range."
    ),

    (
        "Address",
        "Official Address",
        "P.O. Defence Colony, Mothrowala Road, Kedarpur, Dehradun - 248001, Uttarakhand, India."
    ),

    (
        "Phone",
        "General Contact Number",
        "+91-135-2533136"
    ),

    (
        "Email",
        "General Official Email",
        "regoffice@doonuniversity.ac.in"
    ),

    (
        "Website",
        "Official Website",
        "https://doonuniversity.ac.in/"
    ),

    (
        "Vision",
        "University Vision",
        "To emerge as a major seat of learning in the country and around the world, known for excellence in teaching, intensive multidisciplinary research, effective public service and community engagement."
    ),

    (
        "Mission",
        "University Mission",
        "The university aims to offer educational programmes of regional, national and international relevance, conduct high-quality multidisciplinary research, encourage collaboration, creativity, innovation and entrepreneurship, engage with communities, and provide a conducive environment for teachers, researchers and students."
    )
]


# ==========================================
# INSERT / UPDATE INFORMATION
# ==========================================

for item in university_information:

    category = item[0]
    title = item[1]
    information = item[2]


    # --------------------------------------
    # CHECK WHETHER INFORMATION EXISTS
    # --------------------------------------

    cursor.execute("""
    SELECT id
    FROM university_info
    WHERE title = ?
    """, (title,))

    existing_info = cursor.fetchone()


    # --------------------------------------
    # UPDATE EXISTING INFORMATION
    # --------------------------------------

    if existing_info:

        cursor.execute("""
        UPDATE university_info
        SET
            category = ?,
            information = ?,
            source_id = ?,
            last_updated = ?
        WHERE id = ?
        """, (
            category,
            information,
            source_id,
            "2026",
            existing_info[0]
        ))


    # --------------------------------------
    # INSERT NEW INFORMATION
    # --------------------------------------

    else:

        cursor.execute("""
        INSERT INTO university_info
        (
            category,
            title,
            information,
            source_id,
            last_updated
        )
        VALUES (?, ?, ?, ?, ?)
        """, (
            category,
            title,
            information,
            source_id,
            "2026"
        ))


# ==========================================
# SAVE DATABASE
# ==========================================

connection.commit()


# ==========================================
# VERIFY
# ==========================================

cursor.execute("""
SELECT COUNT(*)
FROM university_info
""")

info_count = cursor.fetchone()[0]


# ==========================================
# CHECK DUPLICATES
# ==========================================

cursor.execute("""
SELECT title, COUNT(*)
FROM university_info
GROUP BY title
HAVING COUNT(*) > 1
""")

duplicates = cursor.fetchall()


# ==========================================
# CLOSE DATABASE
# ==========================================

connection.close()


# ==========================================
# FINAL OUTPUT
# ==========================================

print()
print("==========================================")
print(" UNIVERSITY INFORMATION IMPORT COMPLETE")
print("==========================================")
print()

print(f"University information records: {info_count}")

print()

if duplicates:

    print("WARNING: Duplicate information found:")

    for duplicate in duplicates:
        print(duplicate)

else:

    print("No duplicate information found! ✅")

print()
print("Official source:")
print(source_url)

print()
print("==========================================")