import sqlite3
import os
import re


# ==========================================
# DATABASE PATH
# ==========================================

DATABASE_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "database",
    "university.db"
)


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():
    return sqlite3.connect(DATABASE_PATH)


# ==========================================
# NORMALIZE TEXT
# ==========================================

def normalize_text(text):
    """
    Convert text into a simpler form so that
    different ways of asking can be compared.
    """

    if not text:
        return ""

    text = text.lower()

    # Replace common punctuation with spaces
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


# ==========================================
# SEARCH PROGRAMMES
# ==========================================

def search_programmes(query):

    query = normalize_text(query)

    if not query:
        return []

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            name,
            department,
            duration,
            seats,
            eligibility,
            admission_mode,
            fees,
            level,
            school,
            academic_year
        FROM courses
    """)

    courses = cursor.fetchall()

    connection.close()

    results = []

    # Break user's question into words
    query_words = query.split()

    for course in courses:

        (
            course_id,
            name,
            department,
            duration,
            seats,
            eligibility,
            admission_mode,
            fees,
            level,
            school,
            academic_year
        ) = course

        # Combine searchable fields
        searchable_text = normalize_text(
            f"{name} {department} {school} {level}"
        )

        score = 0

        # --------------------------------------
        # EXACT NAME MATCH
        # --------------------------------------

        normalized_name = normalize_text(name)

        if query == normalized_name:
            score += 100

        # --------------------------------------
        # QUERY INSIDE COURSE NAME
        # --------------------------------------

        if query in normalized_name:
            score += 80

        # --------------------------------------
        # WORD MATCHING
        # --------------------------------------

        for word in query_words:

            if len(word) < 2:
                continue

            if word in searchable_text:
                score += 10

        # --------------------------------------
        # DEPARTMENT MATCH
        # --------------------------------------

        normalized_department = normalize_text(department)

        if query == normalized_department:
            score += 60

        elif query in normalized_department:
            score += 40

        # --------------------------------------
        # SCHOOL MATCH
        # --------------------------------------

        normalized_school = normalize_text(school)

        if query in normalized_school:
            score += 30

        # --------------------------------------
        # LEVEL MATCH
        # --------------------------------------

        normalized_level = normalize_text(level)

        if query == normalized_level:
            score += 20

        # --------------------------------------
        # SAVE RESULT
        # --------------------------------------

        if score > 0:

            results.append({
                "score": score,
                "id": course_id,
                "name": name,
                "department": department,
                "duration": duration,
                "seats": seats,
                "eligibility": eligibility,
                "admission_mode": admission_mode,
                "fees": fees,
                "level": level,
                "school": school,
                "academic_year": academic_year
            })

    # Highest score first
    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results