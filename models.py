from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    id: int
    username: str


@dataclass
class Question:
    id: str
    title: str
    duration: int
    value: int
    topic: str
    course_code: str = ""


@dataclass
class SelectionResult:
    selected_questions: list[Question]
    total_duration: int
    total_value: int
