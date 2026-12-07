from uuid import uuid4

import streamlit as st

from database import Database, DuplicateQuestion
from models import Question


def render_question_input(database: Database, user_id: int) -> None:
    """Kullanıcının kendi havuzuna yeni soru eklemesini sağlar."""

    st.subheader("Soru ekle")
    with st.form("question_form"):
        course_column, topic_column = st.columns(2)
        course_code = course_column.text_input(
            "Ders kodu", placeholder="BMT317", key="question_course_code"
        )
        topic = topic_column.text_input(
            "Konu", placeholder="Diziler", key="question_topic"
        )
        title = st.text_area(
            "Soru metni",
            placeholder="Bir dizideki en büyük sayıyı bulan bir algoritma yazın.",
            key="question_title",
        )
        duration_column, value_column = st.columns(2)
        duration = duration_column.number_input(
            "Çözüm süresi (dakika)",
            min_value=1,
            value=5,
            step=1,
            key="question_duration",
        )
        value = value_column.number_input(
            "Eğitsel değer (1–10)",
            min_value=1,
            max_value=10,
            value=8,
            step=1,
            key="question_value",
        )
        submitted = st.form_submit_button("Soruyu ekle", type="primary")

    if submitted:
        course_code = course_code.strip().upper()
        title = title.strip()
        topic = topic.strip()

        if not course_code or not title or not topic:
            st.error("Ders kodu, soru metni ve konu alanlarını doldurun.")
        elif duration < 1 or not 1 <= value <= 10:
            st.error("Çözüm süresi en az 1 dakika, eğitsel değer 1–10 arasında olmalı.")
        else:
            question = Question(uuid4().hex, title, duration, value, topic, course_code)
            try:
                database.add_question(user_id, question)
            except DuplicateQuestion as error:
                st.error(str(error))
            else:
                st.success("Soru kendi havuzunuza kaydedildi.")
