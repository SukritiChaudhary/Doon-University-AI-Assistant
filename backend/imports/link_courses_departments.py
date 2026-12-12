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
# 1. CHECK COURSES TABLE
# ==========================================

cursor.execute("PRAGMA table_info(courses)")

course_columns = [column[1] for column in cursor.fetchall()]


# ==========================================
# 2. ADD department_id IF NEEDED
# ==========================================

if "department_id" not in course_columns:

    cursor.execute("""
    ALTER TABLE courses
    ADD COLUMN department_id INTEGER
    """)

    print("department_id column added successfully. ✅")

else:

    print("department_id column already exists. ✅")


# ==========================================
# 3. LINK COURSES TO DEPARTMENTS
# ==========================================

cursor.execute("""
SELECT
    id,
    name,
    department,
    school
FROM courses
""")

courses = cursor.fetchall()


linked = 0
unlinked = 0


for course in courses:

    course_id = course[0]
    course_name = course[1]
    department_name = course[2]
    school_name = course[3]


    # --------------------------------------
    # FIND DEPARTMENT
    # --------------------------------------

    department_id = None


    # First try exact department name
    if department_name:

        cursor.execute("""
        SELECT id
        FROM departments
        WHERE LOWER(name) = LOWER(?)
        """, (department_name,))

        result = cursor.fetchone()

        if result:
            department_id = result[0]


    # --------------------------------------
    # TRY "DEPARTMENT OF" FORMAT
    # --------------------------------------

    if department_id is None and department_name:

        possible_name = "Department of " + department_name

        cursor.execute("""
        SELECT id
        FROM departments
        WHERE LOWER(name) = LOWER(?)
        """, (possible_name,))

        result = cursor.fetchone()

        if result:
            department_id = result[0]


    # --------------------------------------
    # TRY USING SCHOOL + DEPARTMENT
    # --------------------------------------

    if department_id is None and department_name and school_name:

        cursor.execute("""
        SELECT d.id
        FROM departments d
        JOIN schools s
        ON d.school_id = s.id
        WHERE LOWER(d.name) LIKE LOWER(?)
        AND LOWER(s.name) = LOWER(?)
        """, (
            "%" + department_name + "%",
            school_name
        ))

        result = cursor.fetchone()

        if result:
            department_id = result[0]


    # --------------------------------------
    # UPDATE COURSE
    # --------------------------------------

    if department_id is not None:

        cursor.execute("""
        UPDATE courses
        SET department_id = ?
        WHERE id = ?
        """, (
            department_id,
            course_id
        ))

        linked += 1

    else:

        print(
            f"UNLINKED → ID: {course_id} | "
            f"{course_name} | "
            f"Department: {department_name} | "
            f"School: {school_name}"
        )

        unlinked += 1


# ==========================================
# SAVE
# ==========================================

connection.commit()


# ==========================================
# VERIFICATION
# ==========================================

cursor.execute("""
SELECT COUNT(*)
FROM courses
WHERE department_id IS NOT NULL
""")

linked_count = cursor.fetchone()[0]


cursor.execute("""
SELECT COUNT(*)
FROM courses
WHERE department_id IS NULL
""")

unlinked_count = cursor.fetchone()[0]


# ==========================================
# SHOW RELATIONSHIPS
# ==========================================

print()
print("==========================================")
print("      COURSE → DEPARTMENT LINKING")
print("==========================================")

print()
print(f"Courses processed : {len(courses)}")
print(f"Courses linked    : {linked_count}")
print(f"Courses unlinked  : {unlinked_count}")


# ==========================================
# SHOW LINKED COURSES
# ==========================================

print()
print("==========================================")
print("        LINKED PROGRAMMES")
print("==========================================")

cursor.execute("""
SELECT
    c.id,
    c.name,
    d.name,
    s.name
FROM courses c
JOIN departments d
ON c.department_id = d.id
JOIN schools s
ON d.school_id = s.id
ORDER BY c.id
""")

linked_courses = cursor.fetchall()


for course in linked_courses:

    print(
        f"ID: {course[0]} | "
        f"Programme: {course[1]} | "
        f"Department: {course[2]} | "
        f"School: {course[3]}"
    )


# ==========================================
# FINAL STATUS
# ==========================================

print()
print("==========================================")

if unlinked_count == 0:

    print("ALL COURSES LINKED SUCCESSFULLY! 🎉")

else:

    print(
        f"WARNING: {unlinked_count} programme(s) "
        "could not be linked."
    )

print("==========================================")


# ==========================================
# CLOSE
# ==========================================

connection.close()