from experiments.compare import experiment_questions, measure_comparison


def main() -> None:
    # Havuzu bir kez üret. Üç süre sınırında da aynı 1.000 soruyu kullan.
    questions = experiment_questions(1000)

    print("Sınır (dk) | Algoritma | Ortanca (ms) | Tepe bellek (KiB) | Değer")

    # Bu deneyde değiştirdiğimiz girdi yalnızca sınav süresi sınırı.
    for time_limit in (30, 60, 120):
        # Hazır ölçüm fonksiyonu iki algoritmayı aynı koşullarda çalıştırır.
        for measurement in measure_comparison(questions, time_limit):
            print(
                f"{time_limit} | {measurement.algorithm} | "
                f"{measurement.median_runtime_ms:.3f} | "
                f"{measurement.peak_python_memory_kib:.3f} | "
                f"{measurement.result.total_value}"
            )


if __name__ == "__main__":
    main()