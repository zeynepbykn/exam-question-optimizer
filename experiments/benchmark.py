from statistics import median
from time import perf_counter

from algorithms.greedy import greedy
from algorithms.knapsack import knapsack
from experiments.generate_data import generate_questions


def main() -> None:
    # İki algoritma için tek bir soru havuzu ve süre sınırı belirle.
    question_count = 100
    time_limit = 60
    questions = generate_questions(question_count, seed=42) #bir kez calisir.Seed sonraki denemede aynı havuzu yeniden üretmemizi sağlar

    print(f"Soru sayısı: {len(questions)} | Sınav süresi: {time_limit} dk")

    repeat_count = 5

    for name, algorithm in (("Greedy", greedy), ("0/1 Knapsack", knapsack)):
        # Bu algoritmanın beş süre ölçümünü ayrı ayrı sakla.
        durations_ms = []

        for _ in range(repeat_count):
            # Her tekrarda aynı soruları ve aynı sınav süresini kullan.
            start = perf_counter()
            result = algorithm(questions, time_limit)
            elapsed_ms = (perf_counter() - start) * 1000
            durations_ms.append(elapsed_ms)

        # Beş ölçüm sıralandığında ortada kalan süreyi al.
        median_ms = median(durations_ms)

        print(
            f"{name}: {median_ms:.3f} ms (ortanca, {repeat_count} tekrar) | "
            f"Eğitsel değer: {result.total_value} | "
            f"Kullanılan sınav süresi: {result.total_duration} dk"
        )

if __name__ == "__main__":
    main()