import csv
import tracemalloc
from collections.abc import Callable
from pathlib import Path
from platform import platform, python_version
from statistics import median
from time import perf_counter

from algorithms.greedy import greedy
from algorithms.knapsack import knapsack
from experiments.generate_data import generate_questions
from models import Question, SelectionResult


def measure_peak_memory_kib(
    algorithm: Callable[[list[Question], int], SelectionResult],
    questions: list[Question],
    time_limit: int,
) -> float:
    # Bellek takibini yalnızca ayrı bir algoritma çalıştırmasında aç.
    tracemalloc.start()
    try:
        algorithm(questions, time_limit)
        _, peak_bytes = tracemalloc.get_traced_memory()
        return peak_bytes / 1024
    finally:
        tracemalloc.stop()


def main() -> None:
    question_counts = (100, 1000, 5000)
    time_limit = 60
    repeat_count = 5
    seed = 42
    version = python_version()
    system = platform()
    rows = []

    for question_count in question_counts:
        # Her boyut için iki algoritmanın paylaşacağı havuzu bir kez üret.
        questions = generate_questions(question_count, seed=seed)
        print(f"\nSoru sayısı: {len(questions)} | Sınav süresi: {time_limit} dk")

        for name, algorithm in (("Greedy", greedy), ("0/1 Knapsack", knapsack)):
            durations_ms = []

            # Süreyi bellek takibi kapalıyken beş kez ölç.
            for _ in range(repeat_count):
                start = perf_counter()
                result = algorithm(questions, time_limit)
                elapsed_ms = (perf_counter() - start) * 1000
                durations_ms.append(elapsed_ms)

            median_ms = median(durations_ms)
            peak_kib = measure_peak_memory_kib(algorithm, questions, time_limit)
            # Her veri boyutu ve algoritma için CSV'ye bir satır hazırla.
            rows.append(
                {
                    "question_count": question_count,
                    "time_limit_minutes": time_limit,
                    "seed": seed,
                    "algorithm": name,
                    "runtime_repeats": repeat_count,
                    "median_runtime_ms": f"{median_ms:.6f}",
                    "peak_python_memory_kib": f"{peak_kib:.3f}",
                    "total_educational_value": result.total_value,
                    "used_exam_minutes": result.total_duration,
                    "python_version": version,
                    "platform": system,
                }
            )
            print(
                f"{name}: {median_ms:.3f} ms (ortanca, {repeat_count} tekrar) | "
                f"Tepe Python belleği: {peak_kib:.3f} KiB | "
                f"Eğitsel değer: {result.total_value} | "
                f"Kullanılan sınav süresi: {result.total_duration} dk"
            )

    # Sonuçları tek dosyada kaydet; her çalıştırmada yeni bir tablo yaz.
    output_path = Path("benchmark_results.csv")
    with output_path.open("w", newline="", encoding="utf-8") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSonuçlar kaydedildi: {output_path}")


if __name__ == "__main__":
    main()
