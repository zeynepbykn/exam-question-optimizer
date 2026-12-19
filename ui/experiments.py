import csv
from io import StringIO
from platform import platform, python_version

import streamlit as st

from experiments.compare import (
    MAX_TIME, PACKAGE_SIZES, REPEATS, SEED, experiment_questions, measure_comparison,
)
from ui.results import render_results


def render_experiments(user_id: int) -> None:
    st.write("Bir paket seçip iki algoritmayı aynı yapay sorularla deneyin.")
    count = st.session_state.setdefault("experiment_count", PACKAGE_SIZES[0])

    def select_package(size: int) -> None:
        st.session_state["experiment_count"] = size

    st.write("**Hazır deney paketini seç**")
    with st.container(key="experiment_packages"):
        for column, size in zip(st.columns(3), PACKAGE_SIZES):
            column.button(
                f"{size:,} soru".replace(",", "."),
                key=f"experiment_package_{size}",
                type="primary" if count == size else "secondary",
                width="stretch", on_click=select_package, args=(size,),
            )
    st.caption(f"Seçili paket: {count:,} soru".replace(",", "."))
    time_column, _ = st.columns([1, 2])
    time_limit = time_column.number_input(
        "Deney sınav süresi (dakika)", min_value=0, max_value=MAX_TIME,
        value=60, step=1, key="experiment_time",
    )
    st.caption(
        "Sabit tohum: 42. Soru süreleri 1–20 dakika, değerleri 1–10. "
        "Paketler kişisel soru havuzunuza kaydedilmez."
    )
    signature = (count, time_limit)
    state_key = f"experiment_result_{user_id}"
    if st.button("Deney paketini karşılaştır", type="primary"):
        with st.spinner("Süre ve bellek ölçülüyor…"):
            questions = experiment_questions(count)
            measurements = measure_comparison(questions, time_limit)
            rows = [
                {
                    "question_count": count,
                    "time_limit_minutes": time_limit,
                    "seed": SEED,
                    "algorithm": item.algorithm,
                    "runtime_repeats": REPEATS,
                    "median_runtime_ms": item.median_runtime_ms,
                    "peak_python_memory_kib": item.peak_python_memory_kib,
                    "total_educational_value": item.result.total_value,
                    "used_exam_minutes": item.result.total_duration,
                    "python_version": python_version(),
                    "platform": platform(),
                }
                for item in measurements
            ]
            st.session_state[state_key] = (signature, measurements, rows)

    saved = st.session_state.get(state_key)
    if saved is None:
        st.info("Sonuçları görmek için Deney paketini karşılaştır düğmesine basın.")
        return
    if saved[0] != signature:
        st.info("Paket veya süre değişti. Yeni sonuçlar için deneyi tekrar çalıştırın.")
        return
    _, measurements, rows = saved
    greedy_measurement, optimal_measurement = measurements
    greedy_result, optimal_result = greedy_measurement.result, optimal_measurement.result
    difference = optimal_result.total_value - greedy_result.total_value
    gap = 100 * difference / optimal_result.total_value if optimal_result.total_value else 0
    st.subheader("Deney sonuçları")
    value_column, difference_column, gap_column = st.columns(3)
    value_column.metric("Knapsack toplam değeri", optimal_result.total_value)
    difference_column.metric("Değer farkı (Knapsack − Greedy)", difference)
    gap_column.metric("Greedy'nin optimalden sapması", f"%{gap:.2f}".replace(".", ","))
    st.table([
        {
            "Algoritma": item.algorithm,
            "Ortanca çalışma süresi (ms)": round(item.median_runtime_ms, 3),
            "Tepe Python belleği (KiB)": round(item.peak_python_memory_kib, 3),
            "Toplam eğitsel değer": item.result.total_value,
            "Kullanılan sınav süresi (dk)": item.result.total_duration,
        }
        for item in measurements
    ], hide_index=True)
    runtime_column, memory_column = st.columns(2)
    for column, title, field, label in (
        (runtime_column, "Çalışma süresi", "median_runtime_ms", "Ortanca süre (ms)"),
        (memory_column, "Bellek kullanımı", "peak_python_memory_kib", "Tepe Python belleği (KiB)"),
    ):
        with column:
            st.subheader(title)
            st.bar_chart({"Algoritma": [r["algorithm"] for r in rows],
                          label: [r[field] for r in rows]}, x="Algoritma", y=label)
    st.caption(
        "Çalışma süresi 5 tekrarın ortancasıdır; veri üretimi ve ekran çizimi hariçtir. "
        "Merge Sort ve geri izleme süreye dahildir. Bellek ayrı bir çağrıda tracemalloc "
        "ile ölçülür; tüm uygulamanın RAM tüketimi değildir. "
        "Bunlar bu sunucuda yapılan yeni ölçümlerdir. Değerlerin eşit çıkması normaldir."
    )
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    st.download_button(
        "Bu deneyin CSV sonucunu indir", output.getvalue().encode("utf-8-sig"),
        file_name=f"deney_{count}_soru_{time_limit}_dakika.csv", mime="text/csv",
    )
    render_results(greedy_result, optimal_result, time_limit)
