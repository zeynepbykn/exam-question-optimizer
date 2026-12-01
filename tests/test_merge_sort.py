from unittest import TestCase

from algorithms.merge_sort import merge_sort
from models import Question


class MergeSortTests(TestCase):
    def test_sorts_by_value_per_minute_in_descending_order(self):
        low_ratio = Question("S01", "Soru 1", 6, 6, "Diziler")
        high_ratio = Question("S02", "Soru 2", 2, 4, "Diziler")
        middle_ratio = Question("S03", "Soru 3", 4, 6, "Diziler")

        result = merge_sort([low_ratio, high_ratio, middle_ratio])

        self.assertEqual(result, [high_ratio, middle_ratio, low_ratio])

    def test_preserves_input_order_when_ratios_are_equal(self):
        first = Question("S01", "Soru 1", 2, 4, "Diziler")
        low_ratio = Question("S02", "Soru 2", 4, 4, "Diziler")
        second = Question("S03", "Soru 3", 3, 6, "Diziler")

        result = merge_sort([first, low_ratio, second])

        self.assertEqual(result, [first, second, low_ratio])

    def test_does_not_reorder_input_list(self):
        first = Question("S01", "Soru 1", 5, 5, "Diziler")
        second = Question("S02", "Soru 2", 2, 6, "Diziler")
        questions = [first, second]

        merge_sort(questions)

        self.assertEqual(questions, [first, second])

    def test_empty_list_returns_empty_list(self):
        self.assertEqual(merge_sort([]), [])

    def test_single_question_is_preserved(self):
        question = Question("S01", "Soru 1", 5, 8, "Diziler")

        self.assertEqual(merge_sort([question]), [question])
