from unittest import TestCase

from algorithms.greedy import greedy
from models import Question, SelectionResult


class GreedyTests(TestCase):
    def test_rejects_negative_time_limit(self):
        question = Question("S01", "Soru 1", 5, 8, "Diziler")

        for questions in ([], [question]):
            with self.subTest(questions=questions):
                with self.assertRaisesRegex(ValueError, "Sınav süresi negatif olamaz"):
                    greedy(questions, time_limit=-1)

    def test_skips_questions_that_do_not_fit_and_continues(self):
        first = Question("S01", "Soru 1", 6, 9, "Diziler")
        skipped = Question("S02", "Soru 2", 5, 7, "Diziler")
        last = Question("S03", "Soru 3", 4, 4, "Diziler")

        result = greedy([last, first, skipped], time_limit=10)

        self.assertEqual(result, SelectionResult([first, last], 10, 13))

    def test_prefers_higher_ratio_to_higher_value(self):
        high_value = Question("S01", "Soru 1", 5, 8, "Diziler")
        high_ratio = Question("S02", "Soru 2", 3, 6, "Diziler")

        result = greedy([high_value, high_ratio], time_limit=5)

        self.assertEqual(result, SelectionResult([high_ratio], 3, 6))

    def test_returns_empty_result_when_no_question_fits(self):
        question = Question("S01", "Soru 1", 6, 9, "Diziler")

        self.assertEqual(greedy([question], time_limit=5), SelectionResult([], 0, 0))

    def test_returns_empty_result_when_time_limit_is_zero(self):
        question = Question("S01", "Soru 1", 1, 2, "Diziler")

        self.assertEqual(greedy([question], time_limit=0), SelectionResult([], 0, 0))

    def test_returns_empty_result_for_empty_question_pool(self):
        self.assertEqual(greedy([], time_limit=10), SelectionResult([], 0, 0))
