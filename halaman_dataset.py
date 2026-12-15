"""Halaman Dataset - Menampilkan dataset karyawan (Dark Gold Theme)."""
import streamlit as st
import pandas as pd


def render_dataset(df):
    missing = df.isnull().sum().sum()
    pct = round(missing / (len(df) * len(df.columns)) * 100, 1)
    num_cols = df.select_dtypes(include='number').columns.tolist()
    cat_cols = df.select_dtypes(exclude='number').columns.tolist()

    # ── Stat Cards (single HTML block) ─────────────────────
    icon_color = "red" if missing > 0 else "green"
    icon_bi    = "bi-exclamation-triangle-fill" if missing > 0 else "bi-check-circle-fill"

    st.markdown(f"""
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:24px;">
        <div class="stat-card">
            <div class="stat-card-icon gold"><i class="bi bi-file-earmark-text-fill"></i></div>
            <div class="stat-card-body">
                <div class="stat-label">Jumlah Data</div>
                <div class="stat-value">{len(df):,}</div>
                <div class="stat-sub">Baris</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-card-icon blue"><i class="bi bi-columns-gap"></i></div>
            <div class="stat-card-body">
                <div class="stat-label">Jumlah Fitur</div>
                <div class="stat-value">{len(df.columns)}</div>
                <div class="stat-sub">Kolom</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-card-icon {icon_color}"><i class="bi {icon_bi}"></i></div>
            <div class="stat-card-body">
                <div class="stat-label">Missing Value</div>
                <div class="stat-value">{missing:,}</div>
                <div class="stat-sub">{pct}% dari total</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-card-icon purple"><i class="bi bi-type"></i></div>
            <div class="stat-card-body">
                <div class="stat-label">Tipe Kolom</div>
                <div class="stat-value" style="font-size:1rem;padding-top:4px;">{len(num_cols)} / {len(cat_cols)}</div>
                <div class="stat-sub">Numerik / Kategorikal</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Preview Dataset ─────────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-table"></i> Preview Dataset</div>',
                unsafe_allow_html=True)

    col_f1, col_f2, col_f3 = st.columns([2, 2, 1])
    with col_f1:
        dept_filter = st.selectbox(
            "Filter Department",
            ["Semua"] + sorted(df['department'].dropna().unique().tolist()),
            key="dept_filter"
        )
    with col_f2:
        n_rows = st.selectbox(
            "Tampilkan Baris",
            [5, 10, 25, 50, 100],
            index=0,
            key="n_rows"
        )
    with col_f3:
        st.markdown("<br>", unsafe_allow_html=True)
        show_all = st.button("Semua Data", key="show_all_btn", use_container_width=True)

    filtered_df = df.copy()
    if dept_filter != "Semua":
        filtered_df = filtered_df[filtered_df['department'] == dept_filter]

    if show_all:
        st.dataframe(filtered_df, use_container_width=True, height=500)
    else:
        st.dataframe(filtered_df.head(n_rows), use_container_width=True)

    shown = len(filtered_df) if show_all else min(n_rows, len(filtered_df))
    st.caption(f"Menampilkan {shown} dari {len(filtered_df):,} baris data")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Statistik Deskriptif ────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-bar-chart-fill"></i> Statistik Deskriptif</div>',
                unsafe_allow_html=True)
    st.dataframe(df.describe().round(2), use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Info Kolom ──────────────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-info-circle-fill"></i> Informasi Kolom</div>',
                unsafe_allow_html=True)
    col_info = pd.DataFrame({
        'Kolom': df.columns,
        'Tipe Data': df.dtypes.astype(str).values,
        'Non-Null': df.count().values,
        'Null': df.isnull().sum().values,
        'Unique': df.nunique().values,
    })
    st.dataframe(col_info, use_container_width=True, hide_index=True)
