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
    """
    Create and return a connection to
    the university SQLite database.
    """

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    # Allows columns to be accessed by name
    connection.row_factory = sqlite3.Row

    return connection


# ==========================================
# GET ALL COURSES
# ==========================================

def get_all_courses():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            c.id,
            c.name,
            c.level,
            c.department,
            c.school,
            c.duration,
            c.seats,
            c.eligibility,
            c.admission_mode,
            c.fees,
            c.academic_year,
            c.source_id,
            d.name AS department_name,
            s.name AS school_name

        FROM courses c

        LEFT JOIN departments d
            ON c.department_id = d.id

        LEFT JOIN schools s
            ON d.school_id = s.id

        ORDER BY c.id
    """)

    courses = cursor.fetchall()

    connection.close()

    return courses


# ==========================================
# GET COURSE BY NAME
# ==========================================

def get_course_by_name(course_name):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            c.*,
            d.name AS department_name,
            s.name AS school_name

        FROM courses c

        LEFT JOIN departments d
            ON c.department_id = d.id

        LEFT JOIN schools s
            ON d.school_id = s.id

        WHERE LOWER(c.name) LIKE LOWER(?)

        LIMIT 1
    """, (
        "%" + course_name + "%",
    ))

    course = cursor.fetchone()

    connection.close()

    return course


# ==========================================
# GET COURSES BY LEVEL
# ==========================================

def get_courses_by_level(level):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            c.*,
            d.name AS department_name,
            s.name AS school_name

        FROM courses c

        LEFT JOIN departments d
            ON c.department_id = d.id

        LEFT JOIN schools s
            ON d.school_id = s.id

        WHERE LOWER(c.level) = LOWER(?)

        ORDER BY c.id
    """, (
        level,
    ))

    courses = cursor.fetchall()

    connection.close()

    return courses


# ==========================================
# GET SPECIFIC CERTIFICATE BY SUBJECT
# ==========================================

def get_certificate_by_subject(subject):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            c.*,
            d.name AS department_name,
            s.name AS school_name
        FROM courses c
        LEFT JOIN departments d
            ON c.department_id = d.id
        LEFT JOIN schools s
            ON d.school_id = s.id
        WHERE
            LOWER(TRIM(c.level)) = 'certificate'
            AND LOWER(c.name) LIKE LOWER(?)
        ORDER BY c.id
        LIMIT 1
    """, ("%" + subject + "%",))

    course = cursor.fetchone()
    connection.close()
    return course


# ==========================================
# GET COURSES BY SCHOOL
# ==========================================

def get_courses_by_school(school_name):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            c.*,
            d.name AS department_name,
            s.name AS school_name

        FROM courses c

        JOIN departments d
            ON c.department_id = d.id

        JOIN schools s
            ON d.school_id = s.id

        WHERE LOWER(s.name) LIKE LOWER(?)

        ORDER BY c.id
    """, (
        "%" + school_name + "%",
    ))

    courses = cursor.fetchall()

    connection.close()

    return courses


# ==========================================
# GET COURSES BY DEPARTMENT
# ==========================================

def get_courses_by_department(department_name):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            c.*,
            d.name AS department_name,
            s.name AS school_name

        FROM courses c

        JOIN departments d
            ON c.department_id = d.id

        JOIN schools s
            ON d.school_id = s.id

        WHERE LOWER(d.name) LIKE LOWER(?)

        ORDER BY c.id
    """, (
        "%" + department_name + "%",
    ))

    courses = cursor.fetchall()

    connection.close()

    return courses


# ==========================================
# GET UNIVERSITY INFORMATION
# ==========================================

def get_university_info():

    connection = get_connection()
    cursor = connection.cursor()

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

    information = cursor.fetchall()

    connection.close()

    return information


# ==========================================
# SEARCH UNIVERSITY INFORMATION
# ==========================================

def search_university_info(keyword):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            category,
            title,
            information,
            source_id,
            last_updated

        FROM university_info

        WHERE
            LOWER(title) LIKE LOWER(?)
            OR
            LOWER(information) LIKE LOWER(?)

        ORDER BY id
    """, (
        "%" + keyword + "%",
        "%" + keyword + "%"
    ))

    information = cursor.fetchall()

    connection.close()

    return information


# ==========================================
# GET ALL SCHOOLS
# ==========================================

def get_all_schools():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            name,
            description

        FROM schools

        ORDER BY name
    """)

    schools = cursor.fetchall()

    connection.close()

    return schools


# ==========================================
# GET ALL DEPARTMENTS
# ==========================================

def get_all_departments():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            d.id,
            d.name AS department_name,
            d.description,
            s.id AS school_id,
            s.name AS school_name

        FROM departments d

        JOIN schools s
            ON d.school_id = s.id

        ORDER BY s.name, d.name
    """)

    departments = cursor.fetchall()

    connection.close()

    return departments


# ==========================================
# SEARCH EVERYTHING
# ==========================================

def search_database(keyword):

    connection = get_connection()
    cursor = connection.cursor()

    search_term = "%" + keyword + "%"


    # --------------------------------------
    # SEARCH COURSES
    # --------------------------------------

    cursor.execute("""
        SELECT
            'course' AS result_type,
            c.id,
            c.name AS title,
            c.level,
            c.department,
            c.school,
            c.duration,
            c.seats,
            c.eligibility,
            c.admission_mode,
            c.fees,
            d.name AS department_name,
            s.name AS school_name

        FROM courses c

        LEFT JOIN departments d
            ON c.department_id = d.id

        LEFT JOIN schools s
            ON d.school_id = s.id

        WHERE
            LOWER(c.name) LIKE LOWER(?)
            OR LOWER(c.department) LIKE LOWER(?)
            OR LOWER(c.school) LIKE LOWER(?)

    """, (
        search_term,
        search_term,
        search_term
    ))

    course_results = cursor.fetchall()


    # --------------------------------------
    # SEARCH UNIVERSITY INFORMATION
    # --------------------------------------

    cursor.execute("""
        SELECT
            'university_info' AS result_type,
            id,
            title,
            NULL,
            NULL,
            NULL,
            NULL,
            NULL,
            NULL,
            NULL,
            NULL,
            NULL,
            NULL

        FROM university_info

        WHERE
            LOWER(title) LIKE LOWER(?)
            OR LOWER(information) LIKE LOWER(?)

    """, (
        search_term,
        search_term
    ))

    info_results = cursor.fetchall()

    connection.close()

    return course_results, info_results


# ==========================================
# COUNT PROGRAMMES BY LEVEL
# ==========================================

def count_programmes_by_level(level):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM courses
        WHERE LOWER(level) = LOWER(?)
    """, (
        level,
    ))

    count = cursor.fetchone()[0]

    connection.close()

    return count


# ==========================================
# COUNT ALL PROGRAMMES
# ==========================================

def count_all_programmes():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM courses
    """)

    count = cursor.fetchone()[0]

    connection.close()

    return count


# ==========================================
# COUNT SCHOOLS
# ==========================================

def count_schools():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM schools
    """)

    count = cursor.fetchone()[0]

    connection.close()

    return count


# ==========================================
# COUNT DEPARTMENTS
# ==========================================

def count_departments():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM departments
    """)

    count = cursor.fetchone()[0]

    connection.close()

    return count


# ==========================================
# SMART COURSE SEARCH
# ==========================================

def smart_search_courses(keyword):

    connection = get_connection()
    cursor = connection.cursor()


    # ======================================
    # TEXT HELPERS
    # ======================================

    def normalize(text):

        if text is None:
            return ""

        text = str(text).lower()

        text = re.sub(
            r"[^a-z0-9\s]",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        ).strip()

        return text


    def compact(text):

        return re.sub(
            r"[^a-z0-9]",
            "",
            str(text).lower()
        )


    query = normalize(keyword)

    if not query:

        connection.close()
        return []


    # ======================================
    # STOP WORDS
    # ======================================

    stop_words = {
        "tell",
        "me",
        "about",
        "the",
        "a",
        "an",
        "what",
        "is",
        "are",
        "give",
        "show",
        "information",
        "detail",
        "details",
        "please",
        "can",
        "you",
        "could",
        "would",
        "i",
        "want",
        "know",
        "course",
        "courses",
        "program",
        "programs",
        "programme",
        "programmes",
        "university",
        "doon",
        "of",
        "in",
        "for",
        "on",
        "which",
        "do",
        "does",
        "available",
        "availability",
        "provide",
        "provided",
        "list",
        "all",
        "some",
        "any",
        "offer",
        "offers",
        "offered",
        "there",
        "thereare"
    }
    # ======================================
    # USEFUL QUERY WORDS
    # ======================================

    useful_words = [
        word
        for word in query.split()
        if word not in stop_words
        and len(word) >= 2
    ]

    # ======================================
    # DEGREE DEFINITIONS
    # ======================================

    degree_definitions = {

        "bsc": {
            "level": "UG",
            "aliases": [
                "bsc",
                "b.sc",
                "b sc",
                "bachelor of science",
                "bachelor science"
            ]
        },

        "btech": {
            "level": "UG",
            "aliases": [
                "btech",
                "b.tech",
                "b tech",
                "bachelor of technology",
                "bachelor technology"
            ]
        },

        "ba": {
            "level": "UG",
            "aliases": [
                "ba",
                "b.a",
                "b a",
                "bachelor of arts",
                "bachelor arts"
            ]
        },

        "bba": {
            "level": "UG",
            "aliases": [
                "bba",
                "b.b.a",
                "b b a",
                "bachelor of business administration"
            ]
        },

        "bcom": {
            "level": "UG",
            "aliases": [
                "bcom",
                "b.com",
                "b com",
                "bachelor of commerce"
            ]
        },

        "bdes": {
            "level": "UG",
            "aliases": [
                "bdes",
                "b.des",
                "b des",
                "bachelor of design"
            ]
        },

        "msc": {
            "level": "PG",
            "aliases": [
                "msc",
                "m.sc",
                "m sc",
                "master of science",
                "masters of science"
            ]
        },

        "mtech": {
            "level": "PG",
            "aliases": [
                "mtech",
                "m.tech",
                "m tech",
                "master of technology",
                "master technology"
            ]
        },

        "ma": {
            "level": "PG",
            "aliases": [
                "ma",
                "m.a",
                "m a",
                "master of arts",
                "master arts"
            ]
        },

        "mba": {
            "level": "PG",
            "aliases": [
                "mba",
                "master of business administration"
            ]
        },

        "mdes": {
            "level": "PG",
            "aliases": [
                "mdes",
                "m.des",
                "m des",
                "master of design"
            ]
        },

        "mlisc": {
            "level": "PG",
            "aliases": [
                "mlisc",
                "m lis",
                "master of library and information science"
            ]
        },

        "phd": {
            "level": "PhD",
            "aliases": [
                "phd",
                "ph.d",
                "ph d",
                "doctor of philosophy",
                "doctoral"
            ]
        }
    }


    # ======================================
    # DETECT DEGREE
    # ======================================

    requested_degree = None


    for degree_key, definition in degree_definitions.items():

        for alias in definition["aliases"]:

            alias_normalized = normalize(alias)

            # Short aliases need whole-word matching
            if len(alias_normalized) <= 4:

                pattern = (
                    r"\b"
                    + re.escape(alias_normalized)
                    + r"\b"
                )

                if re.search(
                    pattern,
                    query
                ):

                    requested_degree = degree_key
                    break

            else:

                if alias_normalized in query:

                    requested_degree = degree_key
                    break


        if requested_degree:
            break


    requested_level = None


    if requested_degree:

        requested_level = degree_definitions[
            requested_degree
        ]["level"]


    # ======================================
    # SUBJECT ALIASES
    # ======================================

    subject_aliases = {

        "computer science": [
            "computer science",
            "computer sciences",
            "computer science and engineering",
            "cse",
            "cs"
        ],

        "biological sciences": [
            "biological sciences",
            "biological science",
            "biology",
            "life sciences",
            "life science"
        ],

        "physics": [
            "physics"
        ],

        "chemistry": [
            "chemistry"
        ],

        "mathematics": [
            "mathematics",
            "maths",
            "math"
        ],

        "psychology": [
            "applied psychology",
            "psychology"
        ],

        "economics": [
            "economics"
        ],

        "english": [
            "english"
        ],

        "japanese": [
            "japanese"
        ],

        "german": [
            "german"
        ],

        "spanish": [
            "spanish"
        ],

        "french": [
            "french"
        ],

        "chinese": [
            "chinese"
        ],

        "geology": [
            "geology"
        ],

        "geography": [
            "geography"
        ],

        "management": [
            "management"
        ],

        "social work": [
            "social work"
        ],

        "anthropology": [
            "anthropology"
        ],

        "theatre": [
            "theatre",
            "theater"
        ],

        "environmental science": [
            "environmental science",
            "environmental sciences"
        ],

        "media communication": [
            "media and communication",
            "media communication"
        ],

        "design": [
            "design"
        ],

        "hindu studies": [
            "hindu studies",
            "hindu"
        ],

        "commerce": [
            "commerce",
            "bcom"
        ]
    }


    # ======================================
    # DETECT SUBJECT
    # ======================================

    requested_subject = None

    subject_candidates = []


    for subject_key, aliases in subject_aliases.items():

        for alias in aliases:

            alias_normalized = normalize(alias)

            if not alias_normalized:
                continue


            # IMPORTANT:
            # Short aliases like "cs" must be
            # matched as complete words.
            if len(alias_normalized) <= 3:

                pattern = (
                    r"\b"
                    + re.escape(alias_normalized)
                    + r"\b"
                )

                found = re.search(
                    pattern,
                    query
                )

            else:

                found = re.search(
                    r"\b"
                    + re.escape(alias_normalized)
                    + r"\b",
                    query
                )


            if found:

                subject_candidates.append(
                    (
                        len(alias_normalized),
                        subject_key
                    )
                )


    # Longest subject wins
    if subject_candidates:

        subject_candidates.sort(
            key=lambda item: item[0],
            reverse=True
        )

        requested_subject = (
            subject_candidates[0][1]
        )


    # ======================================
    # LOAD COURSES
    # ======================================

    cursor.execute("""
        SELECT
            c.*,
            d.name AS department_name,
            s.name AS school_name

        FROM courses c

        LEFT JOIN departments d
            ON c.department_id = d.id

        LEFT JOIN schools s
            ON d.school_id = s.id

        ORDER BY c.id
    """)

    all_courses = cursor.fetchall()


    # ======================================
    # SCORE COURSES
    # ======================================

    scored_courses = []


    for course in all_courses:

        course_name = str(
            course["name"] or ""
        )

        course_department = str(
            course["department"] or ""
        )

        course_school = str(
            course["school"] or ""
        )

        course_level = str(
            course["level"] or ""
        )

        department_name = str(
            course["department_name"] or ""
        )

        school_name = str(
            course["school_name"] or ""
        )


        normalized_name = normalize(
            course_name
        )

        normalized_department = normalize(
            course_department
        )

        normalized_school = normalize(
            course_school
        )

        normalized_level = normalize(
            course_level
        )

        normalized_department_name = normalize(
            department_name
        )

        normalized_school_name = normalize(
            school_name
        )


        score = 0


        # ==================================
        # DEGREE FILTER
        # ==================================

        if requested_degree:

            degree_info = degree_definitions[
                requested_degree
            ]

            degree_match = False


            for alias in degree_info["aliases"]:

                alias_normalized = normalize(
                    alias
                )

                if not alias_normalized:
                    continue


                # We use word-aware matching
                # for degree abbreviations.

                if len(alias_normalized) <= 4:

                    pattern = (
                        r"\b"
                        + re.escape(alias_normalized)
                        + r"\b"
                    )

                    if re.search(
                        pattern,
                        normalized_name
                    ):

                        degree_match = True
                        break

                    # Handles abbreviation formatting differences such as:
                    # BSc  <->  B.Sc.
                    # BTech <-> B.Tech
                    # MSc  <->  M.Sc.
                    # MBA  <->  M.B.A.
                    compact_alias = compact(
                        alias_normalized
                    )

                    compact_name = compact(
                        normalized_name
                    )

                    if (
                        compact_alias
                        and compact_alias in compact_name
                    ):

                        degree_match = True
                        break

                else:

                    if alias_normalized in normalized_name:

                        degree_match = True
                        break




            if not degree_match:

                # User explicitly mentioned
                # a degree, so exclude other degrees.
                continue


        # ==================================
        # LEVEL FILTER
        # ==================================

        if requested_level:

            if normalize(course_level) != normalize(
                requested_level
            ):

                continue


        # ==================================
        # SUBJECT FILTER
        # ==================================

        subject_match = False


        if requested_subject:

            aliases = subject_aliases[
                requested_subject
            ]


            for alias in aliases:

                alias_normalized = normalize(
                    alias
                )

                if not alias_normalized:
                    continue


                if len(alias_normalized) <= 3:

                    pattern = (
                        r"\b"
                        + re.escape(alias_normalized)
                        + r"\b"
                    )

                else:

                    pattern = (
                        r"\b"
                        + re.escape(alias_normalized)
                        + r"\b"
                    )


                # Course name
                if re.search(
                    pattern,
                    normalized_name
                ):

                    subject_match = True
                    score += 500
                    break


                # Department name
                if re.search(
                    pattern,
                    normalized_department_name
                ):

                    subject_match = True
                    score += 350
                    break


                # Department field
                if re.search(
                    pattern,
                    normalized_department
                ):

                    subject_match = True
                    score += 300
                    break


            # If a subject was explicitly
            # requested, unrelated subjects
            # are removed completely.

            if not subject_match:

                continue


        # ==================================
        # LEVEL BONUS
        # ==================================

        if requested_level:

            if normalize(course_level) == normalize(
                requested_level
            ):

                score += 200


        # ==================================
        # EXACT DEGREE + SUBJECT MATCH
        # ==================================

        if (
            requested_degree
            and requested_subject
        ):

            score += 300


        # ==================================
        # EXACT QUERY MATCH
        # ==================================

        reduced_words = [
            word
            for word in query.split()
            if word not in stop_words
        ]


        reduced_query = " ".join(
            reduced_words
        )


        normalized_reduced_query = normalize(
            reduced_query
        )


        if normalized_reduced_query:

            # Word-based exact query
            query_pattern = (
                r"\b"
                +
                r"\s+".join(
                    re.escape(word)
                    for word in normalized_reduced_query.split()
                )
                +
                r"\b"
            )


            if re.search(
                query_pattern,
                normalized_name
            ):

                score += 1000


            # Compact check handles
            # "BSc Computer Science"
            # against "B.Sc. Computer Science"

            if (
                compact(normalized_reduced_query)
                in compact(normalized_name)
            ):

                score += 800


        # ==================================
        # SUBJECT-SPECIFIC BONUSES
        # ==================================

        if requested_subject == "computer science":

            if (
                "computer science"
                in normalized_name
            ):

                score += 400


            if (
                "computer science"
                in normalized_department_name
            ):

                score += 200


        elif requested_subject == "biological sciences":

            if (
                "biological sciences"
                in normalized_name
                or
                "biological science"
                in normalized_name
            ):

                score += 400


        elif requested_subject == "psychology":

            if (
                "psychology"
                in normalized_name
            ):

                score += 300


        # ==================================
        # SAVE
        # ==================================

        if score > 0:

            scored_courses.append(
                (
                    score,
                    course
                )
            )


    # ======================================
    # BROAD SEARCH
    # ======================================

    if (
        not requested_degree
        and not requested_subject
    ):

        for course in all_courses:

            course_name = normalize(
                course["name"]
            )

            department = normalize(
                course["department"]
            )

            school = normalize(
                course["school"]
            )

            level = normalize(
                course["level"]
            )

            score = 0


            for word in useful_words:

                if word in course_name:

                    score += 30

                elif word in department:

                    score += 20

                elif word in school:

                    score += 10

                elif word in level:

                    score += 5


            if score > 0:

                scored_courses.append(
                    (
                        score,
                        course
                    )
                )


    # ======================================
    # SORT
    # ======================================

    scored_courses.sort(
        key=lambda item: item[0],
        reverse=True
    )


    # ======================================
    # REMOVE DUPLICATES
    # ======================================

    final_courses = []

    seen_ids = set()


    for score, course in scored_courses:

        course_id = course["id"]


        if course_id in seen_ids:
            continue


        seen_ids.add(course_id)

        final_courses.append(
            course
        )


        if len(final_courses) >= 10:
            break


    # ======================================
    # CLOSE CONNECTION
    # ======================================

    connection.close()

    return final_courses
# =========================================================
# NOTICE SYSTEM
# =========================================================

def create_notices_table():
    """
    Create the notices table if it does not already exist.
    Existing tables/data are not affected.
    """

    connection = get_connection()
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
    connection.close()


def get_latest_notices(limit=10):
    """
    Return the latest notices.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM notices
        ORDER BY
            CASE
                WHEN notice_date IS NULL OR notice_date = '' THEN 1
                ELSE 0
            END,
            notice_date DESC,
            id DESC
        LIMIT ?
    """, (limit,))

    notices = cursor.fetchall()
    connection.close()

    return notices


def get_notices_by_category(category, limit=10):
    """
    Return notices belonging to a specific category.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM notices
        WHERE LOWER(category) = LOWER(?)
        ORDER BY notice_date DESC, id DESC
        LIMIT ?
    """, (category, limit))

    notices = cursor.fetchall()
    connection.close()

    return notices


def search_notices(keyword, limit=10):
    """
    Search notices by title, content or category.
    """

    connection = get_connection()
    cursor = connection.cursor()

    search_term = f"%{keyword}%"

    cursor.execute("""
        SELECT *
        FROM notices
        WHERE
            LOWER(title) LIKE LOWER(?)
            OR LOWER(content) LIKE LOWER(?)
            OR LOWER(category) LIKE LOWER(?)
        ORDER BY notice_date DESC, id DESC
        LIMIT ?
    """, (
        search_term,
        search_term,
        search_term,
        limit
    ))

    notices = cursor.fetchall()
    connection.close()

    return notices

if __name__ == "__main__":
    create_notices_table()
    print("Notices table created successfully.")