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
# ENABLE FOREIGN KEYS
# ==========================================

cursor.execute("PRAGMA foreign_keys = ON")


# ==========================================
# OFFICIAL SOURCE
# ==========================================

source_title = "Doon University Official Schools and Departments"
source_url = "https://www.doonuniversity.ac.in/"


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
# OFFICIAL SCHOOLS
# ==========================================

schools = [

    "School of Languages",

    "School of Management",

    "School of Social Sciences",

    "School of Environment & Natural Resources",

    "School of Design",

    "School of Physical Sciences",

    "School of Technology",

    "School of Media & Communication Studies",

    "Nityanand Himalayan Research and Study Centre",

    "School of Biological Sciences",

    "Global South Centre for Urban Studies",

    "Centre for Hindu Studies"
]


# ==========================================
# INSERT SCHOOLS
# ==========================================

for school_name in schools:

    cursor.execute("""
    INSERT OR IGNORE INTO schools
    (
        name,
        description
    )
    VALUES (?, ?)
    """, (
        school_name,
        None
    ))


# ==========================================
# OFFICIAL DEPARTMENTS
# ==========================================
#
# These are linked to the corresponding
# school using school_id.
# ==========================================

departments = [

    # --------------------------------------
    # SCHOOL OF LANGUAGES
    # --------------------------------------

    (
        "Department of English",
        "School of Languages"
    ),

    (
        "Department of Spanish",
        "School of Languages"
    ),

    (
        "Department of German",
        "School of Languages"
    ),

    (
        "Department of Chinese",
        "School of Languages"
    ),

    (
        "Department of Japanese",
        "School of Languages"
    ),

    (
        "Department of French",
        "School of Languages"
    ),


    # --------------------------------------
    # SCHOOL OF MANAGEMENT
    # --------------------------------------

    (
        "Department of Management",
        "School of Management"
    ),


    # --------------------------------------
    # SCHOOL OF SOCIAL SCIENCES
    # --------------------------------------

    (
        "Department of Economics",
        "School of Social Sciences"
    ),

    (
        "Department of Psychology",
        "School of Social Sciences"
    ),

    (
        "Department of Social Work",
        "School of Social Sciences"
    ),

    (
        "Department of Anthropology",
        "School of Social Sciences"
    ),


    # --------------------------------------
    # ENVIRONMENT
    # --------------------------------------

    (
        "Department of Environmental Science",
        "School of Environment & Natural Resources"
    ),


    # --------------------------------------
    # PHYSICAL SCIENCES
    # --------------------------------------

    (
        "Department of Physics",
        "School of Physical Sciences"
    ),

    (
        "Department of Chemistry",
        "School of Physical Sciences"
    ),

    (
        "Department of Mathematics",
        "School of Physical Sciences"
    ),


    # --------------------------------------
    # SCHOOL OF TECHNOLOGY
    # --------------------------------------

    (
        "Department of Computer Science",
        "School of Technology"
    ),


    # --------------------------------------
    # MEDIA & COMMUNICATION
    # --------------------------------------

    (
        "Department of Media & Communication Studies",
        "School of Media & Communication Studies"
    ),


    # --------------------------------------
    # HIMALAYAN RESEARCH CENTRE
    # --------------------------------------

    (
        "Department of Geography",
        "Nityanand Himalayan Research and Study Centre"
    ),

    (
        "Department of Geology",
        "Nityanand Himalayan Research and Study Centre"
    ),


    # --------------------------------------
    # BIOLOGICAL SCIENCES
    # --------------------------------------

    (
        "Department of Biological Sciences",
        "School of Biological Sciences"
    ),


    # --------------------------------------
    # URBAN STUDIES
    # --------------------------------------

    (
        "Department of Urban Studies",
        "Global South Centre for Urban Studies"
    ),


    # --------------------------------------
    # HINDU STUDIES
    # --------------------------------------

    (
        "Department of Hindu Studies",
        "Centre for Hindu Studies"
    )
]


# ==========================================
# INSERT DEPARTMENTS
# ==========================================

for department_name, school_name in departments:

    # Find school ID

    cursor.execute("""
    SELECT id
    FROM schools
    WHERE name = ?
    """, (school_name,))

    school_result = cursor.fetchone()


    if school_result:

        school_id = school_result[0]


        cursor.execute("""
        INSERT OR IGNORE INTO departments
        (
            name,
            school_id,
            description
        )
        VALUES (?, ?, ?)
        """, (
            department_name,
            school_id,
            None
        ))


    else:

        print(
            f"WARNING: School not found for department: "
            f"{department_name}"
        )


# ==========================================
# SAVE
# ==========================================

connection.commit()


# ==========================================
# COUNT SCHOOLS
# ==========================================

cursor.execute("""
SELECT COUNT(*)
FROM schools
""")

school_count = cursor.fetchone()[0]


# ==========================================
# COUNT DEPARTMENTS
# ==========================================

cursor.execute("""
SELECT COUNT(*)
FROM departments
""")

department_count = cursor.fetchone()[0]


# ==========================================
# CHECK DUPLICATE SCHOOLS
# ==========================================

cursor.execute("""
SELECT name, COUNT(*)
FROM schools
GROUP BY name
HAVING COUNT(*) > 1
""")

school_duplicates = cursor.fetchall()


# ==========================================
# CHECK DUPLICATE DEPARTMENTS
# ==========================================

cursor.execute("""
SELECT name, COUNT(*)
FROM departments
GROUP BY name
HAVING COUNT(*) > 1
""")

department_duplicates = cursor.fetchall()


# ==========================================
# CLOSE DATABASE
# ==========================================

connection.close()


# ==========================================
# FINAL OUTPUT
# ==========================================

print()
print("==========================================")
print(" SCHOOLS & DEPARTMENTS IMPORT COMPLETE")
print("==========================================")
print()

print(f"Schools: {school_count}")
print(f"Departments: {department_count}")

print()

print("School duplicates:")

if school_duplicates:

    for duplicate in school_duplicates:
        print(duplicate)

else:

    print("None ✅")


print()

print("Department duplicates:")

if department_duplicates:

    for duplicate in department_duplicates:
        print(duplicate)

else:

    print("None ✅")


print()
print("Official source:")
print(source_url)

print()
print("==========================================")