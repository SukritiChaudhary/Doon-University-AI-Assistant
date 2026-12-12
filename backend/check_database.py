import sqlite3

connection = sqlite3.connect("../database/university.db")
cursor = connection.cursor()


# ==========================================
# PROGRAMME LEVELS
# ==========================================

levels = ["UG", "PG", "PhD", "Certificate"]


# ==========================================
# CHECK PROGRAMMES
# ==========================================

for level in levels:

    print("\n==========================================")
    print(f"          {level} PROGRAMMES")
    print("==========================================\n")

    cursor.execute("""
    SELECT
        id,
        name,
        school,
        department,
        academic_year,
        source_id
    FROM courses
    WHERE level = ?
    ORDER BY id
    """, (level,))

    programmes = cursor.fetchall()

    for programme in programmes:

        print(
            f"ID: {programme[0]} | "
            f"Name: {programme[1]} | "
            f"School: {programme[2]} | "
            f"Department: {programme[3]} | "
            f"Year: {programme[4]} | "
            f"Source ID: {programme[5]}"
        )

    print(f"\nTotal {level} programmes: {len(programmes)}")


# ==========================================
# PROGRAMME DUPLICATE CHECK
# ==========================================

print("\n==========================================")
print("       PROGRAMME DUPLICATE CHECK")
print("==========================================\n")

for level in levels:

    cursor.execute("""
    SELECT name, COUNT(*)
    FROM courses
    WHERE level = ?
    GROUP BY name
    HAVING COUNT(*) > 1
    """, (level,))

    duplicates = cursor.fetchall()

    print(f"{level} duplicates:")

    if duplicates:

        for duplicate in duplicates:
            print(duplicate)

    else:

        print("None ✅")

    print()


# ==========================================
# UNIVERSITY INFORMATION
# ==========================================

print("\n==========================================")
print("       UNIVERSITY BASIC INFORMATION")
print("==========================================\n")

cursor.execute("""
SELECT
    id,
    category,
    title,
    information,
    source_id,
    last_updated
FROM university_info
ORDER BY id
""")

university_info = cursor.fetchall()


for info in university_info:

    print(
        f"ID: {info[0]} | "
        f"Category: {info[1]} | "
        f"Title: {info[2]} | "
        f"Source ID: {info[4]} | "
        f"Year: {info[5]}"
    )

    print(f"Information: {info[3]}")
    print()


# ==========================================
# UNIVERSITY INFORMATION COUNT
# ==========================================

cursor.execute("""
SELECT COUNT(*)
FROM university_info
""")

info_count = cursor.fetchone()[0]


print("==========================================")
print("       UNIVERSITY INFO SUMMARY")
print("==========================================")

print(f"\nTotal university information records: {info_count}")


# ==========================================
# UNIVERSITY INFORMATION DUPLICATES
# ==========================================

cursor.execute("""
SELECT title, COUNT(*)
FROM university_info
GROUP BY title
HAVING COUNT(*) > 1
""")

info_duplicates = cursor.fetchall()


print("\nDuplicate university information:")

if info_duplicates:

    for duplicate in info_duplicates:
        print(duplicate)

else:

    print("None ✅")


# ==========================================
# FINAL PROGRAMME SUMMARY
# ==========================================

print("\n==========================================")
print("          FINAL DATABASE SUMMARY")
print("==========================================")

total_count = 0

for level in levels:

    cursor.execute("""
    SELECT COUNT(*)
    FROM courses
    WHERE level = ?
    """, (level,))

    count = cursor.fetchone()[0]

    total_count += count

    print(f"{level:<15}: {count}")


print("------------------------------------------")
print(f"{'TOTAL PROGRAMMES':<15}: {total_count}")
print(f"{'UNIVERSITY INFO':<15}: {info_count}")
print("==========================================")


# ==========================================
# CLOSE DATABASE
# ==========================================

connection.close()

print("\nDatabase verification completed. 🔎")
print("No data was changed. ✅")
print("==========================================")