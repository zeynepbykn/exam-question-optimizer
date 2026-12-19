import streamlit as st


def render_header() -> None:
    """Uygulamanın ortak renklerini ve başlığını göster."""
    st.markdown("""
    <style>
    [data-testid="stMainMenu"], [data-testid="stAppDeployButton"] {display:none;}
    .stApp {background:#f4f7fa; color:#172b4d;}
    [data-testid="stHeader"] {background:transparent;}
    .block-container {max-width:1120px; padding-top:2rem; padding-bottom:3rem;}
    [data-testid="stSidebar"] {
        background:linear-gradient(170deg,#122c44,#174b53); border-right:none;
    }
    [data-testid="stSidebar"] [data-testid="stIconMaterial"] {color:inherit;}
    [data-testid="stSidebarCollapseButton"] button {color:#e1f0f3;}
    .sidebar-brand {color:#9ed5cd; letter-spacing:.15em; font-size:.7rem; font-weight:700;}
    .sidebar-title {color:#fff; font-size:1.55rem; font-weight:750; margin:.4rem 0 1.6rem;}
    .sidebar-profile {display:flex; gap:.8rem; align-items:center; margin-bottom:1.8rem;}
    .sidebar-avatar {
        display:grid; place-items:center; width:44px; height:44px;
        border-radius:14px; background:#b9eadc; color:#123f42; font-weight:750; font-size:1.2rem;
    }
    .sidebar-profile small {display:block; color:#b3cbd6; font-size:.75rem;}
    .sidebar-profile strong {display:block; color:#fff; font-size:1rem;}
    .st-key-main_navigation button {
        justify-content:flex-start; gap:.7rem; min-height:3.6rem; text-align:left;
        border:1px solid rgba(255,255,255,.12); background:rgba(255,255,255,.05);
        color:#e8f0f4; padding:.9rem 1rem; border-radius:12px;
    }
    .st-key-main_navigation button:hover {background:rgba(255,255,255,.12); color:#fff; border-color:#6ab2ac;}
    .st-key-main_navigation button[kind="primary"],
    .st-key-main_navigation button[kind="primary"]:hover {background:#b9eadc; color:#123f42; border-color:#b9eadc;}
    .st-key-main_navigation button:focus-visible {outline:3px solid #7dd3fc; outline-offset:3px;}
    .sidebar-selection {margin:1.5rem 0; padding:1rem; border:1px solid rgba(255,255,255,.16); border-radius:14px;}
    .sidebar-selection strong {display:block; color:#b9eadc; font-size:1.8rem; line-height:1.3;}
    .sidebar-selection span {color:#cee0e7; font-size:.8rem;}
    .st-key-sidebar_logout button {background:transparent; color:#c8dce5; border:1px solid #527780;}
    .st-key-sidebar_logout button:hover {background:rgba(255,255,255,.07); color:#fff; border-color:#a2c7cf;}
    .app-banner {
        background:linear-gradient(115deg,#122c44,#145a61); border-radius:22px;
        padding:2rem 2.2rem; margin-bottom:1.6rem; color:#fff;
        box-shadow:0 12px 30px rgba(18,44,68,.09);
    }
    .app-banner .eyebrow {color:#a9e1d5; font-size:.75rem; font-weight:700; letter-spacing:.16em;}
    .app-banner h1 {color:#fff; font-size:clamp(1.65rem,3vw,2.4rem); line-height:1.2; padding:.55rem 0; margin:0;}
    .app-banner p {color:#d9eaee; font-size:.98rem; margin:.3rem 0 0;}
    [data-testid="stForm"], [data-testid="stVerticalBlockBorderWrapper"] > div {
        border-radius:16px;
    }
    [data-testid="stForm"] {background:#fff; border-color:#dce5ec; padding:1.5rem;}
    [data-testid="stVerticalBlockBorderWrapper"] > div {background:#fff;}
    [data-testid="stMetric"] {
        background:#fff; border:1px solid #dce5ec; border-radius:16px;
        padding:1rem 1.25rem; border-top:3px solid #0f766e;
    }
    [data-testid="stMetricValue"] {color:#0f766e;}
    .stButton button, .stFormSubmitButton button {border-radius:10px; min-height:2.8rem; font-weight:600;}
    button[kind="primary"], button[kind="primaryFormSubmit"] {
        background:#0f766e; color:#fff; border-color:#0f766e;
    }
    button[kind="primary"]:hover, button[kind="primaryFormSubmit"]:hover {background:#115e59; border-color:#115e59; color:#fff;}
    .st-key-experiment_packages button {
        min-height:7rem; border:2px solid #cbdde0; border-radius:18px;
        box-shadow:0 4px 12px rgba(18,44,68,.04); transition:background .15s,border-color .15s;
    }
    .st-key-experiment_packages button p {font-size:1.4rem; font-weight:700;}
    .st-key-experiment_packages button[kind="primary"] {border-color:#0f766e;}
    .st-key-experiment_packages button:focus-visible {outline:3px solid #38bdf8; outline-offset:3px;}
    [data-testid="stTable"] {background:#fff; border-radius:12px; overflow:hidden;}
    h2,h3 {letter-spacing:-.02em;}
    @media(max-width:640px) {
        .block-container {padding-top:1rem;}
        .app-banner {padding:1.3rem; border-radius:16px;}
    }
    </style>
    <section class="app-banner">
      <span class="eyebrow">SINAV PLANLAMA</span>
      <h1>Sınav Sorusu Optimize Edici</h1>
      <p>Sorularını düzenle, kendi havuzundan seç ve sınav paketlerini karşılaştır.</p>
    </section>
    """, unsafe_allow_html=True)
