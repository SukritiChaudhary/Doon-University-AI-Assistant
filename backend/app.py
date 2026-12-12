from flask import Flask, request, jsonify
from flask_cors import CORS

from database import (
    get_courses_by_level,
    get_certificate_by_subject,
    get_courses_by_school,
    get_courses_by_department,
    smart_search_courses,
    get_university_info,
    search_university_info,
    get_all_schools,
    get_all_departments,
    count_programmes_by_level,
    count_all_programmes,
    count_schools,
    count_departments,
    get_latest_notices,
    get_notices_by_category,
    search_notices
)


# =========================================================
# FLASK APP
# =========================================================

app = Flask(__name__)
CORS(app)


# =========================================================
# CONVERSATION MEMORY
# =========================================================

conversation_memory = {}


def get_client_key():
    ip_address = request.remote_addr or "unknown"
    user_agent = request.headers.get("User-Agent", "unknown")
    return f"{ip_address}|{user_agent}"


def get_context():

    key = get_client_key()

    if key not in conversation_memory:

        conversation_memory[key] = {
            "last_type": None,
            "last_course": None,
            "last_school": None,
            "last_department": None
        }

    return conversation_memory[key]


def set_last_type(value):
    get_context()["last_type"] = value


def set_last_course(course):
    get_context()["last_course"] = course


def set_last_school(school):
    get_context()["last_school"] = school


def set_last_department(department):
    get_context()["last_department"] = department


def get_last_type():
    return get_context()["last_type"]


def get_last_course():
    return get_context()["last_course"]


def get_last_school():
    return get_context()["last_school"]


def get_last_department():
    return get_context()["last_department"]


# =========================================================
# HOME
# =========================================================

@app.route("/")
def home():
    return "Doon University AI Chatbot Backend is running! 🤖"


# =========================================================
# SAFE DATABASE VALUE
# =========================================================

def safe_value(
    row,
    column,
    default="Not specified in the current 2026–27 programme information."
):

    try:

        value = row[column]

        if value is None:
            return default

        if str(value).strip() == "":
            return default

        return value

    except (KeyError, IndexError):

        return default


# =========================================================
# FORMAT COURSE DETAILS
# =========================================================

def format_course_details(course):

    name = safe_value(
        course,
        "name",
        "Programme name not available."
    )

    level = safe_value(
        course,
        "level",
        "Not specified."
    )

    department = safe_value(
        course,
        "department_name",
        safe_value(course, "department", "Not specified.")
    )

    school = safe_value(
        course,
        "school_name",
        safe_value(course, "school", "Not specified.")
    )

    duration = safe_value(course, "duration")
    seats = safe_value(course, "seats")
    eligibility = safe_value(course, "eligibility")
    admission_mode = safe_value(course, "admission_mode")
    fees = safe_value(course, "fees")

    return (
        "🎓 Programme Details\n\n"
        f"🎓 {name}\n\n"
        f"Level: {level}\n"
        f"Department: {department}\n"
        f"School: {school}\n"
        f"Duration: {duration}\n"
        f"Seats: {seats}\n"
        f"Eligibility: {eligibility}\n"
        f"Admission Mode: {admission_mode}\n"
        f"Fees: {fees}"
    )


# =========================================================
# FORMAT PROGRAMME LIST
# =========================================================

def format_programme_list(courses, heading):

    lines = []

    for index, course in enumerate(courses, start=1):

        name = safe_value(
            course,
            "name",
            "Unnamed programme"
        )

        lines.append(
            f"{index}. {name}"
        )

    return (
        f"{heading}\n\n"
        + "\n".join(lines)
    )


# =========================================================
# SCHOOL LIST
# =========================================================

def format_school_list():

    schools = get_all_schools()

    if not schools:

        return (
            "I couldn't find the school list "
            "in the database."
        )

    set_last_type("schools")

    return (
        "Doon University has the following schools:\n\n"
        +
        "\n".join(
            f"{index}. "
            f"{safe_value(school, 'name', 'Unnamed school')}"
            for index, school in enumerate(
                schools,
                start=1
            )
        )
    )


# =========================================================
# DEPARTMENT LIST
# =========================================================

def format_department_list():

    departments = get_all_departments()

    if not departments:

        return (
            "I couldn't find the department list "
            "in the database."
        )

    set_last_type("departments")

    return (
        "Doon University has the following departments:\n\n"
        +
        "\n".join(
            f"{index}. "
            f"{safe_value(department, 'department_name', 'Unnamed department')}"
            for index, department in enumerate(
                departments,
                start=1
            )
        )
    )


# =========================================================
# PROGRAMME ATTRIBUTE QUESTIONS
# =========================================================

def wants_fees(message):

    return (
        "fee" in message
        or "fees" in message
        or "tuition" in message
        or "cost" in message
        or "how much" in message
        or "price" in message
    )


def wants_eligibility(message):

    return (
        "eligibility" in message
        or "eligible" in message
        or "qualification" in message
        or "requirements" in message
        or "requirement" in message
    )


def wants_seats(message):

    return (
        "seats" in message
        or "seat" in message
        or "intake" in message
        or "how many students" in message
    )


def wants_duration(message):

    return (
        "duration" in message
        or "how long" in message
        or "course length" in message
    )


def wants_admission(message):

    return (
        "admission mode" in message
        or "admission process" in message
        or "how to get admission" in message
        or "how can i get admission" in message
        or "admission" in message
    )


# =========================================================
# UNIVERSITY ADMISSION
# =========================================================

def is_university_admission_question(message):

    admission_phrases = [

        "admission process",
        "admission procedure",
        "how to apply",
        "how can i apply",
        "apply for admission",
        "entrance test",
        "entrance exam",
        "admission test",
        "samarth",
        "samarth portal",
        "admission prospectus",
        "download prospectus",
        "where can i find the prospectus",
        "prospectus"

    ]

    return any(
        phrase in message
        for phrase in admission_phrases
    )


# =========================================================
# SCHOOL FOLLOW-UP
# =========================================================

def wants_school(message):

    return (
        "what is its school" in message
        or "which school is it in" in message
        or "which school does it belong to" in message
        or "what school is this programme under" in message
        or "what school is this program under" in message
    )


# =========================================================
# DEPARTMENT FOLLOW-UP
# =========================================================

def wants_department(message):

    return (
        "what is its department" in message
        or "which department is it in" in message
        or "which department does it belong to" in message
        or "what department is this programme under" in message
        or "what department is this program under" in message
    )


# =========================================================
# MORE ABOUT PREVIOUS PROGRAMME
# =========================================================

def wants_more_about_programme(message):

    text = message.strip().rstrip(".?!")

    return text in {
        "tell me more about it",
        "tell me more",
        "more about it",
        "more details about it",
        "details about it",
        "information about it"
    }


# =========================================================
# PURE FOLLOW-UP DETECTION
# =========================================================

def is_context_only_attribute_question(message):

    text = message.strip().rstrip(".?!")

    pure_context_phrases = {
        "fees of it",
        "fee of it",
        "fees for it",
        "fee for it",
        "what are its fees",
        "what is its fee",
        "what are the fees",
        "what is the fee",
        "eligibility of it",
        "what is its eligibility",
        "what are its eligibility requirements",
        "requirements of it",
        "seats of it",
        "how many seats does it have",
        "how many seats are there",
        "duration of it",
        "how long is it",
        "admission of it",
        "admission mode of it",
        "what is its admission mode"
    }

    if text in pure_context_phrases:
        return True

    short_attribute_questions = {
        "fee",
        "fees",
        "tuition",
        "cost",
        "price",
        "eligibility",
        "eligible",
        "qualification",
        "requirements",
        "requirement",
        "seats",
        "seat",
        "intake",
        "duration",
        "admission"
    }

    if text in short_attribute_questions:
        return True

    # Explicit references to "this/that course/programme/program"
    # are also context questions.

    context_references = [
        "of this",
        "of that",
        "for this",
        "for that",
        "this course",
        "that course",
        "this programme",
        "that programme",
        "this program",
        "that program"
    ]

    if any(
        reference in text
        for reference in context_references
    ):

        return (
            wants_fees(text)
            or wants_eligibility(text)
            or wants_seats(text)
            or wants_duration(text)
            or wants_admission(text)
        )

    return False

# =========================================================
# NOTICE DETECTION
# =========================================================

def is_latest_notice_request(message):

    phrases = [

        "latest notice",
        "latest notices",
        "recent notice",
        "recent notices",
        "new notice",
        "new notices",
        "current notice",
        "current notices",
        "show notices",
        "show notice",
        "list notices",
        "list notice",
        "notice list",
        "notices",
        "notice"

    ]

    return any(
        phrase in message
        for phrase in phrases
    )


# =========================================================
# NOTICE CATEGORY
# IMPORTANT:
# Only classify as notice when the user is actually
# asking for a notice.
# =========================================================

def get_notice_category(message):

    if not is_latest_notice_request(message):
        return None

    category_keywords = {

        "hostel": [
            "hostel",
            "hostels"
        ],

        "scholarship": [
            "scholarship",
            "scholarships",
            "nsp"
        ],

        "admission": [
            "admission",
            "admissions",
            "entrance"
        ],

        "academic": [
            "academic",
            "semester",
            "registration",
            "fee payment",
            "degree certificate"
        ],

        "certificate course": [
            "certificate course",
            "certificate courses",
            "foreign language",
            "foreign languages"
        ],

        "recruitment": [
            "recruitment",
            "job",
            "jobs",
            "project assistant",
            "vacancy",
            "vacancies"
        ],

        "student affairs": [
            "nss",
            "student affairs"
        ],

        "conference": [
            "conference",
            "call for papers"
        ]
    }

    for category, keywords in category_keywords.items():

        if any(
            keyword in message
            for keyword in keywords
        ):

            return category

    return None


# =========================================================
# FORMAT NOTICE LIST
# =========================================================

def format_notice_list(notices, heading):

    if not notices:

        return (
            "I couldn't find any notices "
            "matching your request."
        )

    lines = []

    for index, notice in enumerate(
        notices,
        start=1
    ):

        title = safe_value(
            notice,
            "title",
            "Untitled notice"
        )

        category = safe_value(
            notice,
            "category",
            "General"
        )

        notice_date = safe_value(
            notice,
            "notice_date",
            ""
        )

        source_url = safe_value(
            notice,
            "source_url",
            ""
        )

        item = (
            f"{index}. {title}\n"
            f"   Category: {category}"
        )

        if notice_date:

            item += (
                f"\n   Date: {notice_date}"
            )

        if source_url:

            item += (
                f"\n   Official source: {source_url}"
            )

        lines.append(item)

    return (
        f"{heading}\n\n"
        +
        "\n\n".join(lines)
    )


# =========================================================
# SPECIFIC PROGRAMME QUESTION
# =========================================================

def is_specific_programme_question(message):

    phrases = [

        "tell me about",
        "details about",
        "detail about",
        "information about",
        "give me details",
        "give me information",
        "what is",
        "what are the details",
        "tell me regarding",
        "information on",
        "details on"

    ]

    return any(
        phrase in message
        for phrase in phrases
    )
# =========================================================
# RELEVANT QUESTION CHECK
# Prevents random words like:
# "by", "xyz", "asdf", etc.
# from triggering database search.
# =========================================================

def is_relevant_university_question(message):

    relevant_words = [

        # Programme / course
        "program",
        "programme",
        "course",
        "courses",
        "bsc",
        "b.tech",
        "btech",
        "bba",
        "ba",
        "bcom",
        "bdes",
        "msc",
        "mtech",
        "m.tech",
        "ma",
        "mba",
        "mdes",
        "phd",
        "ph.d",
        "certificate",

        # Subjects
        "computer",
        "biology",
        "biological",
        "physics",
        "chemistry",
        "mathematics",
        "maths",
        "psychology",
        "economics",
        "english",
        "japanese",
        "german",
        "spanish",
        "french",
        "chinese",
        "geology",
        "geography",
        "management",
        "design",
        "social work",
        "anthropology",
        "theatre",

        # Programme attributes
        "fee",
        "fees",
        "tuition",
        "cost",
        "price",
        "eligibility",
        "eligible",
        "qualification",
        "requirement",
        "requirements",
        "seat",
        "seats",
        "intake",
        "duration",
        "admission",

        # University information
        "university",
        "doon",
        "school",
        "schools",
        "department",
        "departments",
        "library",
        "hostel",
        "hostels",
        "campus",
        "facility",
        "facilities",
        "sports",
        "location",
        "address",
        "phone",
        "contact",
        "email",
        "website",
        "vision",
        "mission",
        "established",
        "founded",
        "recognition",
        "ugc",

        # Notices
        "notice",
        "notices",
        "latest",
        "recent",
        "scholarship",
        "scholarships",
        "recruitment",
        "vacancy",
        "vacancies",

        # General university questions
        "information",
        "details",
        "about",
        "admission process",
        "how to apply",
        "prospectus"
    ]

    return any(
        word in message
        for word in relevant_words
    )

# =========================================================
# NAME THEM
# =========================================================

def is_name_them_question(message):

    return (
        message in {
            "name them",
            "name all",
            "list them",
            "show them",
            "what are they",
            "which are they",
            "name these",
            "list these"
        }
        or "name them all" in message
        or "list them all" in message
        or "show them all" in message
    )


# =========================================================
# UG LIST
# =========================================================

def is_ug_list_request(message):

    text = message.lower().strip()

    text = text.replace(
        "programmes",
        "program"
    )

    text = text.replace(
        "programme",
        "program"
    )

    text = text.replace(
        "programs",
        "program"
    )

    simple_forms = {

        "ug",
        "ug program",
        "ug course",
        "ug courses",
        "undergraduate",
        "undergraduate program",
        "undergraduate course",
        "undergraduate courses",
        "under graduate",
        "under graduate program",
        "under graduate course"

    }

    if text in simple_forms:
        return True

    return (
        "ug program" in text
        or "all ug program" in text
        or "list of ug program" in text
        or "list ug program" in text
        or "show all ug program" in text
        or "show ug program" in text
        or "tell me all ug program" in text
        or "what ug program" in text
        or "which ug program" in text
        or (
            (
                "undergraduate" in text
                or "under graduate" in text
            )
            and
            (
                "program" in text
                or "course" in text
                or "list" in text
                or "offered" in text
                or "all" in text
            )
        )
    )


# =========================================================
# PG LIST
# =========================================================

def is_pg_list_request(message):

    text = message.lower().strip()

    text = text.replace(
        "programmes",
        "program"
    )

    text = text.replace(
        "programme",
        "program"
    )

    text = text.replace(
        "programs",
        "program"
    )

    simple_forms = {

        "pg",
        "pg program",
        "pg course",
        "pg courses",
        "postgraduate",
        "postgraduate program",
        "postgraduate course",
        "postgraduate courses",
        "post graduate",
        "post graduate program",
        "post graduate course"

    }

    if text in simple_forms:
        return True

    return (
        "pg program" in text
        or "all pg program" in text
        or "list of pg program" in text
        or "list pg program" in text
        or "show all pg program" in text
        or "show pg program" in text
        or "tell me all pg program" in text
        or "what pg program" in text
        or "which pg program" in text
        or (
            (
                "postgraduate" in text
                or "post graduate" in text
            )
            and
            (
                "program" in text
                or "course" in text
                or "list" in text
                or "offered" in text
                or "all" in text
            )
        )
    )


# =========================================================
# PHD LIST
# =========================================================

def is_phd_list_request(message):

    text = message.lower().strip()

    text = text.replace(
        "programmes",
        "program"
    )

    text = text.replace(
        "programme",
        "program"
    )

    text = text.replace(
        "programs",
        "program"
    )

    simple_forms = {

        "phd",
        "ph.d",
        "ph d",
        "phd program",
        "phd course",
        "phd courses",
        "doctoral",
        "doctoral program",
        "doctoral course",
        "doctoral courses"

    }

    if text in simple_forms:
        return True

    return (
        "phd program" in text
        or "all phd program" in text
        or "list of phd program" in text
        or "list phd program" in text
        or "show all phd program" in text
        or "show phd program" in text
        or "tell me all phd program" in text
        or "what phd program" in text
        or "which phd program" in text
        or (
            "doctoral" in text
            and
            (
                "program" in text
                or "course" in text
                or "list" in text
                or "offered" in text
                or "all" in text
            )
        )
    )


# =========================================================
# CERTIFICATE LIST
# =========================================================

def is_certificate_list_request(message):

    text = message.lower().strip()

    text = text.replace(
        "programmes",
        "program"
    )

    text = text.replace(
        "programme",
        "program"
    )

    text = text.replace(
        "programs",
        "program"
    )

    simple_forms = {

        "certificate",
        "certificates",
        "certificate program",
        "certificate course",
        "certificate courses"

    }

    if text in simple_forms:
        return True

    return (
        "certificate program" in text
        or "all certificate program" in text
        or "list of certificate" in text
        or "list certificate" in text
        or "what certificate program" in text
        or "which certificate program" in text
        or "show all certificate program" in text
        or "tell me all certificate program" in text
        or "all certificate course" in text
        or "list of certificate course" in text
    )


# =========================================================
# SCHOOL NAMING
# =========================================================

def is_school_naming_request(message):

    return (
        "name school" in message
        or "name the schools" in message
        or "name all schools" in message
        or "list schools" in message
        or "list of schools" in message
        or "show schools" in message
        or "what schools" in message
        or "what are the schools" in message
    )


# =========================================================
# DEPARTMENT NAMING
# =========================================================

def is_department_naming_request(message):

    return (
        "name department" in message
        or "name the departments" in message
        or "name all departments" in message
        or "list departments" in message
        or "list of departments" in message
        or "show departments" in message
        or "what departments" in message
        or "what are the departments" in message
    )


# =========================================================
# CERTIFICATE SEARCH
# =========================================================

def find_specific_certificate(message):

    message_lower = message.lower()

    if (
        "certificate" not in message_lower
        and
        "certificates" not in message_lower
    ):

        return None

    subject_words = [

        "japanese",
        "chinese",
        "german",
        "spanish",
        "french",
        "sanskrit",
        "garhwali",
        "kumauni",
        "jaunsari"

    ]

    for subject in subject_words:

        if subject in message_lower:

            return get_certificate_by_subject(
                subject
            )

    return None


# =========================================================
# UNIVERSITY INFORMATION
# =========================================================

def find_specific_university_info(message):

    message_lower = message.lower()

    information = get_university_info()

    if not information:
        return None

    keyword_groups = [

        (
            [
                "library",
                "central library",
                "books",
                "book bank",
                "periodical",
                "reference section"
            ],
            ["Library"]
        ),

        (
            [
                "hostel",
                "hostels",
                "accommodation",
                "boys hostel",
                "girls hostel"
            ],
            ["Hostels"]
        ),

        (
            [
                "sports",
                "games",
                "extracurricular",
                "extra curricular",
                "cultural activities",
                "literary activities"
            ],
            ["Sports"]
        ),

        (
            [
                "facilities",
                "facility",
                "campus facilities",
                "university facilities"
            ],
            ["Facilities"]
        ),

        (
            [
                "campus",
                "infrastructure",
                "residential university",
                "scenic campus"
            ],
            ["Campus"]
        ),

        (
            [
                "admission process",
                "admission procedure",
                "how to apply",
                "how can i apply",
                "apply for admission",
                "admissions"
            ],
            ["Admissions"]
        ),

        (
            ["vision"],
            ["Vision"]
        ),

        (
            ["mission"],
            ["Mission"]
        ),

        (
            [
                "established",
                "establishment",
                "founded",
                "when was doon university established"
            ],
            ["Establishment"]
        ),

        (
            [
                "ugc",
                "recognition",
                "recognized",
                "recognised"
            ],
            ["Recognition"]
        ),

        (
            [
                "university type",
                "what type of university",
                "type of university",
                "state university",
                "government university"
            ],
            ["University Type"]
        ),

        (
            [
                "location",
                "where is doon university",
                "where is the university",
                "located"
            ],
            ["Location"]
        ),

        (
            [
                "address",
                "official address"
            ],
            ["Address"]
        ),

        (
            [
                "phone",
                "phone number",
                "contact number",
                "contact",
                "telephone"
            ],
            ["Phone"]
        ),

        (
            [
                "email",
                "email address",
                "official email"
            ],
            ["Email"]
        ),

        (
            [
                "website",
                "official website",
                "web site"
            ],
            ["Website"]
        )
    ]

    for keywords, categories in keyword_groups:

        if any(
            keyword in message_lower
            for keyword in keywords
        ):

            for info in information:

                category = str(
                    safe_value(
                        info,
                        "category",
                        ""
                    )
                )

                if category in categories:

                    return info

    return None


# =========================================================
# FIND EXACT SCHOOL
# THIS FIXES:
# "tell me about school of technology"
# =========================================================

def find_exact_school(message):

    message_lower = message.lower()

    schools = get_all_schools()

    if not schools:
        return None

    best_match = None
    best_length = 0

    for school in schools:

        school_name = str(
            safe_value(
                school,
                "name",
                ""
            )
        ).strip()

        if not school_name:
            continue

        school_lower = school_name.lower()

        if school_lower in message_lower:

            if len(school_lower) > best_length:

                best_match = school
                best_length = len(school_lower)

    return best_match


# =========================================================
# SCHOOL QUESTION
# =========================================================

def is_school_information_question(message):

    school = find_exact_school(message)

    if not school:
        return False

    information_words = [

        "about",
        "information",
        "details",
        "detail",
        "tell",
        "what is",
        "which",
        "school",
        "best",
        "technology",
        "program",
        "programme",
        "course",
        "under"

    ]

    return any(
        word in message
        for word in information_words
    )


# =========================================================
# FORMAT SCHOOL INFORMATION
# =========================================================

def format_school_information(school):

    school_name = safe_value(
        school,
        "name",
        "School name not available."
    )

    description = safe_value(
        school,
        "description",
        ""
    )

    courses = get_courses_by_school(
        school_name
    )

    set_last_school(school)
    set_last_type("school")

    response = (
        f"🏫 {school_name}"
    )

    if description:

        response += (
            f"\n\n{description}"
        )

    if courses:

        response += (
            "\n\n🎓 Programmes under this school:\n\n"
            +
            "\n".join(
                f"{index}. "
                f"{safe_value(course, 'name', 'Unnamed programme')}"
                for index, course
                in enumerate(
                    courses,
                    start=1
                )
            )
        )

    return response


# =========================================================
# SCHOOL PROGRAMME LIST
# =========================================================

def is_school_programme_list_request(message):

    return (
        "program" in message
        or "programme" in message
        or "course" in message
        or "list" in message
    )


# =========================================================
# CHAT ROUTE
# =========================================================

@app.route(
    "/chat",
    methods=["POST"]
)
def chat():

    data = request.get_json(
        silent=True
    )

    if not data:

        return jsonify({
            "reply":
            "Please send a message."
        })

    original_message = data.get(
        "message",
        ""
    )

    if not isinstance(
        original_message,
        str
    ):

        return jsonify({
            "reply":
            "Please send a valid message."
        })

    user_message = (
        original_message
        .strip()
        .lower()
    )

    if not user_message:

        return jsonify({
            "reply":
            "Please enter a question."
        })


    # =====================================================
    # GREETINGS
    # =====================================================

    greetings = {

        "hi",
        "hii",
        "hiii",
        "hello",
        "helo",
        "hey",
        "hlo",
        "namaste",
        "good morning",
        "good afternoon",
        "good evening"

    }

    if user_message in greetings:

        return jsonify({
            "reply": (
                "Hello! 👋\n\n"
                "I am the Doon University AI Assistant. "
                "You can ask me about programmes, schools, "
                "departments, admissions and university information."
            )
        })


    # =====================================================
    # NAME THEM / CONTEXT
    # =====================================================

    if is_name_them_question(
        user_message
    ):

        last_type = get_last_type()

        if last_type == "schools":

            return jsonify({
                "reply":
                format_school_list()
            })

        if last_type == "departments":

            return jsonify({
                "reply":
                format_department_list()
            })

        if last_type == "UG":

            courses = get_courses_by_level(
                "UG"
            )

            set_last_type("UG")

            return jsonify({
                "reply":
                format_programme_list(
                    courses,
                    "Doon University offers the following undergraduate programmes:"
                )
            })

        if last_type == "PG":

            courses = get_courses_by_level(
                "PG"
            )

            set_last_type("PG")

            return jsonify({
                "reply":
                format_programme_list(
                    courses,
                    "Doon University offers the following postgraduate programmes:"
                )
            })

        if last_type == "PhD":

            courses = get_courses_by_level(
                "PhD"
            )

            set_last_type("PhD")

            return jsonify({
                "reply":
                format_programme_list(
                    courses,
                    "Doon University offers the following PhD programmes:"
                )
            })

        if last_type == "Certificate":

            courses = get_courses_by_level(
                "Certificate"
            )

            set_last_type("Certificate")

            return jsonify({
                "reply":
                format_programme_list(
                    courses,
                    "Doon University offers the following certificate programmes:"
                )
            })

        last_course = get_last_course()

        if last_course:

            return jsonify({
                "reply":
                format_course_details(
                    last_course
                )
            })


    # =====================================================
    # EXACT SCHOOL DETECTION
    #
    # MUST COME BEFORE SMART COURSE SEARCH
    # =====================================================

    exact_school = find_exact_school(
        user_message
    )

    if exact_school:

        # If user asks for programmes/courses
        # under the school

        if is_school_programme_list_request(
            user_message
        ):

            school_name = safe_value(
                exact_school,
                "name",
                ""
            )

            courses = get_courses_by_school(
                school_name
            )

            set_last_school(
                exact_school
            )

            set_last_type(
                "school_courses"
            )

            if courses:

                return jsonify({
                    "reply":
                    format_programme_list(
                        courses,
                        f"Programmes under {school_name}:"
                    )
                })

        # Otherwise provide school information

        if is_school_information_question(
            user_message
        ):

            return jsonify({
                "reply":
                format_school_information(
                    exact_school
                )
            })


    # =====================================================
    # UNIVERSITY ADMISSION QUESTIONS
    # =====================================================

    if is_university_admission_question(
        user_message
    ):

        information = get_university_info()

        for info in information:

            if (
                safe_value(
                    info,
                    "category",
                    ""
                )
                ==
                "Admissions"
            ):

                title = safe_value(
                    info,
                    "title",
                    ""
                )

                text = safe_value(
                    info,
                    "information",
                    ""
                )

                if title and text:

                    return jsonify({
                        "reply":
                        f"{title}\n\n{text}"
                    })

                if text:

                    return jsonify({
                        "reply":
                        text
                    })


    # =====================================================
    # UNIVERSITY FACILITIES / HOSTEL
    #
    # IMPORTANT:
    # THIS COMES BEFORE NOTICE DETECTION
    # =====================================================

    specific_university_info = (
        find_specific_university_info(
            user_message
        )
    )

    if specific_university_info:

        title = safe_value(
            specific_university_info,
            "title",
            ""
        )

        information = safe_value(
            specific_university_info,
            "information",
            ""
        )

        if information:

            if title:

                return jsonify({
                    "reply":
                    f"{title}\n\n{information}"
                })

            return jsonify({
                "reply":
                information
            })


    # =====================================================
    # NOTICE QUESTIONS
    # =====================================================

    notice_category = get_notice_category(
        user_message
    )

    if notice_category:

        notices = get_notices_by_category(
            notice_category,
            limit=10
        )

        if notices:

            return jsonify({
                "reply":
                format_notice_list(
                    notices,
                    f"📢 {notice_category.title()} Notices"
                )
            })


    if is_latest_notice_request(
        user_message
    ):

        notices = get_latest_notices(
            limit=10
        )

        if notices:

            return jsonify({
                "reply":
                format_notice_list(
                    notices,
                    "📢 Latest Doon University Notices"
                )
            })

        return jsonify({
            "reply":
            "I couldn't find any notices in the database right now."
        })


    # =====================================================
    # PREVIOUS COURSE CONTEXT
    # =====================================================

    last_course = get_last_course()


    # =====================================================
    # SCHOOL FOLLOW-UP
    # =====================================================

    if wants_school(
        user_message
    ):

        if last_course:

            return jsonify({
                "reply":
                f"School: "
                f"{safe_value(last_course, 'school_name', safe_value(last_course, 'school'))}"
            })

        return jsonify({
            "reply":
            "Sorry, I don't have that information yet. "
            "Please try asking about Doon University programmes, "
            "schools, departments, admissions or university information."
        })


    # =====================================================
    # DEPARTMENT FOLLOW-UP
    # =====================================================

    if wants_department(
        user_message
    ):

        if last_course:

            return jsonify({
                "reply":
                f"Department: "
                f"{safe_value(last_course, 'department_name', safe_value(last_course, 'department'))}"
            })

        return jsonify({
            "reply":
            "Sorry, I don't have that information yet. "
            "Please try asking about Doon University programmes, "
            "schools, departments, admissions or university information."
        })


    # =====================================================
    # IMPORTANT CONTEXT FOLLOW-UP FIX
    #
    # "Fees of it?"
    # "Eligibility of it?"
    # "Seats of it?"
    # etc.
    #
    # We DO NOT run smart_search_courses()
    # for pure context questions.
    # =====================================================

    if (
        last_course
        and
        is_context_only_attribute_question(
            user_message
        )
    ):

        if wants_fees(
            user_message
        ):

            return jsonify({
                "reply":
                f"Programme: "
                f"{safe_value(last_course, 'name')}"
                f"\n\nFees: "
                f"{safe_value(last_course, 'fees')}"
            })

        if wants_eligibility(
            user_message
        ):

            return jsonify({
                "reply":
                f"Programme: "
                f"{safe_value(last_course, 'name')}"
                f"\n\nEligibility: "
                f"{safe_value(last_course, 'eligibility')}"
            })

        if wants_seats(
            user_message
        ):

            return jsonify({
                "reply":
                f"Programme: "
                f"{safe_value(last_course, 'name')}"
                f"\n\nSeats: "
                f"{safe_value(last_course, 'seats')}"
            })

        if wants_duration(
            user_message
        ):

            return jsonify({
                "reply":
                f"Programme: "
                f"{safe_value(last_course, 'name')}"
                f"\n\nDuration: "
                f"{safe_value(last_course, 'duration')}"
            })

        if wants_admission(
            user_message
        ):

            return jsonify({
                "reply":
                f"Programme: "
                f"{safe_value(last_course, 'name')}"
                f"\n\nAdmission Mode: "
                f"{safe_value(last_course, 'admission_mode')}"
            })


    # =====================================================
    # MORE ABOUT PREVIOUS PROGRAMME
    # =====================================================

    if (
        last_course
        and
        wants_more_about_programme(
            user_message
        )
    ):

        return jsonify({
            "reply":
            format_course_details(
                last_course
            )
        })


    # =====================================================
    # COUNT QUESTIONS
    # =====================================================

    if (
        "how many" in user_message
        or "number of" in user_message
        or "count of" in user_message
    ):

        if "school" in user_message:

            count = count_schools()

            set_last_type(
                "schools"
            )

            return jsonify({
                "reply":
                f"Doon University currently has "
                f"{count} schools."
            })

        if "department" in user_message:

            count = count_departments()

            set_last_type(
                "departments"
            )

            return jsonify({
                "reply":
                f"Doon University currently has "
                f"{count} departments."
            })

        if (
            "ug" in user_message
            or
            "undergraduate" in user_message
            or
            "under graduate" in user_message
        ):

            count = count_programmes_by_level(
                "UG"
            )

            set_last_type(
                "UG"
            )

            return jsonify({
                "reply":
                f"Doon University currently has "
                f"{count} undergraduate (UG) programmes."
            })

        if (
            "pg" in user_message
            or
            "postgraduate" in user_message
            or
            "post graduate" in user_message
        ):

            count = count_programmes_by_level(
                "PG"
            )

            set_last_type(
                "PG"
            )

            return jsonify({
                "reply":
                f"Doon University currently has "
                f"{count} postgraduate (PG) programmes."
            })

        if (
            "phd" in user_message
            or
            "ph.d" in user_message
            or
            "ph d" in user_message
            or
            "doctoral" in user_message
        ):

            count = count_programmes_by_level(
                "PhD"
            )

            set_last_type(
                "PhD"
            )

            return jsonify({
                "reply":
                f"Doon University currently has "
                f"{count} PhD programmes."
            })

        if "certificate" in user_message:

            count = count_programmes_by_level(
                "Certificate"
            )

            set_last_type(
                "Certificate"
            )

            return jsonify({
                "reply":
                f"Doon University currently has "
                f"{count} certificate programmes."
            })

        if (
            "programme" in user_message
            or
            "program" in user_message
            or
            "course" in user_message
        ):

            count = count_all_programmes()

            return jsonify({
                "reply":
                f"Doon University currently has "
                f"{count} programmes in the database."
            })


    # =====================================================
    # SIMPLE SCHOOL / DEPARTMENT
    # =====================================================

    if user_message in {
        "school",
        "schools"
    }:

        return jsonify({
            "reply":
            format_school_list()
        })


    if user_message in {
        "department",
        "departments"
    }:

        return jsonify({
            "reply":
            format_department_list()
        })


    # =====================================================
    # SCHOOL NAMING
    # =====================================================

    if is_school_naming_request(
        user_message
    ):

        return jsonify({
            "reply":
            format_school_list()
        })


    # =====================================================
    # DEPARTMENT NAMING
    # =====================================================

    if is_department_naming_request(
        user_message
    ):

        return jsonify({
            "reply":
            format_department_list()
        })


    # =====================================================
    # GENERIC UG LIST
    # =====================================================

    if is_ug_list_request(
        user_message
    ):

        courses = get_courses_by_level(
            "UG"
        )

        set_last_type(
            "UG"
        )

        if courses:

            return jsonify({
                "reply":
                format_programme_list(
                    courses,
                    "Doon University offers the following undergraduate programmes:"
                )
            })


    # =====================================================
    # GENERIC PG LIST
    # =====================================================

    if is_pg_list_request(
        user_message
    ):

        courses = get_courses_by_level(
            "PG"
        )

        set_last_type(
            "PG"
        )

        if courses:

            return jsonify({
                "reply":
                format_programme_list(
                    courses,
                    "Doon University offers the following postgraduate programmes:"
                )
            })


    # =====================================================
    # GENERIC PHD LIST
    # =====================================================

    if is_phd_list_request(
        user_message
    ):

        courses = get_courses_by_level(
            "PhD"
        )

        set_last_type(
            "PhD"
        )

        if courses:

            return jsonify({
                "reply":
                format_programme_list(
                    courses,
                    "Doon University offers the following PhD programmes:"
                )
            })


    # =====================================================
    # SPECIFIC CERTIFICATE PROGRAMME
    # =====================================================

    specific_certificate = (
        find_specific_certificate(
            user_message
        )
    )

    if specific_certificate:

        set_last_course(
            specific_certificate
        )

        set_last_type(
            "Certificate"
        )

        return jsonify({
            "reply":
            format_course_details(
                specific_certificate
            )
        })


    # =====================================================
    # GENERIC CERTIFICATE LIST
    # =====================================================

    if is_certificate_list_request(
        user_message
    ):

        courses = get_courses_by_level(
            "Certificate"
        )

        set_last_type(
            "Certificate"
        )

        if courses:

            return jsonify({
                "reply":
                format_programme_list(
                    courses,
                    "Doon University offers the following certificate programmes:"
                )
            })


    # =====================================================
    # SCHOOL-SPECIFIC PROGRAMMES
    # =====================================================

    if "school of" in user_message:

        schools = get_all_schools()

        for school in schools:

            school_name = str(
                safe_value(
                    school,
                    "name",
                    ""
                )
            )

            if (
                school_name
                and
                school_name.lower()
                in user_message
                and
                (
                    "program" in user_message
                    or
                    "programme" in user_message
                    or
                    "course" in user_message
                    or
                    "list" in user_message
                )
            ):

                courses = get_courses_by_school(
                    school_name
                )

                set_last_type(
                    "school_courses"
                )

                set_last_school(
                    school
                )

                if courses:

                    return jsonify({
                        "reply":
                        format_programme_list(
                            courses,
                            f"Programmes under {school_name}:"
                        )
                    })


    # =====================================================
    # DEPARTMENT-SPECIFIC PROGRAMMES
    # =====================================================

    departments = get_all_departments()

    for department in departments:

        department_name = str(
            safe_value(
                department,
                "department_name",
                ""
            )
        )

        if (
            department_name
            and
            department_name.lower()
            in user_message
            and
            (
                "program" in user_message
                or
                "programme" in user_message
                or
                "course" in user_message
                or
                "list" in user_message
            )
        ):

            courses = get_courses_by_department(
                department_name
            )

            set_last_type(
                "department_courses"
            )

            set_last_department(
                department
            )

            if courses:

                return jsonify({
                    "reply":
                    format_programme_list(
                        courses,
                        f"Programmes under {department_name}:"
                    )
                })


    # =====================================================
    # SMART PROGRAMME SEARCH
    # =====================================================

    if is_relevant_university_question(user_message):
        smart_results = smart_search_courses(original_message)
    else:
        smart_results = []
    
    if smart_results:   

        best_course = smart_results[0]

        set_last_course(
            best_course
        )

        set_last_type(
            "course"
        )

        if wants_fees(
            user_message
        ):

            return jsonify({
                "reply":
                f"🎓 {safe_value(best_course, 'name')}"
                f"\n\nFees: "
                f"{safe_value(best_course, 'fees')}"
            })

        if wants_eligibility(
            user_message
        ):

            return jsonify({
                "reply":
                f"🎓 {safe_value(best_course, 'name')}"
                f"\n\nEligibility: "
                f"{safe_value(best_course, 'eligibility')}"
            })

        if wants_seats(
            user_message
        ):

            return jsonify({
                "reply":
                f"🎓 {safe_value(best_course, 'name')}"
                f"\n\nSeats: "
                f"{safe_value(best_course, 'seats')}"
            })

        if wants_duration(
            user_message
        ):

            return jsonify({
                "reply":
                f"🎓 {safe_value(best_course, 'name')}"
                f"\n\nDuration: "
                f"{safe_value(best_course, 'duration')}"
            })

        if wants_admission(
            user_message
        ):

            return jsonify({
                "reply":
                f"🎓 {safe_value(best_course, 'name')}"
                f"\n\nAdmission Mode: "
                f"{safe_value(best_course, 'admission_mode')}"
            })

        if (
            len(smart_results) == 1
            or
            is_specific_programme_question(
                user_message
            )
        ):

            return jsonify({
                "reply":
                format_course_details(
                    best_course
                )
            })

        return jsonify({
            "reply":
            format_programme_list(
                smart_results[:5],
                "I found these matching programmes:"
            )
        })


    # =====================================================
    # DISCOUNT / SCHOLARSHIP
    # =====================================================

    discount_words = [

        "discount",
        "discounts",
        "concession",
        "concessions",
        "fee waiver",
        "fee waivers",
        "scholarship",
        "scholarships"

    ]

    if any(
        word in user_message
        for word in discount_words
    ):

        return jsonify({
            "reply":
            "I don't currently have an official "
            "discount, fee-concession or scholarship "
            "rule stored in the chatbot database for "
            "this programme. I don't want to guess and "
            "give you incorrect information."
        })


    # =====================================================
    # UNIVERSITY INFORMATION SEARCH
    # =====================================================

    university_info = search_university_info(
        original_message
    )

    if university_info:

        info = university_info[0]

        information = safe_value(
            info,
            "information",
            ""
        )

        if information:

            return jsonify({
                "reply":
                information
            })


    # =====================================================
    # GENERAL UNIVERSITY INFORMATION
    # =====================================================

    university_phrases = [

        "university information",
        "university info",
        "university details",
        "university detail",
        "about university",
        "about the university",
        "tell me about the university",
        "tell me about university",
        "about doon university",
        "about doon",
        "tell me about doon university",
        "tell me about doon",
        "what is doon university",
        "doon university information",
        "doon university info",
        "doon university details",
        "doon university detail",
        "information about doon university",
        "information about the university",
        "details about doon university",
        "details about the university"

    ]

    if any(
        phrase in user_message
        for phrase in university_phrases
    ):

        information = get_university_info()

        if information:

            response_parts = []

            for info in information:

                title = safe_value(
                    info,
                    "title",
                    ""
                )

                text = safe_value(
                    info,
                    "information",
                    ""
                )

                if title and text:

                    response_parts.append(
                        f"{title}\n{text}"
                    )

                elif text:

                    response_parts.append(
                        text
                    )

            if response_parts:

                return jsonify({
                    "reply":
                    "\n\n".join(
                        response_parts
                    )
                })

        return jsonify({
            "reply":
            "I couldn't find university information "
            "in the database right now."
        })


    # =====================================================
    # FALLBACK
    # =====================================================

    return jsonify({
        "reply":
        "Sorry, I don't have that information yet. "
        "Please try asking about Doon University programmes, "
        "schools, departments, admissions or university information."
    })


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )