import sqlite3
import os

# ==========================================
# DATABASE PATH
# ==========================================

DATABASE_PATH = os.path.join(
    os.path.dirname(__file__),
    "university.db"
)

# ==========================================
# CONNECT TO DATABASE
# ==========================================

connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()

try:

    print("\n========== STARTING SCHOOL CLEANUP ==========\n")

    # ------------------------------------------
    # 1. FIX SOCIAL SCIENCES
    # ------------------------------------------

    cursor.execute("""
        UPDATE courses
        SET school = 'School of Social Sciences'
        WHERE school = 'School of Social Science'
    """)

    print(
        f"Fixed Social Sciences courses: "
        f"{cursor.rowcount}"
    )

    # ------------------------------------------
    # 2. FIX HIMALAYAN RESEARCH CENTRE
    # ------------------------------------------

    cursor.execute("""
        UPDATE courses
        SET school = 'Nityanand Himalayan Research and Study Centre'
        WHERE school = 'Nitya Nand Himalayan Research and Study Centre'
    """)

    print(
        f"Fixed Himalayan Centre courses: "
        f"{cursor.rowcount}"
    )

    # ------------------------------------------
    # 3. DELETE UNUSED DUPLICATE SCHOOL
    # ------------------------------------------

    cursor.execute("""
        DELETE FROM schools
        WHERE id = 39
        AND name = 'School of Social Science'
    """)

    print(
        f"Deleted duplicate Social Science school: "
        f"{cursor.rowcount}"
    )

    # ------------------------------------------
    # 4. DELETE UNUSED DUPLICATE HIMALAYAN SCHOOL
    # ------------------------------------------

    cursor.execute("""
        DELETE FROM schools
        WHERE id = 45
        AND name = 'Nitya Nand Himalayan Research and Study Centre'
    """)

    print(
        f"Deleted duplicate Himalayan school: "
        f"{cursor.rowcount}"
    )

    # ------------------------------------------
    # SAVE CHANGES
    # ------------------------------------------

    connection.commit()

    print("\n==========================================")
    print("SCHOOL CLEANUP COMPLETED SUCCESSFULLY")
    print("==========================================\n")

except Exception as error:

    # ------------------------------------------
    # ROLLBACK IF ANYTHING GOES WRONG
    # ------------------------------------------

    connection.rollback()

    print("\n==========================================")
    print("ERROR — NO CHANGES WERE SAVED")
    print("==========================================")
    print(error)

finally:

    connection.close()