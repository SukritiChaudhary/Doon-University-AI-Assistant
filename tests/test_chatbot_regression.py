"""Phase 1 regression tests for the existing Doon University chatbot.

These tests intentionally exercise the running Flask routes without changing
production code.  Direct SQLite checks use a read-only connection, and the
database SHA-256 digest is checked before and after the suite.
"""

from __future__ import annotations

import hashlib
import sqlite3
import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
BACKEND_DIR = PROJECT_ROOT / "backend"
DATABASE_PATH = PROJECT_ROOT / "database" / "university.db"

# app.py imports database.py as a top-level module when run from backend/.
sys.path.insert(0, str(BACKEND_DIR))

import app as chatbot_app  # noqa: E402


def database_digest() -> str:
    """Return a digest used to prove this suite did not change the database."""
    return hashlib.sha256(DATABASE_PATH.read_bytes()).hexdigest()


def read_only_connection() -> sqlite3.Connection:
    return sqlite3.connect(f"file:{DATABASE_PATH.as_posix()}?mode=ro", uri=True)


class ChatbotRegressionTests(unittest.TestCase):
    """Characterization tests for the existing /chat endpoint."""

    def setUp(self) -> None:
        # Conversation state is process-global in the current application.
        # Resetting it here keeps individual test cases independent.
        chatbot_app.conversation_memory.clear()
        chatbot_app.app.config["TESTING"] = True
        self.client = chatbot_app.app.test_client()

    def ask(self, message: str) -> str:
        response = self.client.post("/chat", json={"message": message})
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertIsInstance(body, dict)
        self.assertIn("reply", body)
        return body["reply"]

    def discuss_bsc_computer_science(self) -> None:
        reply = self.ask("Tell me about BSc Computer Science")
        self.assertIn("B.Sc. (Hons/ with Research) Computer Science", reply)

    def test_ug_programme_list(self) -> None:
        reply = self.ask("Show all UG programmes")
        self.assertIn("undergraduate programmes", reply)
        self.assertIn("B.Sc. (Hons/ with Research) Computer Science", reply)

    def test_pg_programme_list(self) -> None:
        reply = self.ask("Show PG programmes")
        self.assertIn("postgraduate programmes", reply)
        self.assertIn("M.Tech (Environmental Technology)", reply)

    def test_phd_programme_list(self) -> None:
        reply = self.ask("Show PhD programmes")
        self.assertIn("PhD programmes", reply)
        self.assertIn("PhD or DPhil (Computer Science)", reply)

    def test_certificate_programme_list(self) -> None:
        reply = self.ask("Show certificate programmes")
        self.assertIn("certificate programmes", reply)
        self.assertIn("Certificate Programme in Japanese", reply)

    def test_programme_counts(self) -> None:
        expectations = {
            "How many UG programmes are there?": "20 undergraduate (UG)",
            "How many PG programmes are there?": "56 postgraduate (PG)",
            "How many PhD programmes are there?": "17 PhD",
            "How many certificate programmes are there?": "10 certificate",
        }
        for question, expected in expectations.items():
            with self.subTest(question=question):
                self.assertIn(expected, self.ask(question))

    def test_bsc_biology_search(self) -> None:
        reply = self.ask("Tell me about BSc Biology")
        self.assertIn("B.Sc. (with research Biological Sciences)", reply)
        self.assertIn("Level: UG", reply)

    def test_bsc_computer_science_search(self) -> None:
        reply = self.ask("Tell me about BSc Computer Science")
        self.assertIn("B.Sc. (Hons/ with Research) Computer Science", reply)
        self.assertIn("School: School of Technology", reply)

    def test_japanese_certificate_search(self) -> None:
        reply = self.ask("certificate japanese")
        self.assertIn("Certificate Programme in Japanese", reply)
        self.assertIn("Level: Certificate", reply)

    def test_programme_fee(self) -> None:
        reply = self.ask("BSc Computer Science fees")
        self.assertIn("Fees: 17000 per semester", reply)

    def test_programme_eligibility(self) -> None:
        reply = self.ask("BSc Computer Science eligibility")
        self.assertIn("Eligibility: 10+2 with Physics and Mathematics", reply)

    def test_programme_seats(self) -> None:
        reply = self.ask("BSc Computer Science seats")
        self.assertIn("Seats: 40", reply)

    def test_programme_duration(self) -> None:
        reply = self.ask("BSc Computer Science duration")
        self.assertIn("Duration: 4 Years [8 Semesters]", reply)

    def test_programme_admission_mode(self) -> None:
        reply = self.ask("BSc Computer Science admission")
        self.assertIn("Admission Mode: JEE Main Score", reply)

    def test_school_programme_search(self) -> None:
        reply = self.ask("Which programmes are offered by the School of Technology?")
        self.assertIn("Programmes under School of Technology", reply)
        self.assertIn("B.Tech. Computer Science & Engineering", reply)

    def test_department_programme_search(self) -> None:
        reply = self.ask("Show programmes in Department of Computer Science")
        self.assertIn("Programmes under Department of Computer Science", reply)
        self.assertIn("B.Sc. (Hons/ with Research) Computer Science", reply)

    def test_school_list(self) -> None:
        reply = self.ask("schools")
        self.assertIn("Doon University has the following schools", reply)
        self.assertIn("School of Technology", reply)

    def test_department_list(self) -> None:
        reply = self.ask("departments")
        self.assertIn("Doon University has the following departments", reply)
        self.assertIn("Department of Computer Science", reply)

    def test_university_information(self) -> None:
        reply = self.ask("Tell me about Doon University")
        self.assertIn("Doon University", reply)
        self.assertGreater(len(reply), 100)

    def test_name_them_uses_existing_ug_context(self) -> None:
        count_reply = self.ask("How many UG programmes are there?")
        self.assertIn("20 undergraduate (UG)", count_reply)

        list_reply = self.ask("name them")
        self.assertIn("undergraduate programmes", list_reply)
        self.assertIn("B.Sc. (Hons/ with Research) Computer Science", list_reply)

    def test_programme_fee_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("What are its fees?")
        self.assertIn("B.Sc. (Hons/ with Research) Computer Science", reply)
        self.assertIn("Fees: 17000 per semester", reply)

    def test_programme_eligibility_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("What is its eligibility?")
        self.assertIn("Eligibility: 10+2 with Physics and Mathematics", reply)

    def test_programme_seats_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("How many seats?")
        self.assertIn("Seats: 40", reply)

    def test_programme_duration_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("What is its duration?")
        self.assertIn("Duration: 4 Years [8 Semesters]", reply)

    def test_programme_admission_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("What is the admission mode?")
        self.assertIn("Admission Mode: JEE Main Score", reply)

    def test_tell_me_more_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("Tell me more about it.")
        self.assertIn("Programme Details", reply)
        self.assertIn("B.Sc. (Hons/ with Research) Computer Science", reply)
        self.assertIn("Fees: 17000 per semester", reply)

    def test_attribute_follow_up_without_previous_course_uses_fallback(self) -> None:
        reply = self.ask("What are its fees?")
        self.assertIn("Sorry, I don't have that information yet", reply)

    def test_programme_school_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("What is its school?")
        self.assertEqual(reply, "School: School of Technology")

    def test_programme_department_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("What is its department?")
        self.assertEqual(reply, "Department: Department of Computer Science")

    def test_school_variant_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("Which school does it belong to?")
        self.assertEqual(reply, "School: School of Technology")

    def test_department_variant_follow_up_uses_last_course(self) -> None:
        self.discuss_bsc_computer_science()
        reply = self.ask("What department is this programme under?")
        self.assertEqual(reply, "Department: Department of Computer Science")

    def test_school_and_department_follow_up_without_previous_course_fall_back(self) -> None:
        for question in ("What is its school?", "What is its department?"):
            with self.subTest(question=question):
                reply = self.ask(question)
                self.assertIn("Sorry, I don't have that information yet", reply)

    def test_unknown_query_returns_safe_fallback(self) -> None:
        reply = self.ask("What is the interplanetary campus shuttle timetable?")
        self.assertIn("Sorry, I don't have that information yet", reply)

    def test_empty_message(self) -> None:
        reply = self.ask("   ")
        self.assertEqual(reply, "Please enter a question.")

    def test_invalid_api_input(self) -> None:
        no_json = self.client.post("/chat", data="not json", content_type="text/plain")
        self.assertEqual(no_json.status_code, 200)
        self.assertEqual(no_json.get_json()["reply"], "Please send a message.")

        invalid_message = self.client.post("/chat", json={"message": 42})
        self.assertEqual(invalid_message.status_code, 200)
        self.assertEqual(
            invalid_message.get_json()["reply"], "Please send a valid message."
        )


class DatabaseValidationTests(unittest.TestCase):
    """Read-only validation of the production SQLite database."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.digest_before = database_digest()

    @classmethod
    def tearDownClass(cls) -> None:
        if cls.digest_before != database_digest():
            raise AssertionError(
                "Regression tests must not modify database/university.db"
            )

    def test_programme_and_organisation_counts(self) -> None:
        with read_only_connection() as connection:
            levels = dict(
                connection.execute(
                    "SELECT level, COUNT(*) FROM courses GROUP BY level"
                ).fetchall()
            )
            school_count = connection.execute("SELECT COUNT(*) FROM schools").fetchone()[0]
            department_count = connection.execute(
                "SELECT COUNT(*) FROM departments"
            ).fetchone()[0]

        self.assertEqual(sum(levels.values()), 104)
        self.assertEqual(levels["UG"], 20)
        self.assertEqual(levels["PG"], 56)
        self.assertEqual(levels["PhD"], 17)
        self.assertEqual(levels["Certificate"], 10)
        self.assertEqual(levels["PG Diploma"], 1)
        self.assertEqual(school_count, 12)
        self.assertEqual(department_count, 35)

    def test_key_programme_records(self) -> None:
        expected = {
            "B.Sc. (with research Biological Sciences)": "UG",
            "B.Sc. (Hons/ with Research) Computer Science": "UG",
            "Certificate Programme in Japanese": "Certificate",
            "PG Diploma in GIS (Geographic Information System)": "PG Diploma",
        }

        with read_only_connection() as connection:
            for name, level in expected.items():
                with self.subTest(programme=name):
                    record = connection.execute(
                        "SELECT name, level FROM courses WHERE name = ?", (name,)
                    ).fetchone()
                    self.assertIsNotNone(record)
                    self.assertEqual(record[1], level)


if __name__ == "__main__":
    unittest.main(verbosity=2)
