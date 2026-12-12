import sqlite3
import os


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

source_title = "Doon University Official PG Programmes"

source_url = "https://doonuniversity.ac.in/programme/pg"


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


# Get source ID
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
# OFFICIAL PG PROGRAMMES
# ==========================================
#
# Programme names are taken from the current
# official Doon University PG programme page.
#
# We are intentionally NOT guessing:
# - seats
# - eligibility
# - admission mode
# - fees
# - duration
#
# These will be added later from official
# 2026-27 admission documents.
# ==========================================

pg_programmes = [

    (
        "M.Tech (Environmental Technology)",
        "School of Environment & Natural Resources",
        "Environmental Technology"
    ),

    (
        "M.Sc (Environmental Science)",
        "School of Environment & Natural Resources",
        "Environmental Science"
    ),

    (
        "M.Sc (Physics)",
        "School of Physical Sciences",
        "Physics"
    ),

    (
        "M.Sc (Chemistry)",
        "School of Physical Sciences",
        "Chemistry"
    ),

    (
        "M.Sc (Mathematics)",
        "School of Physical Sciences",
        "Mathematics"
    ),

    (
        "M.Sc (Computer Science)",
        "School of Physical Sciences",
        "Computer Science"
    ),

    (
        "M.Tech Computer Science and Engineering",
        "School of Technology",
        "Computer Science and Engineering"
    ),

    (
        "MBA",
        "School of Management",
        "Management"
    ),

    (
        "MA (Japanese)",
        "School of Languages",
        "Japanese"
    ),

    (
        "MA (English)",
        "School of Languages",
        "English"
    ),

    (
        "MA (Social Work)",
        "School of Social Sciences",
        "Social Work"
    ),

    (
        "M.Sc in Applied Psychology [Specialization: Counseling Psychology and Psychotherapy]",
        "School of Social Sciences",
        "Applied Psychology"
    ),

    (
        "MA (Anthropology)",
        "School of Social Sciences",
        "Anthropology"
    ),

    (
        "MA (Economics)",
        "School of Social Sciences",
        "Economics"
    ),

    (
        "MA (Media and Communication Studies)",
        "School of Media & Communication Studies",
        "Media and Communication Studies"
    ),

    (
        "M.A./M.Sc. (Geography)",
        "Nityanand Himalayan Research and Study Centre",
        "Geography"
    ),

    (
        "MSc (Geology)",
        "Nityanand Himalayan Research and Study Centre",
        "Geology"
    ),

    (
        "MA (Theatre)",
        "Nityanand Himalayan Research and Study Centre",
        "Theatre"
    ),

    (
        "MSc (Environmental Science Specialisation in Natural Resource Management)",
        "School of Environment & Natural Resources",
        "Environmental Science - Natural Resource Management"
    ),

    (
        "MBA (Executive)",
        "School of Management",
        "Management"
    ),

    (
        "MA (Spanish)",
        "School of Languages",
        "Spanish"
    ),

    (
        "MA (German)",
        "School of Languages",
        "German"
    ),

    (
        "MA (Chinese)",
        "School of Languages",
        "Chinese"
    ),

    (
        "MA (French)",
        "School of Languages",
        "French"
    ),

    (
        "M.Sc. in Urban Development Management",
        "Global South Centre for Urban Studies",
        "Urban Development Management"
    ),

    (
        "M.A. in Hindu Studies",
        "Centre for Hindu Studies",
        "Hindu Studies"
    )
]


# ==========================================
# INSERT / UPDATE PG PROGRAMMES
# ==========================================

for programme in pg_programmes:

    name = programme[0]
    school = programme[1]
    department = programme[2]

    # Check whether programme already exists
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
            "PG",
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
            "PG",
            school,
            department,
            None,
            None,
            None,
            None,
            None,
            "2026-27",
            source_id
        ))


# ==========================================
# SAVE DATABASE
# ==========================================

connection.commit()


# ==========================================
# VERIFY PG COUNT
# ==========================================

cursor.execute("""
SELECT COUNT(*)
FROM courses
WHERE level = 'PG'
""")

pg_count = cursor.fetchone()[0]


# ==========================================
# CHECK PG DUPLICATES
# ==========================================

cursor.execute("""
SELECT name, COUNT(*)
FROM courses
WHERE level = 'PG'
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
print("     PG PROGRAMME IMPORT COMPLETE 🎓")
print("==========================================")
print()

print(f"PG programmes in database: {pg_count}")

print()

if duplicates:

    print("WARNING: Duplicate PG programmes found:")

    for duplicate in duplicates:
        print(duplicate)

else:

    print("No duplicate PG programmes found! ✅")

print()
print("Official source:")
print(source_url)

print()
print("==========================================")