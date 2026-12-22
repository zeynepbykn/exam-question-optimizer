"""Merge Sort görünümünün gerçek Streamlit akışını kontrol eder."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

from models import Question
from tests.postgres_support import PostgreSQLTestCase


class MergeSortScreenTests(PostgreSQLTestCase):
    def test_preview_and_existing_results_use_same_questions(self):
        # Bu soru sırası önce kasıtlı olarak karışıktır.
        for question in (
            Question("B", "B sorusu", 6, 10, "Algoritmalar", "BMT317"),
            Question("A", "A sorusu", 3, 8, "Algoritmalar", "BMT317"),
            Question("C", "C sorusu", 4, 7, "Algoritmalar", "BMT317"),
        ):
            self.database.add_question(self.user.id, question)

        app = AppTest.from_file(
            str(Path(__file__).resolve().parents[1] / "app.py"),
            default_timeout=40,
        )
        app.secrets["database"] = {"url": self.connection_string}
        app.session_state["user"] = self.user
        app.session_state[f"chosen_questions_{self.user.id}"] = ["B", "A", "C"]
        app.run()
        app.button(key="nav_compare").click().run()
        app.number_input(key="time_limit").set_value(10).run()
        next(b for b in app.button if b.label == "Algoritmaları karşılaştır").click().run()

        self.assertFalse(app.exception)
        tables = app.table
        self.assertGreaterEqual(len(tables), 6)
        self.assertEqual(
            tables[1].value["Soru"].tolist(),
            ["B sorusu", "A sorusu", "C sorusu"],
        )
        self.assertEqual(
            tables[2].value["Soru"].tolist(),
            ["A sorusu", "C sorusu", "B sorusu"],
        )
        self.assertEqual(
            tables[2].value["Değer / dk"].tolist(),
            ["2,67", "1,75", "1,67"],
        )
        self.assertEqual(
            tables[3].value["Algoritma"].tolist(),
            ["Greedy", "0/1 Knapsack"],
        )
        self.assertEqual(
            tables[-2].value["Soru metni"].tolist(),
            ["A sorusu", "C sorusu"],
        )
        self.assertEqual(
            set(tables[-1].value["Soru metni"].tolist()),
            {"A sorusu", "B sorusu"},
        )

        # Karşılaştırma yalnızca mevcut soruları okur, PostgreSQL kaydı değişmez.
        self.assertEqual(
            {q.id for q in self.database.list_questions(self.user.id)},
            {"A", "B", "C"},
        )
