from pathlib import Path

from streamlit.testing.v1 import AppTest

from tests.postgres_support import PostgreSQLTestCase


class QuestionInputTests(PostgreSQLTestCase):
    def setUp(self):
        super().setUp()
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        self.app = AppTest.from_file(str(app_path), default_timeout=20)
        self.app.secrets["database"] = {"url": self.connection_string}
        self.app.session_state["user"] = self.user
        self.app.run()
        self.assertFalse(self.app.exception)

    def fill_question(
        self,
        identifier="S01",
        title="En büyük sayıyı bulun.",
        topic="Diziler",
    ):
        self.app.text_input(key="question_id").input(identifier)
        self.app.text_input(key="question_topic").input(topic)
        self.app.text_area(key="question_title").input(title)

    def click_button(self, app: AppTest, label: str) -> None:
        # Düğmeyi ekrandaki konumu yerine görünen adıyla seç.
        buttons = [button for button in app.button if button.label == label]
        self.assertEqual(len(buttons), 1, f"'{label}' düğmesi bir kez görünmeli.")
        buttons[0].click().run()

    def test_adds_question_and_displays_it_in_pool(self):
        self.fill_question(identifier=" S01 ", title=" En büyük sayıyı bulun. ")
        self.click_button(self.app, "Soruyu ekle")

        self.assertFalse(self.app.exception)
        self.assertEqual(len(self.database.list_questions(self.user.id)), 1)
        question = self.database.list_questions(self.user.id)[0]
        self.assertEqual(question.id, "S01")
        self.assertEqual(question.title, "En büyük sayıyı bulun.")
        self.assertEqual(question.duration, 5)
        self.assertEqual(question.value, 8)
        self.assertEqual(question.topic, "Diziler")
        self.assertEqual(self.app.table[0].value.iloc[0]["Kimlik"], "S01")

    def test_rejects_blank_required_fields(self):
        for field in ("identifier", "title", "topic"):
            with self.subTest(field=field):
                self.fill_question(**{field: "   "})
                self.click_button(self.app, "Soruyu ekle")

                self.assertFalse(self.app.exception)
                self.assertTrue(self.app.error)
                self.assertEqual(self.database.list_questions(self.user.id), [])

    def test_rejects_duplicate_identifier(self):
        self.fill_question()
        self.click_button(self.app, "Soruyu ekle")
        self.fill_question(identifier=" S01 ")
        self.click_button(self.app, "Soruyu ekle")

        self.assertFalse(self.app.exception)
        self.assertIn("zaten kullanılıyor", self.app.error[0].value)
        self.assertEqual(len(self.database.list_questions(self.user.id)), 1)

    def test_preserves_pool_when_exam_duration_changes(self):
        self.fill_question()
        self.click_button(self.app, "Soruyu ekle")
        self.app.number_input(key="time_limit").set_value(0).run()

        self.assertFalse(self.app.exception)
        self.assertEqual(self.app.session_state["time_limit"], 0)
        self.assertEqual(len(self.database.list_questions(self.user.id)), 1)

        self.fill_question(identifier="S02")
        self.click_button(self.app, "Soruyu ekle")

        self.assertFalse(self.app.exception)
        self.assertEqual(len(self.database.list_questions(self.user.id)), 2)

    def test_question_is_still_available_after_logout_and_login(self):
        self.fill_question()
        self.click_button(self.app, "Soruyu ekle")
        self.app.button(key="logout").click().run()

        with self.assertRaises(KeyError):
            self.app.session_state["user"]

        self.app.text_input(key="login_username").input(self.user.username)
        self.app.text_input(key="login_password").input(self.password)
        self.click_button(self.app, "Giriş yap")

        self.assertFalse(self.app.exception)
        self.assertEqual(self.app.table[0].value.iloc[0]["Kimlik"], "S01")

    def test_new_session_only_shows_logged_in_users_questions(self):
        self.fill_question()
        self.click_button(self.app, "Soruyu ekle")

        other_user = self.create_user()
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        other_app = AppTest.from_file(str(app_path), default_timeout=20)
        other_app.secrets["database"] = {"url": self.connection_string}
        other_app.run()
        other_app.text_input(key="login_username").input(other_user.username)
        other_app.text_input(key="login_password").input(self.password)
        self.click_button(other_app, "Giriş yap")

        self.assertFalse(other_app.exception)
        self.assertEqual(len(other_app.table), 0)
        self.assertEqual(self.database.list_questions(other_user.id), [])