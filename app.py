"""
Sistem Penentuan Karyawan yang Layak Mendapat Promosi Jabatan
Menggunakan Metode Fuzzy Mamdani - Streamlit GUI
"""
import streamlit as st
import pandas as pd
import numpy as np

# Page config
st.set_page_config(
    page_title="Sistem Promosi Karyawan",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CUSTOM CSS STYLING — DARK GOLD THEME
# ============================================================
st.markdown("""
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
<style>
    /* ── Google Font ─────────────────────────────────────── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ── Global Reset ────────────────────────────────────── */
    html, body, .stApp {
        font-family: 'Inter', sans-serif;
        background-color: #0a0e1a !important;
        color: #e2e8f0 !important;
    }

    /* ── Hide Streamlit chrome ───────────────────────────── */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header[data-testid="stHeader"] {display: none;}
    .block-container {
        padding-top: 0 !important;
        padding-bottom: 2rem;
    }

    /* ── Sidebar ─────────────────────────────────────────── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #060b18 0%, #0d1526 60%, #070c1a 100%);
        border-right: 1px solid #1e2d4a;
        width: 230px !important;
    }
    section[data-testid="stSidebar"] * {
        color: #c8d6e5 !important;
    }
    section[data-testid="stSidebar"] .stRadio label {
        font-size: 14px;
        padding: 6px 0;
        cursor: pointer;
        transition: color 0.2s;
    }
    section[data-testid="stSidebar"] .stRadio label:hover {
        color: #e8c87a !important;
    }

    /* ── Topbar ──────────────────────────────────────────── */
    .topbar {
        background: #0d1526;
        border-bottom: 1px solid #1e2d4a;
        padding: 12px 28px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin: -1rem -1rem 1.5rem -1rem;
        position: sticky;
        top: 0;
        z-index: 999;
    }
    .topbar-left {
        display: flex;
        align-items: center;
        gap: 12px;
    }
    .topbar-left .hamburger {
        font-size: 20px;
        color: #94a3b8;
        cursor: pointer;
    }
    .topbar-search {
        display: flex;
        align-items: center;
        background: #111827;
        border: 1px solid #1e2d4a;
        border-radius: 8px;
        padding: 6px 14px;
        gap: 8px;
        min-width: 280px;
    }
    .topbar-search input {
        background: transparent;
        border: none;
        outline: none;
        color: #94a3b8;
        font-size: 13px;
        width: 100%;
        font-family: 'Inter', sans-serif;
    }
    .topbar-search i { color: #64748b; font-size: 14px; }
    .topbar-right {
        display: flex;
        align-items: center;
        gap: 20px;
    }
    .topbar-icon {
        font-size: 18px;
        color: #64748b;
        cursor: pointer;
        position: relative;
    }
    .topbar-icon .badge {
        position: absolute;
        top: -4px; right: -4px;
        background: #f59e0b;
        color: #0a0e1a;
        font-size: 9px;
        font-weight: 700;
        border-radius: 50%;
        width: 14px; height: 14px;
        display: flex; align-items: center; justify-content: center;
    }
    .topbar-profile {
        display: flex;
        align-items: center;
        gap: 10px;
        cursor: pointer;
    }
    .topbar-avatar {
        width: 36px; height: 36px;
        border-radius: 50%;
        background: linear-gradient(135deg, #c9a84c, #e8c87a);
        display: flex; align-items: center; justify-content: center;
        font-weight: 700; font-size: 14px;
        color: #0a0e1a;
    }
    .topbar-profile-info .name {
        font-size: 13px; font-weight: 600;
        color: #e2e8f0;
    }
    .topbar-profile-info .role {
        font-size: 11px; color: #64748b;
    }

    /* ── Sidebar Logo ────────────────────────────────────── */
    .sidebar-logo {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 18px 16px 12px;
        border-bottom: 1px solid #1e2d4a;
        margin-bottom: 8px;
    }
    .sidebar-logo-icon {
        width: 42px; height: 42px;
        background: linear-gradient(135deg, #c9a84c, #e8c87a);
        border-radius: 10px;
        display: flex; align-items: center; justify-content: center;
        font-size: 20px;
        color: #0a0e1a;
        flex-shrink: 0;
    }
    .sidebar-logo-text .title {
        font-size: 13px;
        font-weight: 700;
        color: #e8c87a !important;
        line-height: 1.2;
    }
    .sidebar-logo-text .subtitle {
        font-size: 10px;
        color: #64748b !important;
    }
    .sidebar-nav-label {
        font-size: 10px;
        font-weight: 600;
        color: #475569 !important;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        padding: 12px 16px 4px;
    }
    .sidebar-footer {
        padding: 16px;
        border-top: 1px solid #1e2d4a;
        margin-top: 12px;
    }
    .sidebar-footer-trophy {
        text-align: center;
    }
    .sidebar-footer-trophy .trophy-icon {
        font-size: 48px;
        color: #c9a84c;
        display: block;
    }
    .sidebar-footer-trophy p {
        font-size: 11px !important;
        color: #c9a84c !important;
        font-weight: 600;
        margin-top: 4px;
        text-align: center;
    }

    /* ── Main content background ─────────────────────────── */
    .main .block-container {
        background: transparent;
    }

    /* ── Page Title ──────────────────────────────────────── */
    .page-title {
        font-size: 2rem;
        font-weight: 800;
        color: #f1f5f9;
        margin-bottom: 2px;
    }
    .page-subtitle {
        font-size: 0.85rem;
        color: #64748b;
        margin-bottom: 1.5rem;
    }

    /* ── Section Header ──────────────────────────────────── */
    .section-header {
        color: #e2e8f0;
        font-size: 1.1rem;
        font-weight: 700;
        border-bottom: 2px solid #c9a84c;
        padding-bottom: 8px;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* ── Stat Cards ──────────────────────────────────────── */
    .stat-card {
        background: #111827;
        border: 1px solid #1e2d4a;
        border-radius: 12px;
        padding: 18px 20px;
        display: flex;
        align-items: center;
        gap: 16px;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .stat-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(0,0,0,0.3);
    }
    .stat-card-icon {
        width: 52px; height: 52px;
        border-radius: 12px;
        display: flex; align-items: center; justify-content: center;
        font-size: 24px;
        flex-shrink: 0;
    }
    .stat-card-icon.gold   { background: rgba(201,168,76,0.15); color: #c9a84c; }
    .stat-card-icon.green  { background: rgba(34,197,94,0.15);  color: #22c55e; }
    .stat-card-icon.red    { background: rgba(239,68,68,0.15);  color: #ef4444; }
    .stat-card-icon.blue   { background: rgba(59,130,246,0.15); color: #60a5fa; }
    .stat-card-icon.purple { background: rgba(168,85,247,0.15); color: #a855f7; }
    .stat-card-body .stat-label {
        font-size: 12px;
        color: #94a3b8;
        font-weight: 500;
        margin-bottom: 4px;
    }
    .stat-card-body .stat-value {
        font-size: 1.8rem;
        font-weight: 800;
        color: #f1f5f9;
        line-height: 1;
    }
    .stat-card-body .stat-sub {
        font-size: 11px;
        color: #c9a84c;
        margin-top: 2px;
    }

    /* ── Info Box ────────────────────────────────────────── */
    .info-box {
        background: #111827;
        border-left: 4px solid #c9a84c;
        border-radius: 8px;
        padding: 18px 20px;
        margin: 12px 0;
        color: #cbd5e1;
        line-height: 1.7;
        font-size: 0.9rem;
    }

    /* ── Content Card ────────────────────────────────────── */
    .content-card {
        background: #111827;
        border: 1px solid #1e2d4a;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
    }
    .content-card-header {
        font-size: 1rem;
        font-weight: 700;
        color: #e2e8f0;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .content-card-header i { color: #c9a84c; }

    /* ── Badges ──────────────────────────────────────────── */
    .badge-layak {
        background: rgba(34,197,94,0.15);
        color: #22c55e;
        border: 1px solid rgba(34,197,94,0.3);
        padding: 3px 12px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.78rem;
    }
    .badge-pertimbang {
        background: rgba(245,158,11,0.15);
        color: #f59e0b;
        border: 1px solid rgba(245,158,11,0.3);
        padding: 3px 12px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.78rem;
    }
    .badge-tidak {
        background: rgba(239,68,68,0.15);
        color: #ef4444;
        border: 1px solid rgba(239,68,68,0.3);
        padding: 3px 12px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.78rem;
    }

    /* ── Buttons ─────────────────────────────────────────── */
    .stButton > button {
        background: linear-gradient(135deg, #c9a84c 0%, #e8c87a 100%);
        color: #0a0e1a !important;
        border: none;
        border-radius: 10px;
        padding: 12px 30px;
        font-weight: 700;
        font-size: 0.95rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(201,168,76,0.3);
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(201,168,76,0.4);
        background: linear-gradient(135deg, #e8c87a 0%, #f5d98a 100%);
        color: #0a0e1a !important;
    }
    .stButton > button:active {
        transform: translateY(0);
    }

    /* ── Download Button ─────────────────────────────────── */
    .stDownloadButton > button {
        background: #111827;
        color: #c9a84c !important;
        border: 1px solid #c9a84c;
        border-radius: 10px;
        padding: 10px 24px;
        font-weight: 600;
        font-size: 0.9rem;
        transition: all 0.3s;
    }
    .stDownloadButton > button:hover {
        background: rgba(201,168,76,0.1);
    }

    /* ── Metric (Streamlit native) ───────────────────────── */
    div[data-testid="stMetric"] {
        background: #111827;
        border: 1px solid #1e2d4a;
        border-radius: 12px;
        padding: 16px 20px;
    }
    div[data-testid="stMetric"] label {
        color: #94a3b8 !important;
        font-weight: 500;
        font-size: 13px;
    }
    div[data-testid="stMetricValue"] {
        color: #f1f5f9 !important;
        font-weight: 700 !important;
    }

    /* ── Selectbox / Inputs ──────────────────────────────── */
    .stSelectbox > div > div,
    .stNumberInput > div > div {
        background: #111827 !important;
        border-color: #1e2d4a !important;
        color: #e2e8f0 !important;
    }
    .stTextInput > div > div > input {
        background: #111827 !important;
        border-color: #1e2d4a !important;
        color: #e2e8f0 !important;
    }

    /* ── Slider ──────────────────────────────────────────── */
    .stSlider [data-baseweb="slider"] {
        margin-top: 0;
    }
    .stSlider [data-testid="stThumbValue"] {
        color: #c9a84c !important;
        font-weight: 600;
    }

    /* ── DataFrame / Table ───────────────────────────────── */
    .stDataFrame {
        border-radius: 10px;
        overflow: hidden;
    }
    .stDataFrame [data-testid="stDataFrameResizable"] {
        background: #111827;
    }

    /* ── Tabs ────────────────────────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {
        background: #111827;
        border-radius: 10px 10px 0 0;
        gap: 4px;
        padding: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 8px 18px;
        color: #94a3b8 !important;
        font-weight: 600;
        font-size: 14px;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #c9a84c, #e8c87a) !important;
        color: #0a0e1a !important;
    }

    /* ── Spinner ─────────────────────────────────────────── */
    .stSpinner > div {
        border-top-color: #c9a84c !important;
    }

    /* ── Profil card ─────────────────────────────────────── */
    .profil-card {
        background: #111827;
        border: 1px solid #1e2d4a;
        border-radius: 12px;
        padding: 24px;
        margin-bottom: 14px;
        color: #cbd5e1;
    }
    .profil-card strong, .profil-card b {
        color: #e8c87a;
    }

    /* ── Divider ─────────────────────────────────────────── */
    hr {
        border-color: #1e2d4a !important;
        margin: 1.2rem 0 !important;
    }

    /* ── Alert / Info ────────────────────────────────────── */
    .stAlert {
        background: #111827 !important;
        border-radius: 10px;
        border-color: #1e2d4a !important;
    }

    /* ── Step card ───────────────────────────────────────── */
    .step-card {
        background: #111827;
        border: 1px solid #1e2d4a;
        border-radius: 12px;
        padding: 18px 14px;
        text-align: center;
        transition: transform 0.2s, border-color 0.2s;
        min-height: 160px;
    }
    .step-card:hover {
        transform: translateY(-3px);
        border-color: #c9a84c;
    }
    .step-card .step-num {
        font-size: 2rem;
        color: #c9a84c;
        font-weight: 800;
        line-height: 1;
    }
    .step-card .step-title {
        font-size: 0.9rem;
        font-weight: 700;
        color: #e2e8f0;
        margin: 8px 0 6px;
    }
    .step-card .step-desc {
        font-size: 0.72rem;
        color: #64748b;
        line-height: 1.5;
    }

    /* ── Caption / small text ────────────────────────────── */
    .stCaption, small, caption {
        color: #64748b !important;
    }

    /* ── Main title (center) ─────────────────────────────── */
    .main-title {
        font-size: 1.8rem;
        font-weight: 800;
        color: #f1f5f9;
        margin-bottom: 4px;
        text-align: center;
    }
    .sub-title {
        text-align: center;
        color: #64748b;
        font-size: 0.9rem;
        margin-bottom: 20px;
    }

    /* ── Scrollbar ───────────────────────────────────────── */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #0a0e1a; }
    ::-webkit-scrollbar-thumb { background: #1e2d4a; border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: #c9a84c; }
</style>
""", unsafe_allow_html=True)


# ============================================================
# LOAD DATA
# ============================================================
@st.cache_data
def load_data():
    df = pd.read_csv("train.csv")
    return df

df = load_data()


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================
PAGE_OPTIONS = ["Beranda", "Dataset", "Fuzzy Mamdani",
                "Proses Perhitungan", "Hasil & Ranking", "Profil Kelompok"]

MENU_ICONS = {
    "Beranda":            "bi-house-fill",
    "Dataset":            "bi-database-fill",
    "Fuzzy Mamdani":      "bi-sliders",
    "Proses Perhitungan": "bi-gear-fill",
    "Hasil & Ranking":    "bi-trophy-fill",
    "Profil Kelompok":    "bi-people-fill",
}

# Handle navigation from buttons
if 'nav_to' in st.session_state:
    target = st.session_state.pop('nav_to')
    target_map = {'dataset': 1, 'fuzzy': 2, 'proses': 3, 'ranking': 4, 'profil': 5}
    if target in target_map:
        st.session_state['nav_radio'] = PAGE_OPTIONS[target_map[target]]

with st.sidebar:
    # Logo
    st.markdown("""
    <div class="sidebar-logo">
        <div class="sidebar-logo-icon"><i class="bi bi-shield-fill-check"></i></div>
        <div class="sidebar-logo-text">
            <div class="title">SISTEM PROMOSI</div>
            <div class="subtitle">KARYAWAN</div>
        </div>
    </div>
    <div class="sidebar-nav-label">NAVIGASI UTAMA</div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigasi",
        PAGE_OPTIONS,
        label_visibility="collapsed",
        key="nav_radio",
        format_func=lambda x: f"  {x}"
    )

    # Footer trophy
    st.markdown("""
    <div class="sidebar-footer">
        <div class="sidebar-footer-trophy">
            <i class="bi bi-trophy-fill trophy-icon"></i>
            <p>Promosi Adil<br>Kinerja Diakui</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# TOPBAR
# ============================================================
PAGE_SUBTITLES = {
    "Beranda":            "Ringkasan Sistem Penentuan Karyawan Layak Promosi Jabatan",
    "Dataset":            "Eksplorasi dan Analisis Data Karyawan",
    "Fuzzy Mamdani":      "Input Kriteria & Visualisasi Fungsi Keanggotaan",
    "Proses Perhitungan": "Detail Langkah Perhitungan Fuzzy Mamdani",
    "Hasil & Ranking":    "Perangkingan Karyawan Berdasarkan Skor Kelayakan",
    "Profil Kelompok":    "Informasi Proyek dan Anggota Kelompok",
}

st.markdown(f"""
<div class="topbar">
    <div class="topbar-left">
        <span class="hamburger"><i class="bi bi-list"></i></span>
        <div>
            <div style="font-size:1.4rem;font-weight:800;color:#f1f5f9;">{page}</div>
            <div style="font-size:0.78rem;color:#64748b;">{PAGE_SUBTITLES.get(page,'')}</div>
        </div>
    </div>
    <div class="topbar-right">
        <div class="topbar-icon">
            <i class="bi bi-bell-fill"></i>
            <span class="badge">3</span>
        </div>
        <div class="topbar-profile">
            <div class="topbar-avatar">A</div>
            <div class="topbar-profile-info">
                <div class="name">Admin</div>
                <div class="role">Administrator</div>
            </div>
            <i class="bi bi-chevron-down" style="color:#64748b;font-size:12px;"></i>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# ============================================================
# IMPORT PAGE MODULES
# ============================================================
from halaman_beranda import render_beranda
from halaman_dataset import render_dataset
from halaman_fuzzy import render_fuzzy
from halaman_proses import render_proses
from halaman_ranking import render_ranking
from halaman_profil import render_profil

# ============================================================
# PAGE ROUTING
# ============================================================
if page == "Beranda":
    render_beranda(df)
elif page == "Dataset":
    render_dataset(df)
elif page == "Fuzzy Mamdani":
    render_fuzzy()
elif page == "Proses Perhitungan":
    render_proses()
elif page == "Hasil & Ranking":
    render_ranking(df)
elif page == "Profil Kelompok":
    render_profil()
