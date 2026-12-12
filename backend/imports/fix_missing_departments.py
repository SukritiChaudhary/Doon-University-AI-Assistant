import sqlite3


# ==========================================
# DATABASE
# ==========================================

database_path = "../../database/university.db"

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")


# ==========================================
# MISSING / CORRECT DEPARTMENTS
# ==========================================

departments = [

    ("Department of Design", "School of Design"),

    ("Department of Applied Psychology", "School of Social Sciences"),

    ("Department of Commerce", "School of Management"),

    ("Department of Computer Science and Engineering", "School of Technology"),

    ("Department of Environmental Technology",
     "School of Environment & Natural Resources"),

    ("Department of Media and Communication Studies",
     "School of Media & Communication Studies"),

    ("Department of Theatre",
     "Nityanand Himalayan Research and Study Centre"),

    ("Department of Environmental Science - Natural Resource Management",
     "School of Environment & Natural Resources"),

    ("Department of Urban Development Management",
     "Global South Centre for Urban Studies"),

    ("Department of Sanskrit", "School of Languages"),

    ("Department of Garhwali Language",
     "Nityanand Himalayan Research and Study Centre"),

    ("Department of Kumauni Language",
     "Nityanand Himalayan Research and Study Centre"),

    ("Department of Jaunsari Language",
     "Nityanand Himalayan Research and Study Centre")
]


# ==========================================
# INSERT MISSING DEPARTMENTS
# ==========================================

for department_name, school_name in departments:

    cursor.execute("""
    SELECT id
    FROM schools
    WHERE LOWER(name) = LOWER(?)
    """, (school_name,))

    school = cursor.fetchone()

    if school is None:
        print(
            f"WARNING: School not found: {school_name}"
        )
        continue

    school_id = school[0]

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


# ==========================================
# SAVE
# ==========================================

connection.commit()


# ==========================================
# SUMMARY
# ==========================================

cursor.execute("""
SELECT COUNT(*)
FROM departments
""")

department_count = cursor.fetchone()[0]


cursor.execute("""
SELECT name, COUNT(*)
FROM departments
GROUP BY name
HAVING COUNT(*) > 1
""")

duplicates = cursor.fetchall()


print()
print("==========================================")
print("   MISSING DEPARTMENTS FIXED")
print("==========================================")
print()

print(f"Total departments: {department_count}")

print()

if duplicates:

    print("Duplicate departments:")

    for duplicate in duplicates:
        print(duplicate)

else:

    print("Department duplicates: None ✅")

print()
print("No courses were changed or deleted. ✅")
print("==========================================")


connection.close()
