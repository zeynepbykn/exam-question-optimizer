from pathlib import Path
import unittest

from streamlit.testing.v1 import AppTest

from algorithms.merge_sort import merge_sort
from experiments.compare import experiment_questions, measure_comparison
from models import Question
from tests.postgres_support import PostgreSQLTestCase
from ui.merge_sort_view import PREVIEW_LIMIT, preview_rows


class MeasurementTests(unittest.TestCase):
    def test_reproducible_packages_and_counterexample_measurement(self):
        self.assertEqual(experiment_questions(100), experiment_questions(100))
        questions = [Question("a", "A", 6, 9, "Demo"),
                     Question("b", "B", 5, 7, "Demo"),
                     Question("c", "C", 5, 7, "Demo")]
        measured = measure_comparison(questions, 10)
        self.assertEqual([m.result.total_value for m in measured], [9, 14])
        for item in measured:
            self.assertGreaterEqual(item.median_runtime_ms, 0)
            self.assertGreater(item.peak_python_memory_kib, 0)
            self.assertLessEqual(item.result.total_duration, 10)
        with self.assertRaises(ValueError):
            experiment_questions(500)
        with self.assertRaises(ValueError):
            measure_comparison(questions, 181)


class ExperimentScreenTests(PostgreSQLTestCase):
    def setUp(self):
        super().setUp()
        self.app = AppTest.from_file(
            str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=90
        )
        self.app.secrets["database"] = {"url": self.connection_string}
        self.app.session_state["user"] = self.user
        self.app.run()
        self.app.button(key="nav_compare").click().run()
        self.app.radio(key="comparison_source").set_value("Hazır deney paketleri").run()

    def run_experiment(self):
        next(b for b in self.app.button if b.label == "Deney paketini karşılaştır").click().run()
        self.assertFalse(self.app.exception)

    def test_all_packages_display_measured_results_without_database_import(self):
        for size in (100, 1000, 10000):
            with self.subTest(size=size):
                self.app.button(key=f"experiment_package_{size}").click().run()
                self.run_experiment()
                questions = experiment_questions(size)
                self.assertEqual(
                    self.app.table[0].value.to_dict("records"),
                    preview_rows(questions[:PREVIEW_LIMIT]),
                )
                self.assertEqual(
                    self.app.table[1].value.to_dict("records"),
                    preview_rows(merge_sort(questions)[:PREVIEW_LIMIT]),
                )
                table = self.app.table[2].value
                self.assertEqual(table["Algoritma"].tolist(), ["Greedy", "0/1 Knapsack"])
                self.assertTrue((table["Ortanca çalışma süresi (ms)"] >= 0).all())
                self.assertTrue((table["Tepe Python belleği (KiB)"] > 0).all())
                self.assertLessEqual(table["Toplam eğitsel değer"].iloc[0], table["Toplam eğitsel değer"].iloc[1])
                self.assertTrue((table["Kullanılan sınav süresi (dk)"] <= 60).all())
                signature, measurements, rows = self.app.session_state[f"experiment_result_{self.user.id}"]
                self.assertEqual(signature, (size, 60))
                self.assertEqual([row["question_count"] for row in rows], [size, size])
                self.assertEqual(len(self.database.list_questions(self.user.id)), 0)

    def test_zero_time_stale_result_and_personal_selection_are_preserved(self):
        self.database.add_question(self.user.id, Question("personal", "Kendi sorum", 5, 8, "Demo", "BMT317"))
        self.app.session_state[f"chosen_questions_{self.user.id}"] = ["personal"]
        self.app.number_input(key="experiment_time").set_value(0).run()
        self.run_experiment()
        self.assertEqual(self.app.table[2].value["Toplam eğitsel değer"].tolist(), [0, 0])
        self.app.button(key="experiment_package_1000").click().run()
        self.assertEqual(len(self.app.table), 0)
        self.app.number_input(key="experiment_time").set_value(60).run()
        self.assertEqual(len(self.app.table), 0)
        self.app.radio(key="comparison_source").set_value("Kendi sorularım").run()
        self.assertFalse(self.app.exception)
        self.assertEqual(self.app.table[0].value["Soru metni"].tolist(), ["Kendi sorum"])
        self.app.radio(key="comparison_source").set_value("Hazır deney paketleri").run()
        self.assertEqual(self.app.session_state["experiment_count"], 1000)
        self.assertFalse(self.app.exception)
