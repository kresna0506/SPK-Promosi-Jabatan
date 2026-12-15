"""Halaman Profil Kelompok - Informasi proyek dan anggota (Dark Gold Theme)."""
import streamlit as st


def render_profil():
    col_info, col_anggota = st.columns(2)

    with col_info:
        st.markdown('<div class="section-header"><i class="bi bi-folder-fill"></i> Informasi Proyek</div>',
                    unsafe_allow_html=True)

        detail = [
            ("bi-bookmark-fill",    "#c9a84c", "Judul Proyek",
             "Sistem Penentuan Karyawan yang Layak Mendapat Promosi Jabatan"),
            ("bi-cpu-fill",         "#a855f7", "Metode",
             "Fuzzy Mamdani"),
            ("bi-database-fill",    "#60a5fa", "Dataset",
             "train.csv — 54.808 data, 13 fitur<br><small style='color:#64748b;font-size:11px;'>Sumber: Kaggle — HR Analytics: Employee Promotion</small>"),
            ("bi-bullseye",         "#22c55e", "Tujuan",
             "Membantu HR menentukan karyawan yang paling layak dipromosikan secara objektif, transparan, dan akurat."),
            ("bi-tools",            "#f59e0b", "Tools",
             "Python · Streamlit · NumPy · Pandas · Matplotlib"),
            ("bi-mortarboard-fill", "#c9a84c", "Mata Kuliah",
             "Praktikum Sistem Cerdas Pendukung Keputusan (SCPK) 2025/2026"),
        ]

        cards_html = ""
        for icon, color, label, value in detail:
            cards_html += f"""
            <div style="background:#111827;border:1px solid #1e2d4a;border-radius:10px;
                        padding:14px 16px;margin-bottom:10px;
                        display:flex;align-items:flex-start;gap:14px;">
                <div style="width:34px;height:34px;border-radius:8px;flex-shrink:0;
                            background:{color}20;color:{color};
                            display:flex;align-items:center;justify-content:center;font-size:15px;">
                    <i class="bi {icon}"></i>
                </div>
                <div>
                    <div style="font-size:10px;color:#64748b;font-weight:600;
                                text-transform:uppercase;letter-spacing:0.06em;margin-bottom:3px;">{label}</div>
                    <div style="font-size:13px;color:#cbd5e1;line-height:1.5;">{value}</div>
                </div>
            </div>"""

        st.markdown(cards_html, unsafe_allow_html=True)

    with col_anggota:
        st.markdown('<div class="section-header"><i class="bi bi-people-fill"></i> Anggota Kelompok</div>',
                    unsafe_allow_html=True)

        members = [
            {"no": 1, "nama": "Lahar Nuansa Putra",        "nim": "123240053"},
            {"no": 2, "nama": "Arya Kresna Diandra Putra", "nim": "123240248"},
        ]

        members_html = ""
        avatar_colors = ["linear-gradient(135deg,#c9a84c,#e8c87a)",
                         "linear-gradient(135deg,#3b82f6,#60a5fa)"]
        for i, m in enumerate(members):
            initials = "".join(w[0] for w in m['nama'].split()[:2]).upper()
            members_html += f"""
            <div style="background:#111827;border:1px solid #1e2d4a;border-radius:10px;
                        padding:16px;margin-bottom:10px;
                        display:flex;align-items:center;gap:16px;">
                <div style="width:50px;height:50px;border-radius:12px;flex-shrink:0;
                            background:{avatar_colors[i % len(avatar_colors)]};
                            color:#0a0e1a;font-size:18px;font-weight:800;
                            display:flex;align-items:center;justify-content:center;">{initials}</div>
                <div>
                    <div style="font-size:10px;color:#c9a84c;font-weight:600;
                                text-transform:uppercase;letter-spacing:0.06em;">Anggota {m['no']}</div>
                    <div style="font-size:15px;color:#f1f5f9;font-weight:700;margin:2px 0;">{m['nama']}</div>
                    <div style="font-size:12px;color:#64748b;">NIM: {m['nim']}</div>
                </div>
            </div>"""

        st.markdown(members_html, unsafe_allow_html=True)

        # Quote box
        st.markdown("""
        <div style="background:linear-gradient(135deg,rgba(201,168,76,0.08),rgba(232,200,122,0.05));
                    border:1px solid rgba(201,168,76,0.25);border-radius:12px;
                    padding:20px 24px;margin-top:16px;text-align:center;">
            <i class="bi bi-trophy-fill" style="font-size:2rem;color:#c9a84c;display:block;margin-bottom:10px;"></i>
            <div style="font-size:0.9rem;color:#e2e8f0;font-weight:500;font-style:italic;line-height:1.8;">
                "Promosi yang adil lahir dari penilaian yang objektif,<br>transparan, dan berbasis data."
            </div>
            <div style="font-size:0.75rem;color:#64748b;margin-top:8px;">— Sistem Promosi Karyawan, 2025</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Tech stack
        st.markdown('<div class="section-header"><i class="bi bi-stack"></i> Tech Stack</div>',
                    unsafe_allow_html=True)

        techs = [
            ("bi-filetype-py",                      "Python",     "#3b82f6"),
            ("bi-layout-text-sidebar-reverse",      "Streamlit",  "#ef4444"),
            ("bi-calculator-fill",                  "NumPy",      "#f59e0b"),
            ("bi-table",                            "Pandas",     "#22c55e"),
            ("bi-graph-up",                         "Matplotlib", "#a855f7"),
        ]
        tech_html = "".join(f"""
        <div style="display:inline-flex;align-items:center;gap:6px;
                    background:#111827;border:1px solid #1e2d4a;
                    border-radius:8px;padding:6px 14px;margin:4px 4px 4px 0;">
            <i class="bi {icon}" style="color:{color};font-size:14px;"></i>
            <span style="font-size:12px;color:#e2e8f0;font-weight:600;">{name}</span>
        </div>""" for icon, name, color in techs)
        st.markdown(f'<div style="display:flex;flex-wrap:wrap;">{tech_html}</div>',
                    unsafe_allow_html=True)