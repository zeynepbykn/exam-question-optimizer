import streamlit as st

from database import Database
from models import User


def render_login(database: Database) -> User | None:
    user = st.session_state.get("user")
    if user is not None:
        st.sidebar.subheader("Çalışma alanım")
        st.sidebar.write(f"Hesap: {user.username}")
        if st.sidebar.button("Çıkış yap", key="logout"):
            for key in list(st.session_state):
                del st.session_state[key]
            st.rerun()
        return user

    mode = st.radio("Hesap işlemi", ["Giriş yap", "Kayıt ol"], horizontal=True)
    with st.form("login_form"):
        username = st.text_input(
            "Kullanıcı adı", key="login_username",
            help="3–40 karakter. a–z, 0–9 ve alt çizgi kullanabilirsiniz.",
        )
        password = st.text_input(
            "Parola", type="password", key="login_password",
            help="Kayıt için 8–128 karakter kullanın.", max_chars=128,
        )
        confirmation = ""
        if mode == "Kayıt ol":
            confirmation = st.text_input(
                "Parola tekrar", type="password", key="login_confirmation", max_chars=128
            )
        submitted = st.form_submit_button(mode, type="primary")

    if submitted:
        if mode == "Kayıt ol":
            if password != confirmation:
                st.error("Parolalar eşleşmiyor.")
                return None
            try:
                user = database.register(username, password)
            except ValueError as error:
                st.error(str(error))
                return None
        else:
            user = database.authenticate(username, password)
            if user is None:
                st.error("Kullanıcı adı veya parola hatalı.")
                return None

        st.session_state.user = user
        # Parola alanlarını oturumda bırakmadan formu kapat.
        st.rerun()

    return None
