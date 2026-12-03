from pathlib import Path
from unittest import TestCase

from streamlit.testing.v1 import AppTest


class QuestionInputTests(TestCase):
    def setUp(self):
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        self.app = AppTest.from_file(str(app_path), default_timeout=20).run()
        self.assertFalse(self.app.exception)

    def fill_question(self, identifier="S01", title="En büyük sayıyı bulun.", topic="Diziler"):
        self.app.text_input(key="question_id").input(identifier)
        self.app.text_input(key="question_topic").input(topic)
        self.app.text_area(key="question_title").input(title)

    def test_adds_question_and_displays_it_in_pool(self):
        self.fill_question(identifier=" S01 ", title=" En büyük sayıyı bulun. ")
        self.app.button[0].click().run()

        self.assertFalse(self.app.exception)
        self.assertEqual(len(self.app.session_state["questions"]), 1)
        question = self.app.session_state["questions"][0]
        self.assertEqual(question.id, "S01")
        self.assertEqual(question.title, "En büyük sayıyı bulun.")
        self.assertEqual(question.duration, 5)
        self.assertEqual(question.value, 8)
        self.assertEqual(question.topic, "Diziler")
        self.assertEqual(self.app.dataframe[0].value.iloc[0]["Kimlik"], "S01")

    def test_rejects_blank_required_fields(self):
        for field in ("identifier", "title", "topic"):
            with self.subTest(field=field):
                self.fill_question(**{field: "   "})
                self.app.button[0].click().run()

                self.assertFalse(self.app.exception)
                self.assertTrue(self.app.error)
                self.assertEqual(self.app.session_state["questions"], [])

    def test_rejects_duplicate_identifier(self):
        self.fill_question()
        self.app.button[0].click().run()
        self.fill_question(identifier=" S01 ")
        self.app.button[0].click().run()

        self.assertFalse(self.app.exception)
        self.assertIn("zaten kullanılıyor", self.app.error[0].value)
        self.assertEqual(len(self.app.session_state["questions"]), 1)

    def test_preserves_pool_when_exam_duration_changes(self):
        self.fill_question()
        self.app.button[0].click().run()
        self.app.number_input(key="time_limit").set_value(0).run()

        self.assertFalse(self.app.exception)
        self.assertEqual(self.app.session_state["time_limit"], 0)
        self.assertEqual(len(self.app.session_state["questions"]), 1)
        self.fill_question(identifier="S02")
        self.app.button[0].click().run()
        self.assertFalse(self.app.exception)
        self.assertEqual(len(self.app.session_state["questions"]), 2)
