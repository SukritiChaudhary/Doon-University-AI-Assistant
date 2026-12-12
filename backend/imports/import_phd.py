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

source_title = "Doon University Official PhD Programmes"

source_url = "https://www.doonuniversity.ac.in/index.php/programme/phd"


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
# OFFICIAL PhD PROGRAMMES
# ==========================================
#
# Programme names are based on the current
# official Doon University PhD programme page.
#
# We are NOT guessing:
# - seats
# - fees
# - duration
#
# Eligibility/admission details will be
# populated separately from official sources.
# ==========================================

phd_programmes = [

    (
        "PhD or DPhil (Mathematics)",
        "School of Physical Sciences",
        "Mathematics"
    ),

    (
        "PhD or DPhil (Computer Science)",
        "School of Technology",
        "Computer Science"
    ),

    (
        "PhD or DPhil (English)",
        "School of Languages",
        "English"
    ),

    (
        "PhD or DPhil (Management)",
        "School of Management",
        "Management"
    ),

    (
        "PhD or DPhil (Chemistry)",
        "School of Physical Sciences",
        "Chemistry"
    ),

    (
        "PhD or DPhil (Spanish)",
        "School of Languages",
        "Spanish"
    ),

    (
        "PhD or DPhil (Physics)",
        "School of Physical Sciences",
        "Physics"
    ),

    (
        "PhD or DPhil (Environmental Science)",
        "School of Environment & Natural Resources",
        "Environmental Science"
    ),

    (
        "PhD or DPhil (Media and Communication Studies)",
        "School of Media & Communication Studies",
        "Media and Communication Studies"
    ),

    (
        "PhD or DPhil (Economics)",
        "School of Social Sciences",
        "Economics"
    ),

    (
        "PhD or DPhil (Psychology)",
        "School of Social Sciences",
        "Psychology"
    ),

    (
        "PhD or DPhil (Geology)",
        "Nityanand Himalayan Research and Study Centre",
        "Geology"
    ),

    (
        "PhD or DPhil (Geography)",
        "Nityanand Himalayan Research and Study Centre",
        "Geography"
    ),

    (
        "PhD or DPhil (French)",
        "School of Languages",
        "French"
    )
]


# ==========================================
# INSERT / UPDATE PhD PROGRAMMES
# ==========================================

for programme in phd_programmes:

    name = programme[0]
    school = programme[1]
    department = programme[2]


    # --------------------------------------
    # CHECK WHETHER PROGRAMME EXISTS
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
            academic_year = ?,
            source_id = ?
        WHERE id = ?
        """, (
            "PhD",
            school,
            department,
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
            school,
            department,
            duration,
            seats,
            eligibility,
            admission_mode,
            fees,
            academic_year,
            source_id
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            name,
            "PhD",
            school,
            department,
            "Full Time",
            None,
            "As per UGC regulations",
            "As per official university PhD admission notification",
            None,
            "2026-27",
            source_id
        ))


# ==========================================
# SAVE DATABASE
# ==========================================

connection.commit()


# ==========================================
# VERIFY PhD COUNT
# ==========================================

cursor.execute("""
SELECT COUNT(*)
FROM courses
WHERE level = 'PhD'
""")

phd_count = cursor.fetchone()[0]


# ==========================================
# CHECK DUPLICATES
# ==========================================

cursor.execute("""
SELECT name, COUNT(*)
FROM courses
WHERE level = 'PhD'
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
print("      PhD PROGRAMME IMPORT COMPLETE 🎓")
print("==========================================")
print()

print(f"PhD programmes in database: {phd_count}")

print()

if duplicates:

    print("WARNING: Duplicate PhD programmes found:")

    for duplicate in duplicates:
        print(duplicate)

else:

    print("No duplicate PhD programmes found! ✅")

print()
print("Official source:")
print(source_url)

print()
print("==========================================")