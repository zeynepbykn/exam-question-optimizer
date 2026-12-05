from statistics import median
from time import perf_counter

from algorithms.greedy import greedy
from algorithms.knapsack import knapsack
from experiments.generate_data import generate_questions


def main() -> None:
    question_counts = (100, 1000, 5000)
    time_limit = 60
    repeat_count = 5

    for question_count in question_counts:
        # Her boyutta iki algoritmanın paylaşacağı havuzu bir kez üret.
        questions = generate_questions(question_count, seed=42)
        print(f"\nSoru sayısı: {len(questions)} | Sınav süresi: {time_limit} dk")

        for name, algorithm in (("Greedy", greedy), ("0/1 Knapsack", knapsack)):
            durations_ms = []

            # Bu algoritmayı aynı soru havuzunda beş kez ölç.
            for _ in range(repeat_count):
                start = perf_counter()
                result = algorithm(questions, time_limit)
                elapsed_ms = (perf_counter() - start) * 1000
                durations_ms.append(elapsed_ms)

            median_ms = median(durations_ms)
            print(
                f"{name}: {median_ms:.3f} ms (ortanca, {repeat_count} tekrar) | "
                f"Eğitsel değer: {result.total_value} | "
                f"Kullanılan sınav süresi: {result.total_duration} dk"
            )
if __name__ == "__main__":
    main()