"""Panduan Cepat Fakultas ITS — Calm, Eye-Friendly, Progressive UI (iOS & Mobile Ready)."""

from __future__ import annotations

import html
import re

import streamlit as st

from data.faculties import FACULTIES, INTERESTS, PRESENTER_TIPS

st.set_page_config(
    page_title="Panduan Fakultas ITS",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed",
)


def inject_calm_ios_css() -> None:
    """Inject soft, eye-friendly, Apple-HIG-inspired CSS with full iOS Safari ergonomics."""
    st.markdown(
        """
        <style>
        /* Soft typography & iOS Safari ergonomics */
        html, body, .stApp {
            font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
            -webkit-text-size-adjust: 100%;
            -webkit-overflow-scrolling: touch;
            overflow-x: hidden;
            color: #1E293B;
        }

        /* Airy, focused reading width */
        .block-container {
            max-width: 740px;
            padding-top: max(1.5rem, env(safe-area-inset-top, 0px));
            padding-bottom: max(3rem, env(safe-area-inset-bottom, 0px));
            padding-left: max(1.1rem, env(safe-area-inset-left, 0px));
            padding-right: max(1.1rem, env(safe-area-inset-right, 0px));
        }

        /* Hide noisy Streamlit chrome */
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }

        /* Prevent iOS Safari auto-zoom on input focus (must be >= 16px) */
        input, textarea, select,
        div[data-testid="stTextInput"] input {
            font-size: 16px !important;
            line-height: 1.5 !important;
        }

        div[data-testid="stTextInput"] > div > div {
            border-radius: 14px !important;
            border: 1px solid rgba(15, 23, 42, 0.10) !important;
            background: var(--secondary-background-color) !important;
            box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03) !important;
            padding: 0.15rem 0.35rem !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }

        div[data-testid="stTextInput"] > div > div:focus-within {
            border-color: rgba(29, 78, 216, 0.45) !important;
            box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.09) !important;
        }

        /* Zero tap delay on iOS + comfortable touch targets */
        button, [role="button"], summary {
            touch-action: manipulation;
        }

        @media (pointer: coarse) {
            button,
            [role="button"],
            div[data-testid="stExpander"] summary {
                min-height: 46px !important;
            }
        }

        /* Minimalist Hero */
        .hero-wrap {
            padding: 0.25rem 0 1.1rem 0;
        }

        .hero-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            font-size: 0.76rem;
            font-weight: 600;
            letter-spacing: 0.02em;
            color: #1E40AF;
            background: rgba(37, 99, 235, 0.08);
            padding: 0.28rem 0.72rem;
            border-radius: 999px;
            margin-bottom: 0.6rem;
        }

        .hero-title {
            font-size: clamp(1.45rem, 4.2vw, 1.85rem);
            font-weight: 750;
            letter-spacing: -0.025em;
            line-height: 1.22;
            margin: 0 0 0.35rem 0;
            color: var(--text-color);
        }

        .hero-sub {
            font-size: 0.93rem;
            line-height: 1.55;
            color: #64748B;
            margin: 0;
        }

        /* Unified Calm Card-Style Buttons (Faculty & Interest Tiles) */
        div[data-testid="stButton"] > button {
            border-radius: 14px !important;
            border: 1px solid rgba(15, 23, 42, 0.08) !important;
            background: var(--secondary-background-color) !important;
            box-shadow: 0 1px 4px rgba(15, 23, 42, 0.03) !important;
            padding: 0.78rem 0.95rem !important;
            text-align: left !important;
            justify-content: flex-start !important;
            transition: transform 0.14s ease, box-shadow 0.18s ease, border-color 0.18s ease !important;
        }

        div[data-testid="stButton"] > button:hover {
            border-color: rgba(29, 78, 216, 0.28) !important;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06) !important;
            transform: translateY(-1px);
        }

        div[data-testid="stButton"] > button[kind="primary"] {
            background: #1D4ED8 !important;
            border-color: #1D4ED8 !important;
            color: #FFFFFF !important;
            box-shadow: 0 3px 10px rgba(29, 78, 216, 0.20) !important;
        }

        div[data-testid="stButton"] > button[kind="primary"] p {
            color: #FFFFFF !important;
        }

        div[data-testid="stButton"] > button p {
            font-size: 0.9rem !important;
            line-height: 1.42 !important;
            margin: 0 !important;
        }

        /* Calm Faculty Banner (Detail View) */
        .fac-banner {
            border-radius: 18px;
            padding: 1.15rem 1.25rem;
            margin: 0.5rem 0 1rem 0;
            background: linear-gradient(
                135deg,
                color-mix(in srgb, var(--fac-color, #1D4ED8) 8%, var(--secondary-background-color)),
                var(--secondary-background-color) 75%
            );
            border: 1px solid color-mix(in srgb, var(--fac-color, #1D4ED8) 18%, transparent);
            box-shadow: 0 2px 12px rgba(15, 23, 42, 0.03);
        }

        .fac-banner-top {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            flex-wrap: wrap;
            margin-bottom: 0.4rem;
        }

        .fac-badge-soft {
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.03em;
            color: var(--fac-color, #1D4ED8);
            background: color-mix(in srgb, var(--fac-color, #1D4ED8) 12%, transparent);
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
        }

        .fac-meta-soft {
            font-size: 0.78rem;
            color: #64748B;
            font-weight: 500;
        }

        .fac-banner-title {
            font-size: clamp(1.12rem, 3.4vw, 1.32rem);
            font-weight: 750;
            letter-spacing: -0.015em;
            line-height: 1.3;
            margin: 0 0 0.35rem 0;
        }

        .fac-banner-desc {
            font-size: 0.91rem;
            color: #475569;
            line-height: 1.55;
            margin: 0;
        }

        /* Whisper-soft Expanders for Majors */
        div[data-testid="stExpander"] {
            border-radius: 14px !important;
            border: 1px solid rgba(15, 23, 42, 0.07) !important;
            background: var(--secondary-background-color) !important;
            box-shadow: 0 1px 4px rgba(15, 23, 42, 0.025) !important;
            margin-bottom: 0.5rem !important;
            overflow: hidden;
        }

        div[data-testid="stExpander"] summary {
            padding: 0.72rem 0.95rem !important;
        }

        div[data-testid="stExpander"] summary p {
            font-size: 0.94rem !important;
            font-weight: 600 !important;
            letter-spacing: -0.005em;
        }

        /* Calm Tabs */
        button[data-baseweb="tab"] {
            font-size: 0.86rem !important;
            font-weight: 600 !important;
            padding: 0.55rem 0.85rem !important;
        }

        /* Soft Callout Cards inside Opened Major */
        .soft-card {
            border-radius: 12px;
            padding: 0.85rem 1rem;
            margin-bottom: 0.65rem;
            font-size: 0.91rem;
            line-height: 1.62;
        }

        .soft-blue {
            background: rgba(37, 99, 235, 0.055);
            border: 1px solid rgba(37, 99, 235, 0.10);
        }

        .soft-sage {
            background: rgba(16, 185, 129, 0.065);
            border: 1px solid rgba(16, 185, 129, 0.13);
        }

        .soft-amber {
            background: rgba(217, 119, 6, 0.065);
            border: 1px solid rgba(217, 119, 6, 0.14);
        }

        .card-kicker {
            display: block;
            font-size: 0.72rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #475569;
            margin-bottom: 0.25rem;
        }

        .dept-pill {
            display: inline-block;
            font-size: 0.75rem;
            font-weight: 600;
            color: #64748B;
            background: rgba(100, 116, 139, 0.09);
            padding: 0.18rem 0.6rem;
            border-radius: 999px;
            margin-bottom: 0.7rem;
        }

        .career-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 0.38rem;
            margin-top: 0.35rem;
        }

        .career-chip {
            font-size: 0.8rem;
            font-weight: 500;
            color: #334155;
            background: rgba(15, 23, 42, 0.045);
            border: 1px solid rgba(15, 23, 42, 0.06);
            padding: 0.22rem 0.65rem;
            border-radius: 999px;
        }

        .section-caption {
            font-size: 0.84rem;
            color: #64748B;
            margin: 0.2rem 0 0.75rem 0;
        }

        mark.hl {
            background: rgba(250, 204, 21, 0.45);
            color: inherit;
            padding: 0 0.16em;
            border-radius: 4px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def total_prodi_count() -> int:
    return sum(len(g["items"]) for f in FACULTIES for g in f["groups"])


def highlight_text(text: str, query: str) -> str:
    safe = html.escape(text)
    q = query.strip()
    if not q:
        return safe
    pattern = re.compile(f"({re.escape(q)})", re.IGNORECASE)
    return pattern.sub(r'<mark class="hl">\1</mark>', safe)


def get_faculty_by_id(fac_id: str) -> dict | None:
    return next((f for f in FACULTIES if f["id"] == fac_id), None)


def search_prodi(query: str) -> list[dict]:
    """Return matching prodi items sorted with direct prodi hits first."""
    q = query.strip().lower()
    if not q:
        return []

    results: list[dict] = []
    for fac in FACULTIES:
        fac_hay = (
            f"{fac['code']} {fac['nick']} {fac['name']} {fac['tagline']} "
            f"{fac['summary']} {fac['pitch']} {fac['diff']} {' '.join(fac['tags'])}"
        ).lower()
        fac_matched = q in fac_hay

        for group in fac["groups"]:
            for prodi in group["items"]:
                prodi_hay = (
                    f"{prodi['name']} {prodi['dept']} {prodi['desc']} {prodi['awam']} "
                    f"{prodi['analogi']} {prodi['cocok']} {prodi['karier']} {prodi.get('kw', '')}"
                ).lower()
                if (q in prodi_hay) or fac_matched:
                    results.append(
                        {
                            "faculty": fac,
                            "group_title": group["title"],
                            "prodi": prodi,
                            "direct_hit": q in prodi_hay,
                        }
                    )

    results.sort(key=lambda r: (not r["direct_hit"], r["faculty"]["code"], r["prodi"]["name"]))
    return results


def init_state() -> None:
    defaults = {
        "selected_faculty": None,
        "browse_mode": "🏛️ Fakultas",
        "active_interest": None,
        "search_query": "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def open_faculty(fac_id: str, clear_search: bool = False) -> None:
    st.session_state["selected_faculty"] = fac_id
    if clear_search:
        st.session_state["search_query"] = ""
        st.session_state["active_interest"] = None


def go_home() -> None:
    st.session_state["selected_faculty"] = None


def reset_search() -> None:
    st.session_state["search_query"] = ""
    st.session_state["active_interest"] = None


def toggle_interest(interest_id: str) -> None:
    if st.session_state["active_interest"] == interest_id:
        st.session_state["active_interest"] = None
    else:
        st.session_state["active_interest"] = interest_id


def render_prodi_detail(prodi: dict, query: str = "") -> None:
    """Render calm, scannable, layman-friendly explanation for one prodi."""
    st.markdown(
        f'<span class="dept-pill">{highlight_text(prodi["dept"], query)}</span>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="soft-card soft-blue">
            <span class="card-kicker">🗣️ Bahasa Gampangnya</span>
            {highlight_text(prodi["awam"], query)}
        </div>
        <div class="soft-card soft-sage">
            <span class="card-kicker">💡 Bayanginnya Gini</span>
            {highlight_text(prodi["analogi"], query)}
        </div>
        """,
        unsafe_allow_html=True,
    )

    belajar_md = "\n".join(f"- {item}" for item in prodi["belajar"])
    st.markdown(f"**Belajar apa aja?**\n{belajar_md}")
    st.markdown(f"**Cocok buat kamu yang...**  \n{prodi['cocok']}")

    # Turn comma-separated careers into calm visual chips
    raw_careers = [c.strip().rstrip(".") for c in prodi["karier"].split(",") if c.strip()]
    chips_html = "".join(f'<span class="career-chip">{html.escape(c)}</span>' for c in raw_careers)
    st.markdown(
        f"""
        <div style="margin-top:0.55rem;">
            <span style="font-size:0.88rem;font-weight:700;">Lulus bisa jadi apa?</span>
            <div class="career-wrap">{chips_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_faculty_grid() -> None:
    """Calm 2-column grid of unified clickable faculty tiles — zero double boxes."""
    st.markdown(
        '<div class="section-caption">Pilih satu fakultas untuk melihat jurusan di dalamnya.</div>',
        unsafe_allow_html=True,
    )

    cols = st.columns(2, gap="small")
    for idx, fac in enumerate(FACULTIES):
        prodi_n = sum(len(g["items"]) for g in fac["groups"])
        label = f"{fac['emoji']} **{fac['code']}** · {prodi_n} Prodi  \n{fac['tagline']}"
        with cols[idx % 2]:
            st.button(
                label,
                key=f"fac_tile_{fac['id']}",
                width="stretch",
                on_click=open_faculty,
                args=(fac["id"], False),
            )


def render_interest_browser() -> None:
    """Calm guided interest picker — shows matching majors only after user picks one."""
    st.markdown(
        '<div class="section-caption">Tap satu hal yang paling bikin kamu tertarik.</div>',
        unsafe_allow_html=True,
    )

    cols = st.columns(3, gap="small")
    for idx, item in enumerate(INTERESTS):
        is_active = st.session_state["active_interest"] == item["id"]
        with cols[idx % 3]:
            st.button(
                item["label"],
                key=f"int_tile_{item['id']}",
                type="primary" if is_active else "secondary",
                width="stretch",
                on_click=toggle_interest,
                args=(item["id"],),
            )

    active_id = st.session_state["active_interest"]
    if active_id:
        item = next(i for i in INTERESTS if i["id"] == active_id)
        st.markdown("")
        render_matching_majors(item["query"], heading_context=f"Cocok untuk minat **{item['label']}**")


def render_matching_majors(query: str, heading_context: str | None = None) -> None:
    """Render matching majors as clean collapsed rows so user only opens what they want."""
    matches = search_prodi(query)
    if not matches:
        st.info(
            "Belum ada jurusan yang cocok dengan kata kunci tersebut. Coba kata seperti "
            "**AI**, **kapal**, **desain**, **bisnis**, **dokter**, atau **vokasi**."
        )
        return

    prefix = f"{heading_context} · " if heading_context else ""
    st.markdown(
        f'<div class="section-caption">{prefix}Ditemukan <strong>{len(matches)} jurusan</strong>. '
        f"Tap salah satu untuk baca penjelasan awamnya.</div>",
        unsafe_allow_html=True,
    )

    for idx, m in enumerate(matches):
        fac = m["faculty"]
        prodi = m["prodi"]
        with st.expander(f"{fac['emoji']} {prodi['name']}  ·  {fac['code']}", expanded=False):
            render_prodi_detail(prodi, query=query)
            st.markdown("")
            st.button(
                f"Jelajahi seluruh {fac['code']} →",
                key=f"jump_{fac['id']}_{idx}",
                width="stretch",
                on_click=open_faculty,
                args=(fac["id"], True),
            )


def render_faculty_detail(fac: dict) -> None:
    """Focused, airy single-faculty view with progressive disclosure."""
    col_back, _ = st.columns([1.6, 3.4])
    with col_back:
        st.button("← Semua Fakultas", width="stretch", on_click=go_home)

    st.markdown(
        f"""
        <div class="fac-banner" style="--fac-color:{fac['color']}">
            <div class="fac-banner-top">
                <span class="fac-badge-soft">{fac['emoji']} {html.escape(fac['code'])} · {html.escape(fac['nick'])}</span>
                <span class="fac-meta-soft">{html.escape(fac['meta'])}</span>
            </div>
            <div class="fac-banner-title">{html.escape(fac['name'])}</div>
            <p class="fac-banner-desc">{html.escape(fac['summary'])}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-caption">Tap salah satu jurusan di bawah untuk membuka penjelasan awamnya.</div>',
        unsafe_allow_html=True,
    )

    if len(fac["groups"]) > 1:
        # Clean short tab labels (strip "A. ", "B. " prefix for cleaner reading)
        tab_labels = [
            f"{re.sub(r'^[A-Z]\.\s*', '', g['title'])} ({len(g['items'])})"
            for g in fac["groups"]
        ]
        tabs = st.tabs(tab_labels)
        for tab, group in zip(tabs, fac["groups"]):
            with tab:
                for prodi in group["items"]:
                    with st.expander(prodi["name"], expanded=False):
                        render_prodi_detail(prodi)
    else:
        for group in fac["groups"]:
            for prodi in group["items"]:
                with st.expander(prodi["name"], expanded=False):
                    render_prodi_detail(prodi)

    # Quiet, consolidated Presenter Notes at the bottom (collapsed by default)
    st.markdown("")
    with st.expander("🎤 Catatan Presenter (Kalimat Pembuka & Pembeda Q&A)", expanded=False):
        st.markdown(
            f"""
            <div class="soft-card soft-blue">
                <span class="card-kicker">Kalimat Pembuka (10–15 detik)</span>
                {html.escape(fac["pitch"])}
            </div>
            <div class="soft-card soft-amber" style="margin-bottom:0;">
                <span class="card-kicker">Pembeda Cepat (Anti Tertukar Saat Q&amp;A)</span>
                {html.escape(fac["diff"])}
            </div>
            """,
            unsafe_allow_html=True,
        )


def main() -> None:
    init_state()
    inject_calm_ios_css()

    selected_fac_id = st.session_state["selected_faculty"]

    # If user opened a specific faculty, show a clean, distraction-free focused view
    if selected_fac_id:
        fac = get_faculty_by_id(selected_fac_id)
        if fac:
            render_faculty_detail(fac)
            return

    # Minimalist Home Hero
    st.markdown(
        f"""
        <div class="hero-wrap">
            <div class="hero-pill">🎓 ITS Surabaya · 8 Fakultas · {total_prodi_count()} Prodi S1 &amp; D4</div>
            <h1 class="hero-title">Mau kenal jurusan apa hari ini?</h1>
            <p class="hero-sub">Cari langsung, pilih fakultas, atau cocokkan dengan minatmu—semua dijelaskan dengan bahasa santai.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Single clean search bar (Reset only appears when user actually typed something)
    has_query = bool(st.session_state["search_query"].strip())
    if has_query:
        col_s, col_r = st.columns([5.2, 1.2], vertical_alignment="center")
        with col_s:
            query = st.text_input(
                "Cari jurusan",
                key="search_query",
                placeholder="Cari jurusan atau minat: AI, kapal, desain, dokter, D4...",
                label_visibility="collapsed",
            )
        with col_r:
            st.button("Hapus", width="stretch", on_click=reset_search)
    else:
        query = st.text_input(
            "Cari jurusan",
            key="search_query",
            placeholder="Cari jurusan atau minat: AI, kapal, desain, dokter, D4...",
            label_visibility="collapsed",
        )

    clean_query = query.strip()

    if clean_query:
        render_matching_majors(clean_query)
    else:
        # Clean 2-mode switcher so user never sees competing lists at once
        mode = st.segmented_control(
            "Mode eksplorasi",
            options=["🏛️ Fakultas", "✨ Cocokkan Minat"],
            default=st.session_state["browse_mode"],
            selection_mode="single",
            label_visibility="collapsed",
            width="stretch",
        )
        if mode:
            st.session_state["browse_mode"] = mode

        if st.session_state["browse_mode"] == "✨ Cocokkan Minat":
            render_interest_browser()
        else:
            render_faculty_grid()

    # Subtle presenter tips tucked quietly at the very bottom
    st.markdown("")
    with st.expander("💡 Tips Singkat untuk Presenter", expanded=False):
        for idx, (title, body) in enumerate(PRESENTER_TIPS, start=1):
            st.markdown(f"**{idx}. {title}** — {body}")


if __name__ == "__main__":
    main()
