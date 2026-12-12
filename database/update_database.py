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
# SQL FILE PATH
# ==========================================

SQL_FILE = os.path.join(
    os.path.dirname(__file__),
    "update_all_programmes.sql"
)

# ==========================================
# RUN SQL UPDATE
# ==========================================

connection = sqlite3.connect(DATABASE_PATH)

with open(SQL_FILE, "r", encoding="utf-8") as file:
    sql_script = file.read()

connection.executescript(sql_script)
connection.commit()

connection.close()

print("==================================================")
print("DATABASE UPDATED SUCCESSFULLY")
print("==================================================")