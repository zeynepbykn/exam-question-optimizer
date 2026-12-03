import streamlit as st

from models import Question


def render_question_input() -> tuple[list[Question], int]:
    """Soru havuzunu ve sınav süresini giriş ekranından alır."""
    if "questions" not in st.session_state:
        st.session_state.questions = []

    questions: list[Question] = st.session_state.questions
    time_limit = st.number_input(
        "Sınav süresi (dakika)", min_value=0, value=60, step=1, key="time_limit"
    )

    st.subheader("Soru ekle")
    with st.form("question_form"):
        identifier_column, topic_column = st.columns(2)
        identifier = identifier_column.text_input(
            "Soru kimliği", placeholder="S01", key="question_id"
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
        identifier = identifier.strip()
        title = title.strip()
        topic = topic.strip()

        if not identifier or not title or not topic:
            st.error("Soru kimliği, soru metni ve konu alanlarını doldurun.")
        elif any(question.id == identifier for question in questions):
            st.error("Bu soru kimliği zaten kullanılıyor. Farklı bir kimlik girin.")
        elif duration < 1 or not 1 <= value <= 10:
            st.error("Çözüm süresi en az 1 dakika, eğitsel değer 1–10 arasında olmalı.")
        else:
            questions.append(Question(identifier, title, duration, value, topic))
            st.success(f"{identifier} soru havuzuna eklendi.")

    st.subheader(f"Soru havuzu ({len(questions)} soru)")
    st.caption("Eklediğiniz sorular bu açık oturumda tutulur.")
    if questions:
        st.dataframe(
            [
                {
                    "Kimlik": question.id,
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

    return questions, time_limit
