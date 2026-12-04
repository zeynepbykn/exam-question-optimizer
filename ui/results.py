import streamlit as st

from models import SelectionResult


def render_question_table(result: SelectionResult) -> None:
    """Seçilen soruları tek bir geniş tabloda gösterir."""
    if not result.selected_questions:
        st.info("Bu süre sınırında soru seçilmedi.")
        return

    # Kısa bilgileri öne, uzun soru metnini son sütuna yerleştir.
    rows = [
        {
            "Kimlik": question.id,
            "Konu": question.topic,
            "Süre (dk)": question.duration,
            "Eğitsel değer": question.value,
            "Soru metni": question.title,
        }
        for question in result.selected_questions
    ]

    st.dataframe(
        rows,
        hide_index=True,
        width="stretch",
        column_config={
            "Soru metni": st.column_config.TextColumn(width="large"),
        },
    )


def render_results(
    greedy_result: SelectionResult,
    knapsack_result: SelectionResult,
    time_limit: int,
) -> None:
    """Aynı sınav süresi için iki seçim sonucunu karşılaştırır."""
    st.header("Soru Paketi Karşılaştırması")

    greedy_value = greedy_result.total_value
    knapsack_value = knapsack_result.total_value
    value_gap = abs(knapsack_value - greedy_value)

    # Özet her süre değişiminde algoritmaların güncel sonucundan üretilir.
    if greedy_value == knapsack_value:
        st.write(
            f"**{time_limit} dakika** sınırında iki yöntem de "
            f"**{greedy_value}** toplam eğitsel değer sağladı."
        )
    else:
        st.write(
            f"**{time_limit} dakika** sınırında Greedy **{greedy_value}**, "
            f"0/1 Knapsack **{knapsack_value}** toplam eğitsel değer sağladı. "
            f"Aradaki fark **{value_gap} puan**."
        )

    # Grafik yalnızca eğitsel değeri karşılaştırır.
    st.subheader("Toplam eğitsel değer")
    st.bar_chart(
        {
            "Algoritma": ["Greedy", "0/1 Knapsack"],
            "Eğitsel değer": [greedy_value, knapsack_value],
        },
        x="Algoritma",
        y="Eğitsel değer",
        horizontal=True,
        height=180,
    )

    # Süre ve soru sayısı bilgilerini daha az yer kaplayan bir tabloda göster.
    comparison_rows = []
    for name, result in (
        ("Greedy", greedy_result),
        ("0/1 Knapsack", knapsack_result),
    ):
        comparison_rows.append(
            {
                "Algoritma": name,
                "Kullanılan süre (dk)": result.total_duration,
                "Kalan süre (dk)": time_limit - result.total_duration,
                "Seçilen soru sayısı": len(result.selected_questions),
            }
        )

    st.subheader("Süre ve soru sayısı")
    st.dataframe(comparison_rows, hide_index=True, width="stretch")

    # İki dar tablo yerine her soru listesine sayfa genişliğini ver.
    st.subheader("Seçilen sorular")
    greedy_tab, knapsack_tab = st.tabs(["Greedy", "0/1 Knapsack"])

    with greedy_tab:
        render_question_table(greedy_result)

    with knapsack_tab:
        render_question_table(knapsack_result)