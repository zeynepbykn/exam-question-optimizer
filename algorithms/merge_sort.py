from models import Question


def merge_sort(questions: list[Question]) -> list[Question]:
    """Soruları değer/süre oranına göre büyükten küçüğe sıralar."""
    if len(questions) <= 1:
        return questions.copy()

    middle = len(questions) // 2
    left = merge_sort(questions[:middle])
    right = merge_sort(questions[middle:])

    merged: list[Question] = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        left_question = left[left_index]
        right_question = right[right_index]

        # Süreler pozitif olduğu için oranları çapraz çarpımla karşılaştırabiliriz.
        if (
            left_question.value * right_question.duration
            >= right_question.value * left_question.duration
        ):
            merged.append(left_question)
            left_index += 1
        else:
            merged.append(right_question)
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged
