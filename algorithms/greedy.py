from models import Question, SelectionResult

from .merge_sort import merge_sort


def greedy(questions: list[Question], time_limit: int) -> SelectionResult:
    """Değer/süre sırasına göre kalan süreye sığan soruları seçer."""
    if time_limit < 0:
        raise ValueError("Sınav süresi negatif olamaz.")

    selected_questions: list[Question] = []
    total_duration = 0
    total_value = 0

    for question in merge_sort(questions):
        if total_duration + question.duration > time_limit:
            continue

        selected_questions.append(question)
        total_duration += question.duration
        total_value += question.value

    return SelectionResult(
        selected_questions=selected_questions,
        total_duration=total_duration,
        total_value=total_value,
    )
