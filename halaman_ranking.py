"""Halaman Hasil & Ranking - Perangkingan karyawan (Dark Gold Theme)."""
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from fuzzy_mamdani import hitung_batch, KRITERIA_LABELS

DARK_BG  = "#111827"
DARK_AX  = "#1a2535"
GRID_CLR = "#1e2d4a"
TEXT_CLR = "#94a3b8"
GOLD     = "#c9a84c"


def render_ranking(df):
    # ── Pengaturan Bobot ─────────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-sliders2"></i> Pengaturan Bobot Kriteria</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        Atur bobot untuk setiap kriteria (skala 1–10). Bobot mempengaruhi skor akhir kelayakan promosi.
        Setelah mengatur bobot, klik <strong>Proses Ranking</strong> untuk menghitung.
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        w_age       = st.number_input("Bobot Usia",          1, 10, 3, key="w_age")
    with col2:
        w_ts        = st.number_input("Bobot Skor Training", 1, 10, 5, key="w_ts")
    with col3:
        w_rating    = st.number_input("Bobot Rating",        1, 10, 5, key="w_rating")
    with col4:
        w_service   = st.number_input("Bobot Lama Kerja",    1, 10, 3, key="w_service")
    with col5:
        w_trainings = st.number_input("Bobot Jml Training",  1, 10, 4, key="w_trainings")

    st.markdown("<br>", unsafe_allow_html=True)

    max_rows = st.selectbox(
        "Jumlah data yang diproses",
        [250, 500, 1000, 5000, len(df)],
        index=0, key="max_proc",
        help="Semakin banyak data, semakin lama waktu pemrosesan."
    )

    col_btn = st.columns([1, 2, 1])[1]
    with col_btn:
        process_btn = st.button("🏆  Proses Ranking", use_container_width=True, key="btn_ranking")

    if process_btn:
        bobot = {
            'age': w_age,
            'avg_training_score': w_ts,
            'previous_year_rating': w_rating,
            'length_of_service': w_service,
            'no_of_trainings': w_trainings,
        }
        subset = df.head(max_rows).copy()
        with st.spinner(f"Memproses {len(subset):,} data karyawan..."):
            results = hitung_batch(subset, bobot)

        result_df = pd.DataFrame(results)
        result_df = result_df.sort_values('skor_kelayakan', ascending=False).reset_index(drop=True)
        result_df.index = result_df.index + 1
        result_df.index.name = 'Ranking'
        st.session_state['ranking_result'] = result_df

    if 'ranking_result' not in st.session_state:
        return

    result_df = st.session_state['ranking_result']

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Summary Metrics (single HTML block) ──────────────────
    total       = len(result_df)
    avg_score   = result_df['skor_kelayakan'].mean()
    max_score   = result_df['skor_kelayakan'].max()
    layak_count = len(result_df[result_df['kategori'] == 'Layak Dipromosikan'])
    layak_pct   = round(layak_count / total * 100, 1)

    st.markdown(f"""
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:24px;">
        <div class="stat-card">
            <div class="stat-card-icon gold"><i class="bi bi-people-fill"></i></div>
            <div class="stat-card-body">
                <div class="stat-label">Total Karyawan</div>
                <div class="stat-value">{total:,}</div>
                <div class="stat-sub">Diproses</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-card-icon blue"><i class="bi bi-bar-chart-fill"></i></div>
            <div class="stat-card-body">
                <div class="stat-label">Rata-rata Skor</div>
                <div class="stat-value">{avg_score:.1f}</div>
                <div class="stat-sub">dari 100</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-card-icon gold"><i class="bi bi-trophy-fill"></i></div>
            <div class="stat-card-body">
                <div class="stat-label">Skor Tertinggi</div>
                <div class="stat-value">{max_score:.1f}</div>
                <div class="stat-sub">Rank #1</div>
            </div>
        </div>
        <div class="stat-card">
            <div class="stat-card-icon green"><i class="bi bi-check-circle-fill"></i></div>
            <div class="stat-card-body">
                <div class="stat-label">Layak Promosi</div>
                <div class="stat-value">{layak_count:,}</div>
                <div class="stat-sub">{layak_pct}% dari total</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Top 10 & Donut Chart ─────────────────────────────────
    col_table, col_pie = st.columns([3, 2])

    with col_table:
        st.markdown('<div class="section-header"><i class="bi bi-trophy-fill"></i> Top 10 Karyawan</div>',
                    unsafe_allow_html=True)
        top10 = result_df.head(10)[['employee_id', 'department', 'skor_kelayakan', 'kategori']].copy()
        top10 = top10.reset_index()
        top10.columns = ['Ranking', 'Employee ID', 'Department', 'Skor Kelayakan', 'Kategori']
        st.dataframe(top10, use_container_width=True, hide_index=True)

    with col_pie:
        st.markdown('<div class="section-header"><i class="bi bi-pie-chart-fill"></i> Distribusi Kategori</div>',
                    unsafe_allow_html=True)

        cat_counts = result_df['kategori'].value_counts()
        colors_pie = []
        for cat in cat_counts.index:
            if cat == 'Layak Dipromosikan':
                colors_pie.append("#22c55e")
            elif cat == 'Dipertimbangkan':
                colors_pie.append("#f59e0b")
            else:
                colors_pie.append("#ef4444")

        fig, ax = plt.subplots(figsize=(5, 4))
        fig.patch.set_facecolor(DARK_BG)
        ax.set_facecolor(DARK_BG)

        wedges, texts, autotexts = ax.pie(
            cat_counts.values,
            labels=None,
            colors=colors_pie,
            autopct=lambda p: f'{p:.1f}%',
            startangle=90,
            pctdistance=0.75,
            wedgeprops=dict(width=0.55, edgecolor=DARK_BG, linewidth=2)
        )
        for t in autotexts:
            t.set_fontweight('bold')
            t.set_fontsize(9)
            t.set_color("#f1f5f9")

        ax.legend(
            wedges,
            [f"{k}  ({v})" for k, v in zip(cat_counts.index, cat_counts.values)],
            loc="lower center", bbox_to_anchor=(0.5, -0.18),
            fontsize=8, facecolor=DARK_BG, edgecolor=GRID_CLR, labelcolor=TEXT_CLR,
            ncol=1
        )
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Full Ranking Table ───────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-table"></i> Tabel Lengkap Perangkingan</div>',
                unsafe_allow_html=True)

    display_df = result_df.reset_index()
    display_df.columns = [
        'Ranking', 'Employee ID', 'Department', 'Usia',
        'Skor Training', 'Rating', 'Lama Kerja',
        'Jml Training', 'Skor Kelayakan', 'Kategori'
    ]
    st.dataframe(display_df, use_container_width=True, height=420, hide_index=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_dl = st.columns([1, 2, 1])[1]
    with col_dl:
        csv_data = display_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="⬇️  Download Hasil (CSV)",
            data=csv_data,
            file_name="hasil_ranking_promosi.csv",
            mime="text/csv",
            use_container_width=True
        )
