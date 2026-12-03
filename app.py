import streamlit as st

from ui.question_input import render_question_input


def main() -> None:
    st.set_page_config(page_title="Sınav Sorusu Optimize Edici", page_icon="📚")
    st.title("Sınav Sorusu Optimize Edici")
    render_question_input()


if __name__ == "__main__":
    main()
