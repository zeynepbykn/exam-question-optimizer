"""Merge Sort sıralamasını arayüzde, algoritmayı değiştirmeden göster."""

import streamlit as st

from algorithms.merge_sort import merge_sort
from models import Question


PREVIEW_LIMIT = 10


def preview_rows(questions: list[Question]) -> list[dict[str, str | int]]:
    """Soruların mevcut sırasını ve dakikaya düşen değerlerini tabloya dönüştür."""
    return [
        {
            "Sıra": index,
            "Soru": question.title,
            "Süre / değer": f"{question.duration} dk / {question.value}",
            "Değer / dk": f"{question.value / question.duration:.2f}".replace(".", ","),
        }
        for index, question in enumerate(questions, start=1)
    ]


def render_merge_sort_view(questions: list[Question]) -> None:
    """Greedy'nin kullandığı Merge Sort öncelik sırasını görünür kıl."""
    if not questions:
        return

    # Sıralama doğrudan projedeki mevcut Merge Sort fonksiyonu ile yapılır.
    sorted_questions = merge_sort(questions)

    with st.container(border=True):
        st.subheader("Merge Sort ile soru öncelik sırası")
        st.caption(
            "Merge Sort soruları eğitsel değer / çözüm süresi oranına göre "
            "büyükten küçüğe sıralar. Greedy bu sırayı kullanır."
        )

        before_column, after_column = st.columns(2)
        with before_column:
            st.markdown("**Önce · seçilen soruların sırası**")
            st.table(preview_rows(questions[:PREVIEW_LIMIT]), hide_index=True)
        with after_column:
            st.markdown("**Sonra · Merge Sort sıralaması**")
            st.table(preview_rows(sorted_questions[:PREVIEW_LIMIT]), hide_index=True)

        if len(questions) > PREVIEW_LIMIT:
            st.caption(
                f"Tablolarda ilk {PREVIEW_LIMIT} soru gösteriliyor. "
                f"Merge Sort toplam {len(questions)} sorunun tamamını sıralar."
            )

        with st.expander("Böl ve Yönet mantığı"):
            st.write("**Divide (Böl):** Soru listesi tek elemanlı parçalara ayrılır.")
            st.write("**Conquer (Çöz):** Alt parçalar özyinelemeli olarak sıralanır.")
            st.write(
                "**Combine (Birleştir):** Sıralı parçalar değer/süre oranı "
                "karşılaştırılarak birleştirilir."
            )
            st.caption(
                "Bölünme derinliği yaklaşık log₂(n), her birleştirme "
                "seviyesindeki iş O(n) olduğu için toplam süre O(n log n)'dir."
            )

        st.info(
            "Merge Sort soru seçmez; yalnızca öncelik sırasını üretir. "
            "Süre sınırına uygun soruları sonraki aşamada Greedy seçer."
        )
