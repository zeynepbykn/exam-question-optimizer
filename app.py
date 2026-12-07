import os

import psycopg
import streamlit as st

from database import Database
from ui.login import render_login
from ui.question_input import render_question_input
from ui.question_pool import render_question_pool, selected_questions, question_table

from algorithms.greedy import greedy
from algorithms.knapsack import knapsack
from ui.results import render_results
from ui.theme import render_header
from ui.experiments import render_experiments

@st.cache_resource
def load_database(connection_string: str) -> Database:
    """Ders kodu alanı dahil mevcut veritabanı yapısını hazırla."""
    database = Database(connection_string)
    database.initialize()
    return database


def main() -> None:
    st.set_page_config(page_title="Sınav Sorusu Optimize Edici", page_icon="📚", layout="wide")
    render_header()
    connection_string = os.environ.get("DATABASE_URL")
    if not connection_string:
        try:
            connection_string = st.secrets["database"]["url"]
        except (FileNotFoundError, KeyError):
            st.error("PostgreSQL bağlantısını .streamlit/secrets.toml dosyasında ayarlayın.")
            return

    try:
        database = load_database(connection_string)
        user = render_login(database)
        if user is not None:
            page = st.sidebar.radio(
                "Menü", ["Soru ekle", "Soru havuzum", "Karşılaştır"], key="page"
            )
            questions = database.list_questions(user.id)
            chosen = selected_questions(questions, user.id)
            st.sidebar.caption(f"Karşılaştırma için {len(chosen)} soru seçildi.")
            if page == "Soru ekle":
                render_question_input(database, user.id)
            elif page == "Soru havuzum":
                render_question_pool(questions, user.id)
            else:
                st.subheader("Karşılaştır")
                source = st.radio(
                    "Karşılaştırma kaynağı", ["Kendi sorularım", "Hazır deney paketleri"],
                    horizontal=True, key="comparison_source",
                )
                if source == "Hazır deney paketleri":
                    render_experiments(user.id)
                    return
                if chosen:
                    question_table(chosen)
                else:
                    st.info("Önce Soru havuzum menüsünden soru seçin.")
                saved_time = f"exam_time_{user.id}"
                st.session_state["time_limit"] = st.session_state.get(saved_time, 60)

                def save_time():
                    st.session_state[saved_time] = st.session_state["time_limit"]

                time_limit = st.number_input(
                    "Sınav süresi (dakika)", min_value=0, step=1,
                    key="time_limit", on_change=save_time,
                )
                if st.button("Algoritmaları karşılaştır", disabled=not chosen):
                    render_results(greedy(chosen, time_limit), knapsack(chosen, time_limit), time_limit)
    except psycopg.Error:
        st.error("Veritabanına ulaşılamadı veya işlem tamamlanamadı. Lütfen tekrar deneyin.")


if __name__ == "__main__":
    main()
