import unittest
from models import Question
from algorithms.knapsack import knapsack


class TestKnapsack(unittest.TestCase):

    def test_optimal_selection(self):
        # Optimal soru paketinin bulunmasını test et.
        questions = [
            Question("S01", "Merge Sort", 5, 7, "Sıralama"),
            Question("S02", "Binary Search", 4, 5, "Arama"),
            Question("S03", "Linear Search", 3, 4, "Arama")
        ]

        result = knapsack(questions, 7)

        self.assertEqual(result.total_value, 9)
        self.assertEqual(result.total_duration, 7)
        self.assertEqual(
            [q.id for q in result.selected_questions],
            ["S02", "S03"]
        )

    def test_empty_questions(self):
        # Soru havuzu boş olduğunda sonuç boş olmalı.
        result = knapsack([], 10)

        self.assertEqual(result.selected_questions, [])
        self.assertEqual(result.total_duration, 0)
        self.assertEqual(result.total_value, 0)

    def test_negative_time(self):
        questions = [
            Question("S01", "Merge Sort", 5, 7, "Sıralama")
        ]

        for pool in ([], questions):
            with self.subTest(pool=pool):
                with self.assertRaisesRegex(
                    ValueError, r"^Sınav süresi negatif olamaz\.$"
                ):
                    knapsack(pool, -1)

    def test_zero_time(self):
        # Sınav süresi sıfır olduğunda soru seçilmemeli.
        questions = [
            Question("S01", "Merge Sort", 5, 7, "Sıralama")
        ]

        result = knapsack(questions, 0)

        self.assertEqual(result.selected_questions, [])
        self.assertEqual(result.total_duration, 0)
        self.assertEqual(result.total_value, 0)

    def test_no_question_fits(self):
        # Hiçbir soru sınav süresine sığmıyor.
        questions = [
            Question("S01", "Merge Sort", 5, 7, "Sıralama")
        ]

        result = knapsack(questions, 3)

        self.assertEqual(result.selected_questions, [])
        self.assertEqual(result.total_duration, 0)
        self.assertEqual(result.total_value, 0)

    def test_all_questions_fit(self):
        # Bütün sorular süreye sığıyorsa hepsi seçilmeli.
        questions = [
            Question("S01", "Merge Sort", 5, 7, "Sıralama"),
            Question("S02", "Binary Search", 4, 5, "Arama")
        ]

        result = knapsack(questions, 10)

        self.assertEqual(len(result.selected_questions), 2)
        self.assertEqual(result.total_duration, 9)
        self.assertEqual(result.total_value, 12)

    def test_question_selected_only_once(self):
        # Aynı soru birden fazla kez seçilmemeli.
        questions = [
            Question("S01", "Merge Sort", 2, 8, "Sıralama")
        ]

        result = knapsack(questions, 10)

        self.assertEqual(len(result.selected_questions), 1)
        self.assertEqual(result.total_duration, 2)
        self.assertEqual(result.total_value, 8)


if __name__ == "__main__":
    unittest.main()
