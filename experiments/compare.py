from dataclasses import dataclass
from statistics import median
from threading import Lock
from time import perf_counter

from algorithms.greedy import greedy
from algorithms.knapsack import knapsack
from experiments.benchmark import measure_peak_memory_kib
from experiments.generate_data import generate_questions
from models import Question, SelectionResult


PACKAGE_SIZES = (100, 1000, 10000)
SEED = 42
REPEATS = 5
MAX_TIME = 180
_measurement_lock = Lock()


@dataclass
class Measurement:
    algorithm: str
    result: SelectionResult
    median_runtime_ms: float
    peak_python_memory_kib: float


def experiment_questions(count: int) -> list[Question]:
    if count not in PACKAGE_SIZES:
        raise ValueError("100, 1.000 veya 10.000 soruluk paket seçin.")
    return generate_questions(count, seed=SEED)


def measure_comparison(questions: list[Question], time_limit: int) -> list[Measurement]:
    if not 0 <= time_limit <= MAX_TIME:
        raise ValueError(f"Deney sınav süresi 0–{MAX_TIME} dakika arasında olmalı.")
    measurements = []
    # tracemalloc süreç düzeyindedir. İki hazır deney ölçümünü aynı anda başlatma.
    with _measurement_lock:
        for name, algorithm in (("Greedy", greedy), ("0/1 Knapsack", knapsack)):
            durations = []
            for _ in range(REPEATS):
                start = perf_counter()
                result = algorithm(questions, time_limit)
                durations.append((perf_counter() - start) * 1000)
            peak = measure_peak_memory_kib(algorithm, questions, time_limit)
            measurements.append(Measurement(name, result, median(durations), peak))
    return measurements
