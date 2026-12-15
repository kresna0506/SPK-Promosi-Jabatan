"""Halaman Fuzzy Mamdani - Input kriteria dan visualisasi MF (Dark Gold Theme)."""
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
from fuzzy_mamdani import (
    trimf, MF_PARAMS, MF_OUTPUT, KRITERIA_LABELS, KRITERIA_RANGES, hitung_skor_karyawan
)

# ── Dark palette untuk matplotlib ──────────────────────────
DARK_BG   = "#111827"
DARK_AX   = "#1a2535"
GRID_CLR  = "#1e2d4a"
TEXT_CLR  = "#94a3b8"
GOLD      = "#c9a84c"
MF_COLORS = ["#ef4444", "#f59e0b", "#22c55e"]


def _apply_dark_style(fig, ax):
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_AX)
    ax.tick_params(colors=TEXT_CLR, labelsize=8)
    ax.xaxis.label.set_color(TEXT_CLR)
    ax.yaxis.label.set_color(TEXT_CLR)
    ax.title.set_color("#e2e8f0")
    for spine in ax.spines.values():
        spine.set_edgecolor(GRID_CLR)
    ax.grid(True, color=GRID_CLR, linewidth=0.6, alpha=0.8)


def plot_membership_functions(var_name, input_val=None):
    params = MF_PARAMS[var_name]
    lo, hi = KRITERIA_RANGES[var_name]
    x = np.linspace(lo, hi, 300)

    fig, ax = plt.subplots(figsize=(5, 2.5))
    _apply_dark_style(fig, ax)

    for (name, p), color in zip(params.items(), MF_COLORS):
        y = trimf(x, p)
        ax.plot(x, y, linewidth=2, label=name, color=color)
        ax.fill_between(x, y, alpha=0.18, color=color)

    if input_val is not None:
        ax.axvline(x=input_val, color=GOLD, linestyle='--', linewidth=2, alpha=0.9)
        ax.text(input_val, 1.05, f'{input_val}', ha='center', fontsize=8,
                fontweight='bold', color=GOLD)

    ax.set_title(KRITERIA_LABELS[var_name], fontsize=10, fontweight='bold', pad=6)
    ax.set_ylim(-0.05, 1.2)
    ax.set_xlabel('Nilai', fontsize=8)
    ax.set_ylabel('Derajat (μ)', fontsize=8)
    legend = ax.legend(loc='upper right', fontsize=7,
                       facecolor=DARK_BG, edgecolor=GRID_CLR, labelcolor=TEXT_CLR)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    fig.tight_layout(pad=0.8)
    return fig


def plot_output_mf():
    x = np.linspace(0, 100, 300)
    params = MF_OUTPUT['promosi']

    fig, ax = plt.subplots(figsize=(5, 2.5))
    _apply_dark_style(fig, ax)

    for (name, p), color in zip(params.items(), MF_COLORS):
        y = trimf(x, p)
        ax.plot(x, y, linewidth=2, label=name, color=color)
        ax.fill_between(x, y, alpha=0.18, color=color)

    ax.set_title('Kelayakan Promosi (Output)', fontsize=10, fontweight='bold', pad=6)
    ax.set_ylim(-0.05, 1.2)
    ax.set_xlabel('Skor', fontsize=8)
    ax.set_ylabel('Derajat (μ)', fontsize=8)
    ax.legend(loc='upper right', fontsize=7,
              facecolor=DARK_BG, edgecolor=GRID_CLR, labelcolor=TEXT_CLR)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    fig.tight_layout(pad=0.8)
    return fig


def render_fuzzy():
    col_input, col_chart = st.columns([1, 2])

    with col_input:
        st.markdown('<div class="section-header"><i class="bi bi-sliders"></i> Input Nilai Karyawan</div>',
                    unsafe_allow_html=True)

        age           = st.slider("🎂 Usia (Age)", 20, 60, 30, key="fm_age")
        training_score = st.slider("📊 Training Score", 0, 100, 70, key="fm_ts")
        rating        = st.slider("⭐ Performance Rating", 1.0, 5.0, 4.0, 0.5, key="fm_rating")
        service       = st.slider("🕐 Lama Bekerja (Tahun)", 1, 40, 5, key="fm_service")
        trainings     = st.slider("📚 Jumlah Training", 1, 10, 2, key="fm_trainings")

        st.markdown("<br>", unsafe_allow_html=True)
        calc_btn = st.button("⚡  Hitung Kelayakan", use_container_width=True, key="btn_hitung_fuzzy")

    with col_chart:
        st.markdown('<div class="section-header"><i class="bi bi-graph-up"></i> Fungsi Keanggotaan</div>',
                    unsafe_allow_html=True)

        inputs = {
            'age': age,
            'avg_training_score': training_score,
            'previous_year_rating': rating,
            'length_of_service': service,
            'no_of_trainings': trainings,
        }

        chart_col1, chart_col2 = st.columns(2)
        var_keys = list(MF_PARAMS.keys())

        for i, var in enumerate(var_keys):
            target_col = chart_col1 if i % 2 == 0 else chart_col2
            with target_col:
                fig = plot_membership_functions(var, inputs[var])
                st.pyplot(fig, use_container_width=True)
                plt.close(fig)

        with chart_col1:
            fig = plot_output_mf()
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

    # ── Hasil Perhitungan ────────────────────────────────────
    if calc_btn:
        st.markdown("<hr>", unsafe_allow_html=True)
        result = hitung_skor_karyawan(inputs)
        st.session_state['fuzzy_result'] = result
        st.session_state['fuzzy_inputs'] = inputs

        st.markdown('<div class="section-header"><i class="bi bi-check2-circle"></i> Hasil Perhitungan</div>',
                    unsafe_allow_html=True)

        col_r1, col_r2 = st.columns(2)
        with col_r1:
            st.metric("Skor Kelayakan", f"{result['score']} / 100")
        with col_r2:
            st.metric("Status Kelayakan", result['kategori'])

        kategori = result['kategori']
        if kategori == "Layak Dipromosikan":
            badge = "badge-layak"
            icon = "bi-check-circle-fill"
        elif kategori == "Dipertimbangkan":
            badge = "badge-pertimbang"
            icon = "bi-dash-circle-fill"
        else:
            badge = "badge-tidak"
            icon = "bi-x-circle-fill"

        st.markdown(f"""
        <div class="info-box" style="margin-top:12px;">
            <i class="bi {icon}"></i>&nbsp;
            Skor <strong>{result['score']}</strong> — Status: <span class="{badge}">{kategori}</span><br>
            <small>Buka halaman <strong>Proses Perhitungan</strong> untuk melihat detail langkah-langkah.</small>
        </div>
        """, unsafe_allow_html=True)