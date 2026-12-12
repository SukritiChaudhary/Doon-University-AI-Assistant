import sqlite3
import os

DATABASE_PATH = os.path.join(
    os.path.dirname(__file__),
    "university.db"
)

connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()

print("\n========== COURSES IN SCHOOL OF SOCIAL SCIENCE ==========\n")

cursor.execute("""
    SELECT id, name, department, level
    FROM courses
    WHERE school = 'School of Social Science'
    ORDER BY id
""")

for row in cursor.fetchall():
    print(
        f"ID: {row[0]} | "
        f"{row[1]} | "
        f"Department: {row[2]} | "
        f"Level: {row[3]}"
    )


print("\n========== COURSES IN NITYA NAND SPELLING ==========\n")

cursor.execute("""
    SELECT id, name, department, level
    FROM courses
    WHERE school = 'Nitya Nand Himalayan Research and Study Centre'
    ORDER BY id
""")

for row in cursor.fetchall():
    print(
        f"ID: {row[0]} | "
        f"{row[1]} | "
        f"Department: {row[2]} | "
        f"Level: {row[3]}"
    )


print("\n========== COURSES IN NITYANAND SPELLING ==========\n")

cursor.execute("""
    SELECT id, name, department, level
    FROM courses
    WHERE school = 'Nityanand Himalayan Research and Study Centre'
    ORDER BY id
""")

for row in cursor.fetchall():
    print(
        f"ID: {row[0]} | "
        f"{row[1]} | "
        f"Department: {row[2]} | "
        f"Level: {row[3]}"
    )

connection.close()

print("\n========== DONE ==========\n")