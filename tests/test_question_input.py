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

    def go(self, page, app=None):
        app = app or self.app
        keys = {"Soru ekle": "nav_add", "Soru havuzum": "nav_pool", "Karşılaştır": "nav_compare"}
        app.button(key=keys[page]).click().run()
        self.assertFalse(app.exception)

    def add(self, title="Birinci soru", course="BMT317"):
        self.go("Soru ekle")
        self.fill_question(title=title, course_code=course)
        self.click_button(self.app, "Soruyu ekle")
        self.assertFalse(self.app.exception)
        return self.database.list_questions(self.user.id)[-1]

    def check_question(self, identifier, value=True):
        self.app.checkbox(key=f"_question_check_{self.user.id}_{identifier}").set_value(value).run()
        self.assertFalse(self.app.exception)

    def apply_selection(self):
        self.click_button(self.app, "Seçilenleri karşılaştırmaya ekle")

    def test_adds_question_and_displays_it_only_in_pool(self):
        question = self.add(" En büyük sayıyı bulun. ", " bmt317 ")
        self.assertEqual(question.course_code, "BMT317")
        self.assertEqual(question.title, "En büyük sayıyı bulun.")
        self.assertTrue(question.id)
        self.assertEqual(question.duration, 5)
        self.assertEqual(question.value, 8)
        self.assertEqual(len(self.app.table), 0)
        self.go("Soru havuzum")
        self.assertEqual(len(self.app.text_area), 0)
        self.assertIn("BMT317", " ".join(c.value for c in self.app.caption))
        self.assertEqual(self.app.checkbox[0].label, question.title)

    def test_rejects_blank_required_fields(self):
        for field in ("course_code", "title", "topic"):
            with self.subTest(field=field):
                self.fill_question(**{field: "   "})
                self.click_button(self.app, "Soruyu ekle")
                self.assertTrue(self.app.error)
                self.assertFalse(self.app.exception)
                self.assertEqual(self.database.list_questions(self.user.id), [])

    def test_same_course_has_distinct_automatic_identifiers(self):
        first = self.add()
        second = self.add("İkinci soru")
        self.assertNotEqual(first.id, second.id)
        self.assertEqual(first.course_code, second.course_code)

    def test_selection_and_duration_survive_all_menu_changes(self):
        question = self.add()
        self.go("Soru havuzum")
        self.check_question(question.id)
        self.apply_selection()
        self.go("Karşılaştır")
        self.assertEqual(len(self.app.multiselect), 0)
        self.app.number_input(key="time_limit").set_value(7).run()
        self.go("Soru ekle")
        self.fill_question(title="Yeni soru")
        self.click_button(self.app, "Soruyu ekle")
        self.go("Soru havuzum")
        self.assertTrue(self.app.checkbox(key=f"_question_check_{self.user.id}_{question.id}").value)
        self.go("Karşılaştır")
        self.assertEqual(self.app.number_input(key="time_limit").value, 7)
        self.assertEqual(self.app.table[0].value["Soru metni"].tolist(), [question.title])

    def test_only_selected_questions_are_compared_and_deselection_is_not_deletion(self):
        self.add()
        selected = self.add("İkinci soru")
        self.go("Soru havuzum")
        self.check_question(selected.id)
        self.apply_selection()
        self.go("Karşılaştır")
        self.click_button(self.app, "Algoritmaları karşılaştır")
        self.assertFalse(self.app.exception)
        for table in self.app.table[-2:]:
            self.assertEqual(table.value["Soru metni"].tolist(), ["İkinci soru"])
        self.go("Soru havuzum")
        self.check_question(selected.id, False)
        self.apply_selection()
        self.go("Karşılaştır")
        button = next(b for b in self.app.button if b.label == "Algoritmaları karşılaştır")
        self.assertTrue(button.disabled)
        self.assertEqual(len(self.database.list_questions(self.user.id)), 2)

    def test_filters_preserve_selections_from_other_courses(self):
        first = self.add("Birinci soru", "BMT317")
        second = self.add("İkinci soru", "BMT101")
        self.go("Soru havuzum")
        self.check_question(first.id)
        self.apply_selection()
        self.app.selectbox(key="pool_course").set_value("BMT101").run()
        self.check_question(second.id)
        self.apply_selection()
        self.app.text_input(key="pool_search").input("bulunmayan").run()
        self.assertEqual(len(self.app.checkbox), 0)
        self.go("Karşılaştır")
        self.assertEqual(len(self.app.table[0].value), 2)
        self.go("Soru havuzum")
        self.click_button(self.app, "Seçimleri temizle")
        self.go("Karşılaştır")
        self.assertEqual(len(self.app.table), 0)

    def test_old_questions_can_still_be_selected(self):
        from models import Question
        self.database.add_question(self.user.id, Question("S01", "Eski soru", 5, 8, "Diziler"))
        self.go("Soru havuzum")
        self.assertIn("Ders kodu belirtilmedi", " ".join(c.value for c in self.app.caption))
        self.check_question("S01")
        self.apply_selection()
        self.go("Karşılaştır")
        self.click_button(self.app, "Algoritmaları karşılaştır")
        self.assertFalse(self.app.exception)

    def test_zero_duration_after_menu_change(self):
        question = self.add()
        self.go("Soru havuzum")
        self.check_question(question.id)
        self.apply_selection()
        self.go("Karşılaştır")
        self.app.number_input(key="time_limit").set_value(0).run()
        self.go("Soru ekle")
        self.go("Karşılaştır")
        self.assertEqual(self.app.number_input(key="time_limit").value, 0)
        self.click_button(self.app, "Algoritmaları karşılaştır")
        self.assertFalse(self.app.exception)

    def test_logout_clears_selection_and_other_account_cannot_see_questions(self):
        question = self.add()
        self.go("Soru havuzum")
        self.check_question(question.id)
        self.apply_selection()
        self.app.button(key="logout").click().run()
        self.assertNotIn(f"chosen_questions_{self.user.id}", self.app.session_state)
        other = self.create_user()
        self.app.text_input(key="login_username").input(other.username)
        self.app.text_input(key="login_password").input(self.password)
        self.click_button(self.app, "Giriş yap")
        self.go("Soru havuzum")
        self.assertEqual(len(self.app.table), 0)
        self.go("Karşılaştır")
        self.assertEqual(len(self.app.table), 0)
        self.app.button(key="logout").click().run()
        self.app.text_input(key="login_username").input(self.user.username)
        self.app.text_input(key="login_password").input(self.password)
        self.click_button(self.app, "Giriş yap")
        self.go("Soru havuzum")
        self.assertFalse(self.app.checkbox[0].value)
        self.assertEqual(self.app.checkbox[0].label, question.title)

    def test_checks_require_explicit_apply_and_draft_survives_menu_change(self):
        question = self.add()
        self.go("Soru havuzum")
        self.check_question(question.id)
        self.go("Karşılaştır")
        self.assertEqual(len(self.app.table), 0)
        self.go("Soru havuzum")
        self.assertTrue(self.app.checkbox[0].value)
        self.apply_selection()
        self.apply_selection()
        self.go("Karşılaştır")
        self.assertEqual(len(self.app.table[0].value), 1)

    def test_pagination_preserves_checks_and_filter_resets_page(self):
        from models import Question

        for number in range(23):
            self.database.add_question(
                self.user.id,
                Question(f"page_{number:02d}", f"Sayfa sorusu {number}", 5, 8, "Diziler", "BMT317"),
            )
        self.go("Soru havuzum")
        self.assertEqual(len(self.app.checkbox), 10)
        self.assertTrue(self.app.button(key="pool_previous").disabled)
        self.check_question("page_00")
        self.app.button(key="pool_next").click().run()
        self.assertEqual(len(self.app.checkbox), 10)
        self.check_question("page_10")
        self.app.button(key="pool_next").click().run()
        self.assertEqual(len(self.app.checkbox), 3)
        self.assertTrue(self.app.button(key="pool_next").disabled)
        self.check_question("page_22")
        self.app.button(key="pool_previous").click().run()
        self.assertTrue(self.app.checkbox(key=f"_question_check_{self.user.id}_page_10").value)
        self.apply_selection()
        self.go("Karşılaştır")
        self.assertEqual(len(self.app.table[0].value), 3)
        self.go("Soru havuzum")
        self.app.text_input(key="pool_search").input("Sayfa sorusu 0").run()
        self.assertFalse(self.app.exception)
        self.assertEqual(len(self.app.checkbox), 1)
        self.assertTrue(self.app.button(key="pool_previous").disabled)
        self.assertTrue(self.app.checkbox[0].value)
        self.click_button(self.app, "Seçimleri temizle")
        self.app.text_input(key="pool_search").input("").run()
        self.assertTrue(all(not item.value for item in self.app.checkbox))
        self.go("Karşılaştır")
        self.assertEqual(len(self.app.table), 0)
