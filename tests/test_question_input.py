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
        course_code="BMT317",
        title="En büyük sayıyı bulun.",
        topic="Diziler",
    ):
        self.app.text_input(key="question_course_code").input(course_code)
        self.app.text_input(key="question_topic").input(topic)
        self.app.text_area(key="question_title").input(title)

    def click_button(self, app: AppTest, label: str) -> None:
        # Düğmeyi ekrandaki konumu yerine görünen adıyla seç.
        buttons = [button for button in app.button if button.label == label]
        self.assertEqual(len(buttons), 1, f"'{label}' düğmesi bir kez görünmeli.")
        buttons[0].click().run()

    def test_adds_question_and_displays_it_in_pool(self):
        self.fill_question(course_code=" bmt317 ", title=" En büyük sayıyı bulun. ")
        self.click_button(self.app, "Soruyu ekle")

        self.assertFalse(self.app.exception)
        self.assertEqual(len(self.database.list_questions(self.user.id)), 1)
        question = self.database.list_questions(self.user.id)[0]
        self.assertTrue(question.id)
        self.assertEqual(question.course_code, "BMT317")
        self.assertEqual(question.title, "En büyük sayıyı bulun.")
        self.assertEqual(question.duration, 5)
        self.assertEqual(question.value, 8)
        self.assertEqual(question.topic, "Diziler")
        self.assertEqual(self.app.table[0].value.iloc[0]["Ders kodu"], "BMT317")

    def test_rejects_blank_required_fields(self):
        for field in ("course_code", "title", "topic"):
            with self.subTest(field=field):
                self.fill_question(**{field: "   "})
                self.click_button(self.app, "Soruyu ekle")

                self.assertFalse(self.app.exception)
                self.assertTrue(self.app.error)
                self.assertEqual(self.database.list_questions(self.user.id), [])

    def test_same_course_has_distinct_automatic_identifiers(self):
        self.fill_question()
        self.click_button(self.app, "Soruyu ekle")
        self.fill_question(title="Diziyi sıralayın.")
        self.click_button(self.app, "Soruyu ekle")

        self.assertFalse(self.app.exception)
        questions = self.database.list_questions(self.user.id)
        self.assertEqual(len(questions), 2)
        self.assertNotEqual(questions[0].id, questions[1].id)
        self.assertEqual([q.course_code for q in questions], ["BMT317", "BMT317"])

    def test_preserves_pool_when_exam_duration_changes(self):
        self.fill_question()
        self.click_button(self.app, "Soruyu ekle")
        self.app.number_input(key="time_limit").set_value(0).run()

        self.assertFalse(self.app.exception)
        self.assertEqual(self.app.session_state["time_limit"], 0)
        self.assertEqual(len(self.database.list_questions(self.user.id)), 1)

        self.fill_question(title="Diziyi sıralayın.")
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
        self.assertEqual(self.app.table[0].value.iloc[0]["Ders kodu"], "BMT317")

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
        self.assertEqual(other_app.multiselect[0].options, [])
        from models import Question

        self.database.add_question(
            other_user.id, Question("other", "Diğer hesabın sorusu", 5, 8, "Arama", "BMT101")
        )
        other_app.run()
        self.assertEqual(other_app.table[0].value["Soru metni"].tolist(), ["Diğer hesabın sorusu"])
        other_app.multiselect[0].select("other").run()
        self.click_button(other_app, "Algoritmaları karşılaştır")
        self.assertFalse(other_app.exception)
        for table in other_app.table[-2:]:
            self.assertEqual(table.value["Soru metni"].tolist(), ["Diğer hesabın sorusu"])

    def test_only_selected_questions_are_compared_and_selection_is_not_deletion(self):
        self.fill_question(title="Birinci soru")
        self.click_button(self.app, "Soruyu ekle")
        self.fill_question(title="İkinci soru")
        self.click_button(self.app, "Soruyu ekle")
        questions = self.database.list_questions(self.user.id)
        selector = self.app.multiselect[0]
        self.assertEqual(selector.value, [])
        selector.select(questions[1].id).run()
        self.click_button(self.app, "Algoritmaları karşılaştır")
        self.assertFalse(self.app.exception)
        # Her iki sonuç sekmesinde de yalnız seçilen soru bulunmalı.
        for table in self.app.table[-2:]:
            self.assertEqual(table.value["Soru metni"].tolist(), ["İkinci soru"])
        self.app.multiselect[0].unselect(questions[1].id).run()
        self.assertEqual(len(self.database.list_questions(self.user.id)), 2)
        button = next(b for b in self.app.button if b.label == "Algoritmaları karşılaştır")
        self.assertTrue(button.disabled)

    def test_old_questions_without_course_code_can_still_be_selected(self):
        from models import Question

        self.database.add_question(self.user.id, Question("S01", "Eski soru", 5, 8, "Diziler"))
        self.app.run()
        self.assertEqual(self.app.table[0].value.iloc[0]["Ders kodu"], "Belirtilmedi")
        self.app.multiselect[0].select("S01").run()
        self.click_button(self.app, "Algoritmaları karşılaştır")
        self.assertFalse(self.app.exception)

    def test_selection_survives_duration_change(self):
        self.fill_question()
        self.click_button(self.app, "Soruyu ekle")
        question = self.database.list_questions(self.user.id)[0]
        self.app.multiselect[0].select(question.id).run()
        self.app.number_input(key="time_limit").set_value(0).run()
        self.assertEqual(self.app.multiselect[0].value, [question.id])
