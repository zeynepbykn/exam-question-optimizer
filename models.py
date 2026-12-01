from dataclasses import dataclass


@dataclass
class Question:
    id: str
    title: str
    duration: int
    value: int
    topic: str


@dataclass
class SelectionResult:
    selected_questions: list[Question]
    total_duration: int
    total_value: int
