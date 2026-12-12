import sqlite3
import os


# =========================================================
# DATABASE PATH
# =========================================================

DATABASE_PATH = os.path.join(
    os.path.dirname(__file__),
    "database",
    "university.db"
)


# =========================================================
# OFFICIAL DOON UNIVERSITY NOTICES PAGE
# =========================================================

OFFICIAL_NOTICES_URL = "https://doonuniversity.ac.in/home/all_notices"


# =========================================================
# CURRENT OFFICIAL NOTICES
# =========================================================

NOTICES = [

    {
        "title": "Call for Papers – International Conference “Understanding Bharat through Bhashas”",
        "content": "Call for Papers for the International Conference “Understanding Bharat through Bhashas”. Please refer to the official Doon University notice for complete details.",
        "notice_date": "2026",
        "category": "Conference",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Notice: Orientation Programme for Certificate Course in Foreign Languages",
        "content": "Notice regarding the Orientation Programme for the Certificate Course in Foreign Languages. Please refer to the official Doon University notice for complete details.",
        "notice_date": "2026",
        "category": "Certificate Course",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Advertisement for the Post of Project Assistant under DST-Sponsored Research Project",
        "content": "Advertisement for the post of Project Assistant under a DST-Sponsored Research Project. Please refer to the official Doon University notice for eligibility, application procedure and other details.",
        "notice_date": "2026",
        "category": "Recruitment",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Notice Regarding Payment of Semester Fee by Ph.D. Scholars",
        "content": "Notice regarding payment of semester fee by Ph.D. Scholars. Please refer to the official Doon University notice for complete fee-payment details.",
        "notice_date": "2026",
        "category": "Fee",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Notice Regarding Semester Registration and Fee Payment",
        "content": "Notice regarding semester registration and fee payment. Please refer to the official Doon University notice for the applicable registration and fee-payment details.",
        "notice_date": "2026",
        "category": "Academic",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "National Service Scheme (NSS) Registration 2026–27",
        "content": "Registrations are open for the National Service Scheme (NSS), Doon University, for the academic session 2026–27. Please refer to the official notice for registration details.",
        "notice_date": "2026",
        "category": "Student Affairs",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Notice Regarding National Scholarship Portal (NSP) Scholarship Applications for AY 2026–27 – Revised Guidelines and Verification Process",
        "content": "Notice regarding National Scholarship Portal (NSP) Scholarship Applications for the academic year 2026–27, including revised guidelines and verification process. Please refer to the official notice for complete details.",
        "notice_date": "2026",
        "category": "Scholarship",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Hostel Fee Payment 2026–27",
        "content": "Official notice/link for payment of Hostel Fee for the academic session 2026–27. Please refer to the official Doon University notice for payment details.",
        "notice_date": "2026",
        "category": "Hostel",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "National Scholarship Portal (NSP) – Fresh & Renewal Scholarship Applications for Academic Year 2026–27",
        "content": "Notice regarding fresh and renewal scholarship applications through the National Scholarship Portal (NSP) for the academic year 2026–27. Please refer to the official notice for complete details.",
        "notice_date": "2026",
        "category": "Scholarship",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Online Fee Payment Portal for Students",
        "content": "Official notice regarding the online fee payment portal for students. Please refer to the Doon University notice page for the applicable payment details.",
        "notice_date": "2026",
        "category": "Fee",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Notice Regarding Strict Compliance with the Flag Code of India",
        "content": "Notice regarding strict compliance with the Flag Code of India, 2002, as amended in 2021 and 2022.",
        "notice_date": "2026",
        "category": "General",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Notification regarding minimum standard for the grant of UG and PG degree",
        "content": "Notification regarding the minimum standard for the grant of undergraduate and postgraduate degrees. Please refer to the official notice for complete details.",
        "notice_date": "2026",
        "category": "Academic",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Information regarding distribution of degree certificates for students passed out in the academic year 2023",
        "content": "Information regarding distribution of degree certificates for students who passed out in the academic year 2023. Please refer to the official notice for complete details.",
        "notice_date": "2026",
        "category": "Academic",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Student Registration and Credit Transfer under ABC (Academic Bank of Credits)",
        "content": "Information regarding student registration and credit transfer under the Academic Bank of Credits (ABC). Please refer to the official notice for complete details.",
        "notice_date": "2026",
        "category": "Academic",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    },

    {
        "title": "Office Order regarding appointment of Nodal Officer for State Institutional Ranking Framework (SIRF)",
        "content": "Office order regarding appointment of the Nodal Officer for the State Institutional Ranking Framework (SIRF) in Doon University.",
        "notice_date": "2026",
        "category": "Administration",
        "source_url": OFFICIAL_NOTICES_URL,
        "last_updated": "2026-09-05"
    }

]


# =========================================================
# CREATE TABLE
# =========================================================

def create_table(connection):

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT,
            notice_date TEXT,
            category TEXT,
            source_url TEXT,
            last_updated TEXT
        )
    """)

    connection.commit()


# =========================================================
# INSERT NOTICES
# =========================================================

def insert_notices(connection):

    cursor = connection.cursor()

    inserted = 0
    skipped = 0

    for notice in NOTICES:

        # Prevent duplicate notices with the same title
        cursor.execute("""
            SELECT id
            FROM notices
            WHERE title = ?
        """, (notice["title"],))

        existing = cursor.fetchone()

        if existing:
            skipped += 1
            continue

        cursor.execute("""
            INSERT INTO notices (
                title,
                content,
                notice_date,
                category,
                source_url,
                last_updated
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            notice["title"],
            notice["content"],
            notice["notice_date"],
            notice["category"],
            notice["source_url"],
            notice["last_updated"]
        ))

        inserted += 1

    connection.commit()

    return inserted, skipped


# =========================================================
# MAIN
# =========================================================

def main():

    print("Connecting to university database...")

    connection = sqlite3.connect(DATABASE_PATH)

    try:

        create_table(connection)

        inserted, skipped = insert_notices(connection)

        print()
        print("==========================================")
        print("NOTICE DATABASE UPDATE COMPLETE")
        print("==========================================")
        print(f"New notices inserted : {inserted}")
        print(f"Duplicate notices    : {skipped}")

        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM notices
        """)

        total = cursor.fetchone()[0]

        print(f"Total notices in DB  : {total}")
        print("==========================================")

    finally:

        connection.close()


if __name__ == "__main__":
    main()