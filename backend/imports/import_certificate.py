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
# OFFICIAL SOURCE
# ==========================================

source_title = "Doon University Official Certificate Programmes"

source_url = "https://www.doonuniversity.ac.in/index.php/home/courses"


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
# OFFICIAL CERTIFICATE PROGRAMMES
# ==========================================
#
# Based on the 2026-27 official university
# prospectus.
#
# We are NOT adding Diploma in Theatre Arts
# here because it is a DIPLOMA programme,
# not a Certificate programme.
# ==========================================

certificate_programmes = [

    (
        "Certificate Programme in Spanish",
        "School of Languages",
        "Spanish",
        "1 Year",
        100,
        "10+2 level and other professionals/persons serving in Private/Government/Corporate Sector",
        "Entrance test at concerned department level",
        "15000"
    ),

    (
        "Certificate Programme in German",
        "School of Languages",
        "German",
        "1 Year",
        100,
        "10+2 level and other professionals/persons serving in Private/Government/Corporate Sector",
        "Entrance test at concerned department level",
        "15000"
    ),

    (
        "Certificate Programme in Chinese",
        "School of Languages",
        "Chinese",
        "1 Year",
        100,
        "10+2 level and other professionals/persons serving in Private/Government/Corporate Sector",
        "Entrance test at concerned department level",
        "15000"
    ),

    (
        "Certificate Programme in Japanese",
        "School of Languages",
        "Japanese",
        "1 Year",
        100,
        "10+2 level and other professionals/persons serving in Private/Government/Corporate Sector",
        "Entrance test at concerned department level",
        "15000"
    ),

    (
        "Certificate Programme in French",
        "School of Languages",
        "French",
        "1 Year",
        100,
        "10+2 level and other professionals/persons serving in Private/Government/Corporate Sector",
        "Entrance test at concerned department level",
        "15000"
    ),

    (
        "संस्कृत भाषा में सर्टिफिकेट पाठ्यक्रम",
        "School of Languages",
        "Sanskrit",
        "1 Year",
        30,
        "For persons interested in learning Sanskrit",
        "Direct application",
        "15000"
    ),

    (
        "Certificate course in Garhwali Language",
        "Nityanand Himalayan Research and Study Centre",
        "Garhwali Language",
        "1 Year",
        20,
        "As per official university requirements",
        "Merit",
        "15000"
    ),

    (
        "Certificate course in Kumauni Language",
        "Nityanand Himalayan Research and Study Centre",
        "Kumauni Language",
        "1 Year",
        20,
        "As per official university requirements",
        "Merit",
        "15000"
    ),

    (
        "Certificate course in Jaunsari Language",
        "Nityanand Himalayan Research and Study Centre",
        "Jaunsari Language",
        "1 Year",
        20,
        "As per official university requirements",
        "Merit",
        "15000"
    )
]


# ==========================================
# INSERT / UPDATE CERTIFICATE PROGRAMMES
# ==========================================

for programme in certificate_programmes:

    name = programme[0]
    school = programme[1]
    department = programme[2]
    duration = programme[3]
    seats = programme[4]
    eligibility = programme[5]
    admission_mode = programme[6]
    fees = programme[7]


    # --------------------------------------
    # CHECK IF PROGRAMME ALREADY EXISTS
    # --------------------------------------

    cursor.execute("""
    SELECT id
    FROM courses
    WHERE name = ?
    """, (name,))

    existing_course = cursor.fetchone()


    # --------------------------------------
    # UPDATE EXISTING PROGRAMME
    # --------------------------------------

    if existing_course:

        cursor.execute("""
        UPDATE courses
        SET
            level = ?,
            school = ?,
            department = ?,
            duration = ?,
            seats = ?,
            eligibility = ?,
            admission_mode = ?,
            fees = ?,
            academic_year = ?,
            source_id = ?
        WHERE id = ?
        """, (
            "Certificate",
            school,
            department,
            duration,
            seats,
            eligibility,
            admission_mode,
            fees,
            "2026-27",
            source_id,
            existing_course[0]
        ))


    # --------------------------------------
    # INSERT NEW PROGRAMME
    # --------------------------------------

    else:

        cursor.execute("""
        INSERT INTO courses
        (
            name,
            level,
            department,
            duration,
            seats,
            eligibility,
            admission_mode,
            fees,
            school,
            academic_year,
            source_id
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            name,
            "Certificate",
            department,
            duration,
            seats,
            eligibility,
            admission_mode,
            fees,
            school,
            "2026-27",
            source_id
        ))


# ==========================================
# SAVE DATABASE
# ==========================================

connection.commit()


# ==========================================
# VERIFY CERTIFICATE COUNT
# ==========================================

cursor.execute("""
SELECT COUNT(*)
FROM courses
WHERE level = 'Certificate'
""")

certificate_count = cursor.fetchone()[0]


# ==========================================
# CHECK DUPLICATES
# ==========================================

cursor.execute("""
SELECT name, COUNT(*)
FROM courses
WHERE level = 'Certificate'
GROUP BY name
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
print("   CERTIFICATE PROGRAMME IMPORT COMPLETE")
print("==========================================")
print()

print(f"Certificate programmes in database: {certificate_count}")

print()

if duplicates:

    print("WARNING: Duplicate Certificate programmes found:")

    for duplicate in duplicates:
        print(duplicate)

else:

    print("No duplicate Certificate programmes found! ✅")

print()
print("Official source:")
print(source_url)

print()
print("==========================================")