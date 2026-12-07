from uuid import uuid4

import streamlit as st

from database import Database, DuplicateQuestion
from models import Question


def render_question_input(database: Database, user_id: int) -> tuple[list[Question], int]:
    """Soru havuzunu ve sınav süresini giriş ekranından alır."""
    questions = database.list_questions(user_id)
    time_limit = st.number_input(
        "Sınav süresi (dakika)", min_value=0, value=60, step=1, key="time_limit"
    )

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
                questions = database.list_questions(user_id)
                st.success("Soru kendi havuzunuza kaydedildi.")

    st.subheader(f"Soru havuzu ({len(questions)} soru)")
    if questions:
        st.table(
            [
                {
                    "Ders kodu": question.course_code or "Belirtilmedi",
                    "Soru metni": question.title,
                    "Süre (dakika)": question.duration,
                    "Eğitsel değer": question.value,
                    "Konu": question.topic,
                }
                for question in questions
            ],
            hide_index=True,
        )
    else:
        st.info("Soru havuzunu oluşturmak için yukarıdaki formdan bir soru ekleyin.")

    questions_by_id = {question.id: question for question in questions}
    selected_ids = st.multiselect(
        "Karşılaştırmaya dahil edilecek sorular",
        options=list(questions_by_id),
        format_func=lambda identifier: (
            f"{questions_by_id[identifier].course_code or 'Ders kodu yok'} — "
            f"{questions_by_id[identifier].title} "
            f"({questions_by_id[identifier].duration} dk, "
            f"değer {questions_by_id[identifier].value})"
        ),
        key=f"selected_question_ids_{user_id}",
    )
    st.caption(f"Karşılaştırma için {len(selected_ids)} soru seçildi.")
    if questions and not selected_ids:
        st.info("Karşılaştırmak için kendi havuzunuzdan soru seçin.")
    return [questions_by_id[identifier] for identifier in selected_ids], time_limit
