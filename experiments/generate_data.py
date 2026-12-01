import argparse
import json
from dataclasses import asdict
from pathlib import Path
from random import Random

from models import Question


def generate_questions(count: int, seed: int = 42) -> list[Question]:
    """Aynı sayı ve tohumla aynı yapay soru havuzunu üretir."""
    if count < 0:
        raise ValueError("Soru sayısı negatif olamaz.")

    random = Random(seed)
    topics = ["Diziler", "Arama", "Sıralama", "Greedy", "Dinamik Programlama"]
    questions: list[Question] = []

    for number in range(1, count + 1):
        questions.append(
            Question(
                id=f"D{number:05d}",
                title=f"Deney sorusu {number}",
                duration=random.randint(1, 20),
                value=random.randint(1, 10),
                topic=random.choice(topics),
            )
        )

    return questions


def main() -> None:
    parser = argparse.ArgumentParser(description="Yapay deney soruları üretir.")
    parser.add_argument("--count", type=int, default=1000, help="Soru sayısı")
    parser.add_argument("--seed", type=int, default=42, help="Tekrarlanabilirlik tohumu")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/generated_questions.json"),
        help="Üretilen soruların kaydedileceği JSON dosyası",
    )
    args = parser.parse_args()
    if args.count < 0:
        parser.error("Soru sayısı negatif olamaz.")

    questions = generate_questions(args.count, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(
        [asdict(question) for question in questions], ensure_ascii=False, indent=2
    )
    args.output.write_text(content + "\n", encoding="utf-8")
    print(f"{len(questions)} soru kaydedildi: {args.output} (tohum: {args.seed})")


if __name__ == "__main__":
    main()
