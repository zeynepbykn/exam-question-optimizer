from concurrent.futures import ThreadPoolExecutor

import psycopg

from database import Database, DuplicateQuestion, DuplicateUsername
from models import Question
from tests.postgres_support import PostgreSQLTestCase


class DatabaseTests(PostgreSQLTestCase):
    def test_course_code_and_legacy_questions_survive_initialization(self):
        legacy = Question("S01", "Eski soru", 5, 8, "Diziler")
        current = Question("S02", "Yeni soru", 6, 9, "Sıralama", "BMT317")
        self.database.add_question(self.user.id, legacy)
        self.database.add_question(self.user.id, current)
        self.database.initialize()
        self.assertEqual(self.database.list_questions(self.user.id), [legacy, current])

    def test_duration_accepts_streamlit_integer_range(self):
        question = Question("S01", "Soru", 2**53 - 1, 8, "Diziler")
        self.database.add_question(self.user.id, question)

        self.assertEqual(self.database.list_questions(self.user.id), [question])

    def test_login_checks_password_and_normalizes_username(self):
        self.assertEqual(
            self.database.authenticate(self.user.username.upper(), self.password), self.user
        )
        self.assertIsNone(self.database.authenticate(self.user.username, "YanlisParola"))
        self.assertIsNone(self.database.authenticate("bulunmayan_hesap", self.password))

    def test_duplicate_username_is_rejected(self):
        with self.assertRaises(DuplicateUsername):
            self.database.register(self.user.username.upper(), self.password)
        self.assertEqual(self.database.authenticate(self.user.username, self.password), self.user)

    def test_question_survives_new_connection_and_is_private(self):
        question = Question("S01", "En büyük sayıyı bulun.", 5, 8, "Diziler")
        self.database.add_question(self.user.id, question)
        other_user = self.create_user()
        reopened = Database(self.connection_string)

        self.assertEqual(reopened.list_questions(self.user.id), [question])
        self.assertEqual(reopened.list_questions(other_user.id), [])
        self.database.add_question(other_user.id, question)
        self.assertEqual(reopened.list_questions(other_user.id), [question])

    def test_concurrent_duplicate_question_is_only_saved_once(self):
        question = Question("S01", "Soru", 5, 8, "Diziler")

        def save_question(_):
            try:
                self.database.add_question(self.user.id, question)
                return True
            except DuplicateQuestion:
                return False

        with ThreadPoolExecutor(max_workers=2) as executor:
            results = list(executor.map(save_question, range(2)))

        self.assertEqual(results.count(True), 1)
        self.assertEqual(self.database.list_questions(self.user.id), [question])

    def test_invalid_question_rolls_back_and_sql_text_is_saved_safely(self):
        with self.assertRaises(psycopg.errors.CheckViolation):
            self.database.add_question(self.user.id, Question("S01", "Soru", 0, 8, "Diziler"))
        question = Question("S01'; DROP TABLE questions; --", "Soru", 5, 8, "Diziler")
        self.database.add_question(self.user.id, question)
        self.assertEqual(self.database.list_questions(self.user.id), [question])
