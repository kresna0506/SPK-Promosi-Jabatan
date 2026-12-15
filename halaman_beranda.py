"""Halaman Beranda - Home page dengan deskripsi sistem (Dark Gold Theme)."""
import streamlit as st


def render_beranda(df):
    total = len(df)
    fitur = len(df.columns)

    # ── Stat Cards ──────────────────────────────────────────
    st.markdown(f"""
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:24px;">
        <div style="background:#111827;border:1px solid #1e2d4a;border-radius:12px;padding:18px 20px;
                    display:flex;align-items:center;gap:16px;">
            <div style="width:52px;height:52px;border-radius:12px;background:rgba(201,168,76,0.15);
                        color:#c9a84c;display:flex;align-items:center;justify-content:center;font-size:24px;flex-shrink:0;">
                <i class="bi bi-people-fill"></i></div>
            <div>
                <div style="font-size:12px;color:#94a3b8;font-weight:500;margin-bottom:4px;">Total Data Karyawan</div>
                <div style="font-size:1.8rem;font-weight:800;color:#f1f5f9;line-height:1;">{total:,}</div>
                <div style="font-size:11px;color:#c9a84c;margin-top:2px;">Orang</div>
            </div>
        </div>
        <div style="background:#111827;border:1px solid #1e2d4a;border-radius:12px;padding:18px 20px;
                    display:flex;align-items:center;gap:16px;">
            <div style="width:52px;height:52px;border-radius:12px;background:rgba(59,130,246,0.15);
                        color:#60a5fa;display:flex;align-items:center;justify-content:center;font-size:24px;flex-shrink:0;">
                <i class="bi bi-file-earmark-text-fill"></i></div>
            <div>
                <div style="font-size:12px;color:#94a3b8;font-weight:500;margin-bottom:4px;">Total Fitur Dataset</div>
                <div style="font-size:1.8rem;font-weight:800;color:#f1f5f9;line-height:1;">{fitur}</div>
                <div style="font-size:11px;color:#c9a84c;margin-top:2px;">Kolom</div>
            </div>
        </div>
        <div style="background:#111827;border:1px solid #1e2d4a;border-radius:12px;padding:18px 20px;
                    display:flex;align-items:center;gap:16px;">
            <div style="width:52px;height:52px;border-radius:12px;background:rgba(168,85,247,0.15);
                        color:#a855f7;display:flex;align-items:center;justify-content:center;font-size:24px;flex-shrink:0;">
                <i class="bi bi-diagram-3-fill"></i></div>
            <div>
                <div style="font-size:12px;color:#94a3b8;font-weight:500;margin-bottom:4px;">Metode SPK</div>
                <div style="font-size:1.1rem;font-weight:800;color:#f1f5f9;padding-top:4px;">Fuzzy Mamdani</div>
                <div style="font-size:11px;color:#c9a84c;margin-top:2px;">Inferensi Fuzzy</div>
            </div>
        </div>
        <div style="background:#111827;border:1px solid #1e2d4a;border-radius:12px;padding:18px 20px;
                    display:flex;align-items:center;gap:16px;">
            <div style="width:52px;height:52px;border-radius:12px;background:rgba(34,197,94,0.15);
                        color:#22c55e;display:flex;align-items:center;justify-content:center;font-size:24px;flex-shrink:0;">
                <i class="bi bi-bullseye"></i></div>
            <div>
                <div style="font-size:12px;color:#94a3b8;font-weight:500;margin-bottom:4px;">Output Sistem</div>
                <div style="font-size:1rem;font-weight:800;color:#f1f5f9;padding-top:4px;">Kelayakan Promosi</div>
                <div style="font-size:11px;color:#c9a84c;margin-top:2px;">3 Kategori</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Tentang Sistem ──────────────────────────────────────
    st.markdown("""
    <div style="color:#e2e8f0;font-size:1.1rem;font-weight:700;border-bottom:2px solid #c9a84c;
                padding-bottom:8px;margin-bottom:16px;display:flex;align-items:center;gap:8px;">
        <i class="bi bi-info-circle-fill" style="color:#c9a84c;"></i> Tentang Sistem
    </div>
    <div style="background:#111827;border-left:4px solid #c9a84c;border-radius:8px;
                padding:18px 20px;margin-bottom:24px;color:#cbd5e1;line-height:1.7;font-size:0.9rem;">
        Sistem ini membantu pihak <strong style="color:#e2e8f0;">Human Resources</strong> dalam menentukan karyawan yang paling layak
        untuk dipromosikan ke jabatan yang lebih tinggi berdasarkan kriteria tertentu menggunakan
        metode <strong style="color:#e2e8f0;">Fuzzy Mamdani</strong>.<br><br>
        Metode Fuzzy Mamdani digunakan untuk menangani ketidakpastian dalam penilaian karyawan
        dengan mengubah nilai numerik menjadi kategori linguistik, kemudian menerapkan aturan
        inferensi untuk menghasilkan <strong style="color:#c9a84c;">skor kelayakan promosi</strong>.
    </div>
    """, unsafe_allow_html=True)

    # ── Kriteria Penilaian ──────────────────────────────────
    st.markdown("""
    <div style="color:#e2e8f0;font-size:1.1rem;font-weight:700;border-bottom:2px solid #c9a84c;
                padding-bottom:8px;margin-bottom:16px;display:flex;align-items:center;gap:8px;">
        <i class="bi bi-list-check" style="color:#c9a84c;"></i> Kriteria Penilaian
    </div>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-bottom:24px;">
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;margin-bottom:8px;"><i class="bi bi-person-badge-fill"></i></div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Usia (Age)</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Tipe: <span style="color:#22c55e;">Benefit</span><br>Range: 20–60 Tahun</div>
        </div>
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;margin-bottom:8px;"><i class="bi bi-star-fill"></i></div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Skor Training</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Tipe: <span style="color:#22c55e;">Benefit</span><br>Range: 0–100 Poin</div>
        </div>
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;margin-bottom:8px;"><i class="bi bi-graph-up-arrow"></i></div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Rating Kinerja</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Tipe: <span style="color:#22c55e;">Benefit</span><br>Range: 1.0–5.0</div>
        </div>
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;margin-bottom:8px;"><i class="bi bi-clock-history"></i></div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Lama Bekerja</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Tipe: <span style="color:#22c55e;">Benefit</span><br>Range: 1–40 Tahun</div>
        </div>
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;margin-bottom:8px;"><i class="bi bi-journal-check"></i></div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Jumlah Training</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Tipe: <span style="color:#22c55e;">Benefit</span><br>Range: 1–10 Kali</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Alur Proses ─────────────────────────────────────────
    st.markdown("""
    <div style="color:#e2e8f0;font-size:1.1rem;font-weight:700;border-bottom:2px solid #c9a84c;
                padding-bottom:8px;margin-bottom:16px;display:flex;align-items:center;gap:8px;">
        <i class="bi bi-arrow-right-circle-fill" style="color:#c9a84c;"></i> Alur Proses Fuzzy Mamdani
    </div>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-bottom:24px;">
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;font-weight:800;line-height:1;">01</div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Fuzzifikasi</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Mengubah nilai crisp menjadi derajat keanggotaan fuzzy</div>
        </div>
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;font-weight:800;line-height:1;">02</div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Rule Base</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Menerapkan aturan IF-THEN berdasarkan pengetahuan ahli</div>
        </div>
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;font-weight:800;line-height:1;">03</div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Inferensi (MIN)</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Mengevaluasi aturan dengan operator AND (minimum)</div>
        </div>
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;font-weight:800;line-height:1;">04</div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Agregasi (MAX)</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Menggabungkan output semua aturan yang aktif</div>
        </div>
        <div style="flex:1;min-width:150px;background:#111827;border:1px solid #1e2d4a;border-radius:12px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:2rem;color:#c9a84c;font-weight:800;line-height:1;">05</div>
            <div style="font-size:0.9rem;font-weight:700;color:#e2e8f0;margin:8px 0 6px;">Defuzzifikasi</div>
            <div style="font-size:0.72rem;color:#64748b;line-height:1.5;">Menghitung nilai akhir dengan metode Centroid</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── CTA Button ──────────────────────────────────────────
    col_center = st.columns([1, 2, 1])[1]
    with col_center:
        if st.button("🚀  Mulai Analisis", use_container_width=True):
            st.session_state['nav_to'] = 'fuzzy'
            st.rerun()
