import streamlit as st

from models import Question


def selected_questions(questions: list[Question], user_id: int) -> list[Question]:
    """Kalıcı oturum seçimini yalnız bu hesaba ait mevcut sorularla sınırla."""
    key = f"chosen_questions_{user_id}"
    available = {question.id for question in questions}
    identifiers = [item for item in st.session_state.get(key, []) if item in available]
    st.session_state[key] = identifiers
    by_id = {question.id: question for question in questions}
    return [by_id[item] for item in identifiers]


def question_table(questions: list[Question]) -> None:
    st.table([
        {
            "Ders kodu": q.course_code or "Belirtilmedi",
            "Soru metni": q.title,
            "Süre (dakika)": q.duration,
            "Eğitsel değer": q.value,
            "Konu": q.topic,
        }
        for q in questions
    ], hide_index=True)


def render_question_pool(questions: list[Question], user_id: int) -> None:
    st.subheader(f"Soru havuzum ({len(questions)} soru)")
    chosen = selected_questions(questions, user_id)
    if not questions:
        st.info("Kendi havuzunuzu oluşturmak için Soru ekle menüsünden soru kaydedin.")
        return

    courses = sorted({q.course_code or "Belirtilmedi" for q in questions})
    topics = sorted({q.topic for q in questions})
    course = st.selectbox("Ders kodu", ["Tümü"] + courses, key="pool_course")
    topic = st.selectbox("Konu", ["Tümü"] + topics, key="pool_topic")
    search = st.text_input("Sorularda ara", key="pool_search").strip().casefold()
    visible = [q for q in questions
               if (course == "Tümü" or (q.course_code or "Belirtilmedi") == course)
               and (topic == "Tümü" or q.topic == topic)
               and (not search or search in q.title.casefold())]
    if visible:
        question_table(visible)
    else:
        st.info("Bu filtrelerle eşleşen soru bulunamadı.")

    visible_by_id = {q.id: q for q in visible}
    saved_key = f"chosen_questions_{user_id}"
    widget_key = f"_pool_selection_{user_id}"
    # Widget başka menüde çizilmese de asıl seçim ayrı bir oturum anahtarında kalır.
    st.session_state[widget_key] = [q.id for q in chosen if q.id in visible_by_id]

    def save_selection():
        hidden = [item for item in st.session_state[saved_key] if item not in visible_by_id]
        st.session_state[saved_key] = hidden + list(st.session_state[widget_key])

    st.multiselect(
        "Karşılaştırmaya dahil edilecek sorular",
        options=list(visible_by_id),
        format_func=lambda item: (
            f"{visible_by_id[item].course_code or 'Ders kodu yok'} — "
            f"{visible_by_id[item].title} ({visible_by_id[item].duration} dk)"
        ),
        key=widget_key,
        on_change=save_selection,
    )
    st.caption(f"Toplam {len(st.session_state[saved_key])} soru seçildi. Filtre dışındaki seçimler korunur.")
    if st.button("Seçimleri temizle"):
        st.session_state[saved_key] = []
        st.rerun()
