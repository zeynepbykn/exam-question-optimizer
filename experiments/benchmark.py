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

    # Veri hazır. Yalnızca algoritma çağrısının süresini ölç.
    for name, algorithm in (("Greedy", greedy), ("0/1 Knapsack", knapsack)):
        start = perf_counter()  #algoritma çağrısından hemen önce ve sonra kullanılır.
        result = algorithm(questions, time_limit)
        elapsed_ms = (perf_counter() - start) * 1000    #Aradaki fark saniyedir. 1000 ile çarpınca milisaniyeye dönüşür
        #elapsed_ms ise bilgisayarın paketi seçmek için harcadığı milisaniyedir.
        print(
            f"{name}: {elapsed_ms:.3f} ms | "
            f"Eğitsel değer: {result.total_value} | "
            f"Kullanılan sınav süresi: {result.total_duration} dk"  #result.total_duration, seçilen soruların öğrenciden istediği dakikadır.
        )


if __name__ == "__main__":
    main()