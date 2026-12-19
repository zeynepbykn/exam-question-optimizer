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
    total_column, course_count_column, chosen_column = st.columns(3)
    total_column.metric("Havuzumdaki sorular", len(questions))
    course_count_column.metric("Ders sayısı", len({q.course_code for q in questions if q.course_code}))
    chosen_column.metric("Karşılaştırmaya eklenen", len(chosen))
    if not questions:
        st.info("Kendi havuzunuzu oluşturmak için Soru ekle menüsünden soru kaydedin.")
        return

    courses = sorted({q.course_code or "Belirtilmedi" for q in questions})
    topics = sorted({q.topic for q in questions})
    course_column, topic_column, search_column = st.columns([1, 1, 2])
    course = course_column.selectbox("Ders kodu", ["Tümü"] + courses, key="pool_course")
    topic = topic_column.selectbox("Konu", ["Tümü"] + topics, key="pool_topic")
    search = search_column.text_input("Sorularda ara", key="pool_search", placeholder="Soru metninde ara…").strip().casefold()
    visible = [q for q in questions
               if (course == "Tümü" or (q.course_code or "Belirtilmedi") == course)
               and (topic == "Tümü" or q.topic == topic)
               and (not search or search in q.title.casefold())]
    saved_key = f"chosen_questions_{user_id}"
    draft_key = f"question_draft_{user_id}"
    available = {q.id for q in questions}
    draft = st.session_state.get(draft_key, [q.id for q in chosen])
    st.session_state[draft_key] = [item for item in draft if item in available]

    def remember_check(identifier, widget_key):
        identifiers = list(st.session_state[draft_key])
        if st.session_state[widget_key] and identifier not in identifiers:
            identifiers.append(identifier)
        elif not st.session_state[widget_key] and identifier in identifiers:
            identifiers.remove(identifier)
        st.session_state[draft_key] = identifiers

    add_column, clear_column = st.columns([3, 2])
    if add_column.button("Seçilenleri karşılaştırmaya ekle", type="primary"):
        st.session_state[saved_key] = list(st.session_state[draft_key])
        st.session_state[f"selection_applied_{user_id}"] = True
        st.rerun()
    st.caption(f"Karşılaştırma için {len(st.session_state[saved_key])} soru eklendi.")
    if st.session_state.pop(f"selection_applied_{user_id}", False):
        st.success("Karşılaştırma seçiminiz güncellendi. Karşılaştır menüsüne geçebilirsiniz.")
    if set(st.session_state[draft_key]) != set(st.session_state[saved_key]):
        st.info("İşaretlemeleri değiştirdiniz. Karşılaştırmada kullanmak için ekle düğmesine basın.")
    if clear_column.button("Seçimleri temizle"):
        st.session_state[saved_key] = []
        st.session_state[draft_key] = []
        st.rerun()

    if not visible:
        st.info("Bu filtrelerle eşleşen soru bulunamadı.")
        return

    page_key = f"pool_page_{user_id}"
    filter_key = f"pool_page_filter_{user_id}"
    filters = (course, topic, search)
    if st.session_state.get(filter_key) != filters:
        st.session_state[page_key] = 0
        st.session_state[filter_key] = filters
    page_size = 10
    page_count = (len(visible) + page_size - 1) // page_size
    page = min(st.session_state.get(page_key, 0), page_count - 1)
    st.session_state[page_key] = page

    def change_page(offset: int) -> None:
        st.session_state[page_key] += offset

    previous_column, page_column, next_column = st.columns([1, 2, 1])
    previous_column.button(
        "Önceki", key="pool_previous", disabled=page == 0,
        on_click=change_page, args=(-1,), width="stretch",
    )
    page_column.caption(f"Sayfa {page + 1} / {page_count} — {len(visible)} soru")
    next_column.button(
        "Sonraki", key="pool_next", disabled=page == page_count - 1,
        on_click=change_page, args=(1,), width="stretch",
    )
    start = page * page_size
    for question in visible[start:start + page_size]:
        widget_key = f"_question_check_{user_id}_{question.id}"
        st.session_state[widget_key] = question.id in st.session_state[draft_key]
        with st.container(border=True):
            st.checkbox(
                question.title, key=widget_key, on_change=remember_check,
                args=(question.id, widget_key),
            )
            st.caption(
                f"{question.course_code or 'Ders kodu belirtilmedi'} · {question.topic} · "
                f"{question.duration} dakika · Eğitsel değer: {question.value}"
            )
