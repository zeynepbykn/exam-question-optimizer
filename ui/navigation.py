from html import escape

import streamlit as st

from models import User


def render_navigation(user: User, chosen_count: int) -> str:
    """Sayfaları tam genişlikte düğmelerle seç; oturumdaki adayları koru."""
    st.session_state["page"] = st.session_state.get("page", "Soru ekle")

    def navigate(page: str) -> None:
        st.session_state["page"] = page

    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand">SINAV PLANLAMA</div>'
            '<div class="sidebar-title">Çalışma alanım</div>'
            f'<div class="sidebar-profile"><span class="sidebar-avatar">{escape(user.username[0].upper())}</span>'
            f'<div><small>Hesabım</small><strong>{escape(user.username)}</strong></div></div>',
            unsafe_allow_html=True,
        )
        with st.container(key="main_navigation"):
            for key, label, icon in (
                ("nav_add", "Soru ekle", ":material/add_circle_outline:"),
                ("nav_pool", "Soru havuzum", ":material/library_books:"),
                ("nav_compare", "Karşılaştır", ":material/compare_arrows:"),
            ):
                st.button(
                    label, key=key, icon=icon, width="stretch",
                    type="primary" if st.session_state["page"] == label else "secondary",
                    on_click=navigate, args=(label,),
                )
        st.markdown(
            f'<div class="sidebar-selection"><strong>{chosen_count}</strong>'
            '<span>karşılaştırmaya eklenen soru</span></div>',
            unsafe_allow_html=True,
        )
        with st.container(key="sidebar_logout"):
            if st.button("Çıkış yap", key="logout", icon=":material/logout:", width="stretch"):
                for key in list(st.session_state):
                    del st.session_state[key]
                st.rerun()
    return st.session_state["page"]
