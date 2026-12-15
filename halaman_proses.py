"""Halaman Proses Perhitungan - Detail langkah Fuzzy Mamdani (Dark Gold Theme)."""
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from fuzzy_mamdani import (
    trimf, MF_PARAMS, MF_OUTPUT, KRITERIA_LABELS,
    fuzzifikasi, inferensi, agregasi, defuzzifikasi, get_kategori, RULES
)

DARK_BG  = "#111827"
DARK_AX  = "#1a2535"
GRID_CLR = "#1e2d4a"
TEXT_CLR = "#94a3b8"
GOLD     = "#c9a84c"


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


def plot_agregasi(aggregated):
    x = np.linspace(0, 100, 500)
    combined = np.zeros(500)
    colors_map = {'Rendah': '#ef4444', 'Sedang': '#f59e0b', 'Tinggi': '#22c55e'}

    fig, ax = plt.subplots(figsize=(7, 3.5))
    _apply_dark_style(fig, ax)

    for set_name, strength in aggregated.items():
        if strength > 0:
            mf = trimf(x, MF_OUTPUT['promosi'][set_name])
            clipped = np.minimum(mf, strength)
            combined = np.maximum(combined, clipped)
            color = colors_map[set_name]
            ax.fill_between(x, clipped, alpha=0.35, color=color,
                            label=f'{set_name}  (α={strength:.3f})')
            ax.plot(x, clipped, linewidth=1.5, color=color)

    if np.sum(combined) > 0:
        centroid = np.sum(x * combined) / np.sum(combined)
        ax.axvline(x=centroid, color=GOLD, linestyle='--', linewidth=2)
        ax.text(centroid + 1, max(aggregated.values()) * 0.8 + 0.05,
                f'Centroid = {centroid:.2f}',
                fontsize=9, fontweight='bold', color=GOLD)

    ax.set_title('Agregasi Output & Defuzzifikasi (Centroid)', fontsize=10, fontweight='bold', pad=8)
    ax.set_xlabel('Skor Kelayakan', fontsize=8)
    ax.set_ylabel('Derajat (μ)', fontsize=8)
    ax.legend(fontsize=8, facecolor=DARK_BG, edgecolor=GRID_CLR, labelcolor=TEXT_CLR)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    fig.tight_layout(pad=0.8)
    return fig


def render_proses():
    if 'fuzzy_result' not in st.session_state:
        st.markdown("""
        <div class="info-box" style="border-left-color:#f59e0b;">
            <i class="bi bi-exclamation-triangle-fill" style="color:#f59e0b;"></i>
            &nbsp;Belum ada data perhitungan. Silakan masukkan nilai di halaman
            <strong>Fuzzy Mamdani</strong> terlebih dahulu dan klik tombol
            <strong>Hitung Kelayakan</strong>.
        </div>
        """, unsafe_allow_html=True)
        return

    result     = st.session_state['fuzzy_result']
    inputs     = st.session_state['fuzzy_inputs']
    fuzz_vals  = result['fuzzifikasi']
    rule_results = result['rule_results']
    agg        = result['agregasi']
    score      = result['score']
    kategori   = result['kategori']

    # ── STEP 1: FUZZIFIKASI ──────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-1-circle-fill"></i> Step 1 — Fuzzifikasi</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="content-card"><div class="content-card-header"><i class="bi bi-input-cursor-text"></i> Nilai Input Crisp</div>', unsafe_allow_html=True)
        input_df = pd.DataFrame(
            [(KRITERIA_LABELS[k], v) for k, v in inputs.items()],
            columns=['Kriteria', 'Nilai']
        )
        st.dataframe(input_df, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="content-card"><div class="content-card-header"><i class="bi bi-activity"></i> Derajat Keanggotaan</div>', unsafe_allow_html=True)
        fuzz_rows = []
        for var, sets in fuzz_vals.items():
            for set_name, degree in sets.items():
                fuzz_rows.append({
                    'Kriteria': KRITERIA_LABELS.get(var, var),
                    'Himpunan Fuzzy': set_name,
                    'Derajat (μ)': round(degree, 4)
                })
        st.dataframe(pd.DataFrame(fuzz_rows), use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── STEP 2: RULE BASE ────────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-2-circle-fill"></i> Step 2 — Rule Base (Aturan IF-THEN)</div>',
                unsafe_allow_html=True)

    rule_data = [{'No': r['id'], 'Aturan': r['desc']} for r in RULES]
    st.dataframe(pd.DataFrame(rule_data), use_container_width=True, hide_index=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── STEP 3: INFERENSI ────────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-3-circle-fill"></i> Step 3 — Inferensi (MIN)</div>',
                unsafe_allow_html=True)

    inf_data = [{
        'Rule': f"Rule {r['id']}",
        'Aturan': r['desc'],
        'α (Firing Strength)': round(r['firing_strength'], 4),
        'Output': r['output'],
    } for r in rule_results]
    st.dataframe(pd.DataFrame(inf_data), use_container_width=True, hide_index=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── STEP 4: AGREGASI ─────────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-4-circle-fill"></i> Step 4 — Agregasi (MAX)</div>',
                unsafe_allow_html=True)

    col_agg1, col_agg2 = st.columns([1, 2])
    with col_agg1:
        st.markdown('<div class="content-card"><div class="content-card-header"><i class="bi bi-layers-fill"></i> Hasil per Output Set</div>', unsafe_allow_html=True)
        agg_df = pd.DataFrame(
            [(k, round(v, 4)) for k, v in agg.items()],
            columns=['Output Set', 'MAX α']
        )
        st.dataframe(agg_df, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_agg2:
        fig = plot_agregasi(agg)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── STEP 5: DEFUZZIFIKASI ────────────────────────────────
    st.markdown('<div class="section-header"><i class="bi bi-5-circle-fill"></i> Step 5 — Defuzzifikasi (Centroid)</div>',
                unsafe_allow_html=True)

    if kategori == "Layak Dipromosikan":
        badge, bicon = "badge-layak", "bi-check-circle-fill"
    elif kategori == "Dipertimbangkan":
        badge, bicon = "badge-pertimbang", "bi-dash-circle-fill"
    else:
        badge, bicon = "badge-tidak", "bi-x-circle-fill"

    col_d1, col_d2 = st.columns(2)
    with col_d1:
        st.metric("Nilai Akhir Crisp (Centroid)", f"{score} / 100")
    with col_d2:
        st.metric("Status Kelayakan", kategori)

    st.markdown(f"""
    <div class="info-box" style="margin-top:12px;">
        <i class="bi {bicon}"></i>&nbsp;
        Skor defuzzifikasi: <strong>{score}</strong> — Kategori:
        <span class="{badge}">&nbsp;{kategori}&nbsp;</span>
    </div>
    """, unsafe_allow_html=True)