import os

import psycopg
import streamlit as st

from database import Database
from ui.login import render_login
from ui.question_input import render_question_input

from algorithms.greedy import greedy
from algorithms.knapsack import knapsack
from ui.results import render_results

@st.cache_resource
def load_database(connection_string: str) -> Database:
    """Ders kodu alanı dahil mevcut veritabanı yapısını hazırla."""
    database = Database(connection_string)
    database.initialize()
    return database


def main() -> None:
    st.set_page_config(page_title="Sınav Sorusu Optimize Edici", page_icon="📚")
    st.markdown(
        """
        <style>
        [data-testid="stMainMenu"],
        [data-testid="stAppDeployButton"] { display: none; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.title("Sınav Sorusu Optimize Edici")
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
            # Kullanıcının soru havuzunu ve seçtiği sınav süresini al.
            questions, time_limit = render_question_input(database, user.id)

            # Aynı girdilerle iki algoritmayı çalıştır ve sonuçları göster.
            if st.button("Algoritmaları karşılaştır", disabled=not questions):
                greedy_result = greedy(questions, time_limit)
                knapsack_result = knapsack(questions, time_limit)
                render_results(greedy_result, knapsack_result, time_limit)
    except psycopg.Error:
        st.error("Veritabanına ulaşılamadı veya işlem tamamlanamadı. Lütfen tekrar deneyin.")


if __name__ == "__main__":
    main()
