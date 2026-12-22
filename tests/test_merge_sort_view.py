import unittest

from algorithms.merge_sort import merge_sort
from models import Question
from ui.merge_sort_view import preview_rows


class MergeSortViewTests(unittest.TestCase):
    def test_preview_shows_input_order_and_ratios(self):
        questions = [
            Question("B", "B sorusu", 6, 10, "Demo"),
            Question("A", "A sorusu", 3, 8, "Demo"),
            Question("C", "C sorusu", 4, 7, "Demo"),
        ]
        rows = preview_rows(questions)
        self.assertEqual([row["Soru"] for row in rows], ["B sorusu", "A sorusu", "C sorusu"])
        self.assertEqual([row["Değer / dk"] for row in rows], ["1,67", "2,67", "1,75"])

        sorted_questions = merge_sort(questions)
        sorted_rows = preview_rows(sorted_questions)
        self.assertEqual([row["Soru"] for row in sorted_rows], ["A sorusu", "C sorusu", "B sorusu"])
        self.assertEqual([row["Değer / dk"] for row in sorted_rows], ["2,67", "1,75", "1,67"])
        self.assertEqual([question.id for question in questions], ["B", "A", "C"])

    def test_empty_questions(self):
        self.assertEqual(preview_rows([]), [])

    def test_ratio_display_and_tie_order(self):
        questions = [
            Question("first", "İlk", 2, 4, "Demo"),
            Question("second", "İkinci", 4, 8, "Demo"),
        ]
        self.assertEqual(merge_sort(questions), questions)
        self.assertEqual(
            [row["Değer / dk"] for row in preview_rows(merge_sort(questions))],
            ["2,00", "2,00"],
        )


if __name__ == "__main__":
    unittest.main()
