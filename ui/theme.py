import streamlit as st


def render_header() -> None:
    """Uygulamanın ortak renklerini ve başlığını göster."""
    st.markdown("""
    <style>
    [data-testid="stMainMenu"], [data-testid="stAppDeployButton"] {display:none;}
    .stApp {background:#f4f7fa; color:#172b4d;}
    [data-testid="stHeader"] {background:transparent;}
    .block-container {max-width:1120px; padding-top:2rem; padding-bottom:3rem;}
    [data-testid="stSidebar"] {background:#eaf2f3; border-right:1px solid #d8e5e7;}
    [data-testid="stSidebar"] [role="radiogroup"] {gap:.6rem;}
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        background:#fff; border:1px solid #d3e2e5; border-radius:12px;
        padding:.8rem 1rem; width:100%; transition:border-color .15s;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {border-color:#0f766e;}
    [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
        border-color:#0f766e; background:#dff3ee;
    }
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
