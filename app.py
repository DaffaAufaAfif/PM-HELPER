"""Panduan Cepat Fakultas ITS — Calm, Accessible, Progressive UI (iOS & Mobile Ready)."""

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


def build_faculty_accent_css() -> str:
    """Generate per-faculty left accent border rules for the home grid."""
    rules = []
    for fac in FACULTIES:
        rules.append(
            f"""
            .st-key-card_{fac['id']} div[data-testid="stButton"] > button {{
                border-left: 4px solid {fac['color']} !important;
            }}
            .st-key-card_{fac['id']} div[data-testid="stButton"] > button:hover {{
                border-color: color-mix(in srgb, {fac['color']} 45%, rgba(15, 23, 42, 0.14)) !important;
                border-left-color: {fac['color']} !important;
            }}
            """
        )
    return "\n".join(rules)


def inject_calm_ios_css() -> None:
    """Inject accessible (WCAG AA), calm, iOS-ergonomic CSS."""
    st.markdown(
        f"""
        <style>
        /* Soft typography & iOS Safari ergonomics */
        html, body, .stApp {{
            font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
            -webkit-text-size-adjust: 100%;
            -webkit-overflow-scrolling: touch;
            overflow-x: hidden;
            color: #1E293B;
        }}

        /* Airy, focused reading width with generous top clearance under Streamlit toolbar */
        .block-container {{
            max-width: 740px;
            padding-top: max(2.25rem, calc(1.25rem + env(safe-area-inset-top, 0px)));
            padding-bottom: max(3rem, env(safe-area-inset-bottom, 0px));
            padding-left: max(1.1rem, env(safe-area-inset-left, 0px));
            padding-right: max(1.1rem, env(safe-area-inset-right, 0px));
        }}

        /* Hide noisy Streamlit chrome */
        #MainMenu {{ visibility: hidden; }}
        footer {{ visibility: hidden; }}

        /* Prevent iOS Safari auto-zoom on input focus (must be >= 16px) */
        input, textarea, select,
        div[data-testid="stTextInput"] input {{
            font-size: 16px !important;
            line-height: 1.5 !important;
        }}

        div[data-testid="stTextInput"] > div > div {{
            border-radius: 14px !important;
            border: 1px solid rgba(15, 23, 42, 0.14) !important;
            background: var(--secondary-background-color) !important;
            box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03) !important;
            padding: 0.15rem 0.35rem !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }}

        div[data-testid="stTextInput"] > div > div:focus-within {{
            border-color: #1D4ED8 !important;
            box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.14) !important;
        }}

        /* Zero tap delay on iOS + comfortable touch targets */
        button, [role="button"], summary {{
            touch-action: manipulation;
        }}

        @media (pointer: coarse) {{
            button,
            [role="button"],
            div[data-testid="stExpander"] summary {{
                min-height: 46px !important;
            }}
        }}

        /* Clear keyboard focus ring (WCAG 2.4.7 / focus-visible) */
        button:focus-visible,
        [role="button"]:focus-visible,
        div[data-testid="stExpander"] summary:focus-visible,
        button[data-baseweb="tab"]:focus-visible {{
            outline: 2px solid #1D4ED8 !important;
            outline-offset: 2px !important;
        }}

        /* Minimalist Hero */
        .hero-wrap {{
            padding: 0.25rem 0 1.05rem 0;
        }}

        .hero-pill {{
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.01em;
            color: #1E40AF;
            background: rgba(29, 78, 216, 0.09);
            border: 1px solid rgba(29, 78, 216, 0.14);
            padding: 0.28rem 0.72rem;
            border-radius: 999px;
            margin-bottom: 0.65rem;
        }}

        .hero-title {{
            font-size: clamp(1.48rem, 4.3vw, 1.9rem);
            font-weight: 800;
            letter-spacing: -0.025em;
            line-height: 1.22;
            margin: 0 0 0.4rem 0;
            color: var(--text-color);
            text-wrap: balance;
        }}

        .hero-sub {{
            font-size: 0.94rem;
            line-height: 1.55;
            color: #475569;
            margin: 0;
            text-wrap: pretty;
        }}

        /* Unified Calm Card-Style Buttons */
        div[data-testid="stButton"] > button {{
            border-radius: 14px !important;
            border: 1px solid rgba(15, 23, 42, 0.10) !important;
            background: var(--secondary-background-color) !important;
            box-shadow: 0 1px 4px rgba(15, 23, 42, 0.03) !important;
            padding: 0.76rem 0.95rem !important;
            text-align: left !important;
            justify-content: flex-start !important;
            color: #1E293B !important;
            transition: transform 0.14s ease, box-shadow 0.18s ease, border-color 0.18s ease !important;
        }}

        div[data-testid="stButton"] > button:hover {{
            border-color: rgba(29, 78, 216, 0.35) !important;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06) !important;
            transform: translateY(-1px);
        }}

        div[data-testid="stButton"] > button[kind="primary"] {{
            background: #1D4ED8 !important;
            border-color: #1D4ED8 !important;
            color: #FFFFFF !important;
            box-shadow: 0 3px 10px rgba(29, 78, 216, 0.20) !important;
        }}

        div[data-testid="stButton"] > button[kind="primary"] p {{
            color: #FFFFFF !important;
        }}

        div[data-testid="stButton"] > button p {{
            font-size: 0.9rem !important;
            line-height: 1.42 !important;
            margin: 0 !important;
        }}

        /* Uniform, top-aligned faculty tiles on Home Grid */
        div[class*="st-key-card_"] div[data-testid="stButton"] > button {{
            min-height: 108px !important;
            align-items: flex-start !important;
        }}

        {build_faculty_accent_css()}

        /* Calm Faculty Banner (Detail View) */
        .fac-banner {{
            border-radius: 18px;
            padding: 1.15rem 1.25rem;
            margin: 0.45rem 0 0.75rem 0;
            background: linear-gradient(
                135deg,
                color-mix(in srgb, var(--fac-color, #1D4ED8) 8%, var(--secondary-background-color)),
                var(--secondary-background-color) 75%
            );
            border: 1px solid color-mix(in srgb, var(--fac-color, #1D4ED8) 22%, transparent);
            border-left: 4px solid var(--fac-color, #1D4ED8);
            box-shadow: 0 2px 12px rgba(15, 23, 42, 0.03);
        }}

        .fac-banner-top {{
            display: flex;
            align-items: center;
            gap: 0.5rem;
            flex-wrap: wrap;
            margin-bottom: 0.45rem;
        }}

        .fac-badge-soft {{
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.025em;
            color: color-mix(in srgb, var(--fac-color, #1D4ED8) 88%, #0F172A);
            background: color-mix(in srgb, var(--fac-color, #1D4ED8) 10%, #FFFFFF);
            border: 1px solid color-mix(in srgb, var(--fac-color, #1D4ED8) 20%, transparent);
            padding: 0.2rem 0.62rem;
            border-radius: 999px;
        }}

        .fac-meta-soft {{
            font-size: 0.8rem;
            color: #475569;
            font-weight: 600;
        }}

        .fac-banner-title {{
            font-size: clamp(1.18rem, 3.6vw, 1.42rem);
            font-weight: 800;
            letter-spacing: -0.02em;
            line-height: 1.28;
            margin: 0 0 0.35rem 0;
            color: #0F172A;
            text-wrap: balance;
        }}

        .fac-banner-desc {{
            font-size: 0.92rem;
            color: #334155;
            line-height: 1.55;
            margin: 0;
            text-wrap: pretty;
        }}

        /* Whisper-soft Expanders for Majors */
        div[data-testid="stExpander"] {{
            border-radius: 14px !important;
            border: 1px solid rgba(15, 23, 42, 0.09) !important;
            background: var(--secondary-background-color) !important;
            box-shadow: 0 1px 4px rgba(15, 23, 42, 0.025) !important;
            margin-bottom: 0.5rem !important;
            overflow: hidden;
        }}

        div[data-testid="stExpander"] summary {{
            padding: 0.72rem 0.95rem !important;
        }}

        div[data-testid="stExpander"] summary p {{
            font-size: 0.94rem !important;
            font-weight: 600 !important;
            letter-spacing: -0.005em;
            color: #0F172A;
        }}

        /* Calm Tabs */
        button[data-baseweb="tab"] {{
            font-size: 0.86rem !important;
            font-weight: 600 !important;
            padding: 0.55rem 0.85rem !important;
        }}

        /* Soft Callout Cards inside Opened Major / Detail View */
        .soft-card {{
            border-radius: 12px;
            padding: 0.85rem 1rem;
            margin-bottom: 0.65rem;
            font-size: 0.92rem;
            line-height: 1.62;
            color: #1E293B;
            text-wrap: pretty;
        }}

        .soft-blue {{
            background: rgba(37, 99, 235, 0.055);
            border: 1px solid rgba(37, 99, 235, 0.14);
        }}

        .soft-sage {{
            background: rgba(5, 150, 105, 0.065);
            border: 1px solid rgba(5, 150, 105, 0.16);
        }}

        .soft-amber {{
            background: rgba(180, 83, 9, 0.065);
            border: 1px solid rgba(180, 83, 9, 0.18);
        }}

        .card-kicker {{
            display: block;
            font-size: 0.73rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.045em;
            color: #334155;
            margin-bottom: 0.25rem;
        }}

        /* Metadata pill strip inside prodi detail */
        .meta-strip {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.4rem;
            margin-bottom: 0.72rem;
        }}

        .meta-pill {{
            display: inline-flex;
            align-items: center;
            font-size: 0.76rem;
            font-weight: 600;
            color: #334155;
            background: rgba(71, 85, 105, 0.09);
            border: 1px solid rgba(71, 85, 105, 0.14);
            padding: 0.2rem 0.62rem;
            border-radius: 999px;
        }}

        .meta-pill-jenjang {{
            color: #1E40AF;
            background: rgba(29, 78, 216, 0.09);
            border-color: rgba(29, 78, 216, 0.18);
            font-weight: 700;
        }}

        .meta-pill-snbp {{
            color: #065F46;
            background: rgba(4, 120, 87, 0.08);
            border-color: rgba(4, 120, 87, 0.18);
        }}

        .meta-pill-note {{
            color: #92400E;
            background: rgba(180, 83, 9, 0.09);
            border-color: rgba(180, 83, 9, 0.22);
        }}

        .belajar-heading {{
            font-size: 0.9rem;
            font-weight: 700;
            color: #0F172A;
            margin: 0.35rem 0 0.3rem 0;
        }}

        .belajar-list {{
            margin: 0 0 0.65rem 0;
            padding-left: 1.2rem;
            font-size: 0.91rem;
            line-height: 1.6;
            color: #1E293B;
        }}

        .belajar-list li {{
            margin-bottom: 0.2rem;
        }}

        .cocok-block {{
            font-size: 0.91rem;
            line-height: 1.6;
            color: #1E293B;
            margin-bottom: 0.55rem;
            text-wrap: pretty;
        }}

        .career-wrap {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.38rem;
            margin-top: 0.35rem;
        }}

        .career-chip {{
            font-size: 0.81rem;
            font-weight: 500;
            color: #1E293B;
            background: rgba(15, 23, 42, 0.05);
            border: 1px solid rgba(15, 23, 42, 0.10);
            padding: 0.22rem 0.65rem;
            border-radius: 999px;
        }}

        .section-caption {{
            font-size: 0.85rem;
            color: #475569;
            line-height: 1.45;
            margin: 0.2rem 0 0.72rem 0;
        }}

        .nav-label {{
            font-size: 0.78rem;
            font-weight: 700;
            color: #475569;
            letter-spacing: 0.03em;
            text-transform: uppercase;
            margin: 0.8rem 0 0.35rem 0;
        }}

        mark.hl {{
            background: #FDE047;
            color: #0F172A;
            padding: 0 0.16em;
            border-radius: 4px;
            font-weight: 600;
        }}

        /* Respect user motion preference */
        @media (prefers-reduced-motion: reduce) {{
            *, *::before, *::after {{
                transition: none !important;
                animation: none !important;
                scroll-behavior: auto !important;
            }}
            div[data-testid="stButton"] > button:hover {{
                transform: none !important;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def count_prodi_breakdown() -> tuple[int, int, int]:
    """Return (total, s1_count, d4_count) dynamically from FACULTIES."""
    s1 = sum(1 for f in FACULTIES for g in f["groups"] for p in g["items"] if p.get("jenjang") == "S1")
    d4 = sum(1 for f in FACULTIES for g in f["groups"] for p in g["items"] if p.get("jenjang") == "D4")
    return s1 + d4, s1, d4


def prodi_expander_label(prodi: dict, fac_suffix: str = "") -> str:
    """Format clean expander label without duplicating 'D4' prefix."""
    jenjang = prodi.get("jenjang", "S1")
    name = prodi["name"]
    prefix = f"{jenjang} "
    clean_name = name[len(prefix):] if name.startswith(prefix) else name
    suffix = f"  ·  {fac_suffix}" if fac_suffix else ""
    return f"{jenjang} · {clean_name}{suffix}"


def highlight_text(text: str, query: str) -> str:
    """Escape HTML and safely highlight all search tokens in a single pass."""
    safe = html.escape(text)
    raw_tokens = [t for t in re.split(r"\s+", query.strip()) if t]
    if not raw_tokens:
        return safe
    # Deduplicate case-insensitively and sort longest first
    unique_tokens: dict[str, str] = {}
    for tok in raw_tokens:
        unique_tokens.setdefault(tok.lower(), html.escape(tok))
    ordered = sorted(unique_tokens.values(), key=len, reverse=True)
    pattern = re.compile("(" + "|".join(re.escape(t) for t in ordered) + ")", re.IGNORECASE)
    return pattern.sub(r'<mark class="hl">\1</mark>', safe)


def get_faculty_by_id(fac_id: str) -> dict | None:
    return next((f for f in FACULTIES if f["id"] == fac_id), None)


def search_prodi(query: str) -> list[dict]:
    """Tokenized multi-word search with strict faculty-alias matching and relevance ranking."""
    full_q = " ".join(query.strip().lower().split())
    if not full_q:
        return []
    tokens = full_q.split(" ")

    results: list[dict] = []
    for fac in FACULTIES:
        fac_aliases = {
            fac["code"].lower(),
            fac["nick"].lower(),
            *(a.lower() for a in fac.get("aliases", [])),
        }
        fac_alias_match = (full_q in fac_aliases) or all(tok in fac_aliases for tok in tokens)
        has_fac_token = any(tok in fac_aliases for tok in tokens)
        alias_hay = " ".join(fac_aliases)

        for group in fac["groups"]:
            for prodi in group["items"]:
                name_lower = prodi["name"].lower()
                core_hay = (
                    f"{prodi['name']} {prodi['dept']} {prodi.get('jenjang', '')} "
                    f"{prodi.get('note', '')} {prodi.get('kw', '')}"
                ).lower()
                belajar_text = " ".join(prodi.get("belajar", []))
                full_hay = (
                    f"{core_hay} {prodi['desc']} {prodi['awam']} {prodi['analogi']} "
                    f"{prodi['cocok']} {prodi['karier']} {prodi.get('mapel_snbp', '')} {belajar_text}"
                ).lower()
                combined_with_fac = f"{full_hay} {alias_hay}"

                score: int | None = None
                if full_q in name_lower:
                    score = 0
                elif all(tok in core_hay for tok in tokens):
                    score = 1
                elif all(tok in full_hay for tok in tokens):
                    score = 2
                elif fac_alias_match or (has_fac_token and all(tok in combined_with_fac for tok in tokens)):
                    score = 3

                if score is not None:
                    results.append(
                        {
                            "faculty": fac,
                            "group_title": group["title"],
                            "prodi": prodi,
                            "score": score,
                        }
                    )

    results.sort(key=lambda r: (r["score"], r["faculty"]["code"], r["prodi"]["name"]))
    return results


def init_state() -> None:
    defaults = {
        "selected_faculty": None,
        "browse_mode": "🏛️ Fakultas",
        "search_query": "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def open_faculty(fac_id: str, clear_search: bool = False) -> None:
    st.session_state["selected_faculty"] = fac_id
    if clear_search:
        st.session_state["search_query"] = ""
        st.session_state["active_interest_label"] = None


def go_home() -> None:
    st.session_state["selected_faculty"] = None


def reset_search() -> None:
    st.session_state["search_query"] = ""
    st.session_state["active_interest_label"] = None


def render_prodi_detail(prodi: dict, query: str = "") -> None:
    """Render calm, scannable, layman-friendly explanation + SNBP metadata for one prodi."""
    jenjang = prodi.get("jenjang", "S1")
    mapel_snbp = prodi.get("mapel_snbp", "")
    note = prodi.get("note", "")

    pills = [
        f'<span class="meta-pill meta-pill-jenjang">{html.escape(jenjang)}</span>',
        f'<span class="meta-pill">{highlight_text(prodi["dept"], query)}</span>',
    ]
    if mapel_snbp:
        pills.append(
            f'<span class="meta-pill meta-pill-snbp">Mapel SNBP: {highlight_text(mapel_snbp, query)}</span>'
        )
    if note:
        pills.append(
            f'<span class="meta-pill meta-pill-note">★ {highlight_text(note, query)}</span>'
        )

    st.markdown(f'<div class="meta-strip">{"".join(pills)}</div>', unsafe_allow_html=True)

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

    belajar_items = "".join(f"<li>{highlight_text(item, query)}</li>" for item in prodi["belajar"])
    st.markdown(
        f"""
        <div class="belajar-heading">Belajar apa aja?</div>
        <ul class="belajar-list">{belajar_items}</ul>
        <div class="cocok-block"><strong>Cocok buat kamu yang...</strong><br>{highlight_text(prodi["cocok"], query)}</div>
        """,
        unsafe_allow_html=True,
    )

    raw_careers = [c.strip().rstrip(".") for c in prodi["karier"].split(",") if c.strip()]
    chips_html = "".join(f'<span class="career-chip">{highlight_text(c, query)}</span>' for c in raw_careers)
    st.markdown(
        f"""
        <div style="margin-top:0.35rem;">
            <span style="font-size:0.9rem;font-weight:700;color:#0F172A;">Lulus bisa jadi apa?</span>
            <div class="career-wrap">{chips_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_faculty_grid() -> None:
    """Calm 2-column grid of unified clickable faculty cards with left color accent."""
    st.markdown(
        '<div class="section-caption">Pilih satu fakultas untuk melihat daftar prodi dan pembeda cepatnya.</div>',
        unsafe_allow_html=True,
    )

    cols = st.columns(2, gap="small")
    for idx, fac in enumerate(FACULTIES):
        prodi_n = sum(len(g["items"]) for g in fac["groups"])
        jenjang_label = "D4" if fac["id"] == "fv" else "S1"
        label = (
            f"{fac['emoji']} **{fac['code']}** · {prodi_n} Prodi {jenjang_label}  \n"
            f"**{fac['name']}**  \n"
            f"{fac['tagline']}"
        )
        with cols[idx % 2]:
            with st.container(key=f"card_{fac['id']}"):
                st.button(
                    label,
                    key=f"fac_tile_{fac['id']}",
                    width="stretch",
                    on_click=open_faculty,
                    args=(fac["id"], False),
                )


def render_interest_browser() -> None:
    """Compact pill-based interest picker so matching majors stay above the fold on mobile."""
    st.markdown(
        '<div class="section-caption">Tap satu minat di bawah untuk langsung melihat jurusan yang cocok.</div>',
        unsafe_allow_html=True,
    )

    label_to_item = {item["label"]: item for item in INTERESTS}
    selected_label = st.pills(
        "Pilih minatmu",
        options=list(label_to_item.keys()),
        selection_mode="single",
        label_visibility="collapsed",
        key="active_interest_label",
    )

    if selected_label and selected_label in label_to_item:
        item = label_to_item[selected_label]
        render_matching_majors(item["query"], heading_context=f"Cocok untuk minat **{item['label']}**")


def render_matching_majors(query: str, heading_context: str | None = None) -> None:
    """Render matching majors as clean collapsed rows."""
    matches = search_prodi(query)
    if not matches:
        st.info(
            "Belum ada jurusan yang cocok dengan kata kunci tersebut. Coba kata seperti "
            "**bioteknologi**, **pertambangan**, **AI**, **kapal**, **desain**, **dokter**, **s1 sipil**, atau **d4**."
        )
        return

    prefix = f"{heading_context} · " if heading_context else ""
    st.markdown(
        f'<div class="section-caption">{prefix}Ditemukan <strong>{len(matches)} jurusan</strong>. '
        f"Tap salah satu untuk membaca penjelasan awam &amp; mapel SNBP.</div>",
        unsafe_allow_html=True,
    )

    for idx, m in enumerate(matches):
        fac = m["faculty"]
        prodi = m["prodi"]
        exp_label = f"{fac['emoji']} {prodi_expander_label(prodi, fac['code'])}"
        with st.expander(exp_label, expanded=False):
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
    """Focused single-faculty view with upfront Q&A differentiator and prev/next navigation."""
    col_back, _ = st.columns([1.8, 3.2])
    with col_back:
        st.button("← Semua Fakultas", width="stretch", on_click=go_home)

    st.markdown(
        f"""
        <div class="fac-banner" style="--fac-color:{fac['color']}">
            <div class="fac-banner-top">
                <span class="fac-badge-soft">{fac['emoji']} {html.escape(fac['code'])} · {html.escape(fac['nick'])}</span>
                <span class="fac-meta-soft">{html.escape(fac['meta'])}</span>
            </div>
            <h1 class="fac-banner-title">{html.escape(fac['name'])}</h1>
            <p class="fac-banner-desc">{html.escape(fac['summary'])}</p>
        </div>
        <div class="soft-card soft-amber" style="margin-bottom:0.85rem;">
            <span class="card-kicker">⚡ Pembeda Cepat (Biar Nggak Ketukar)</span>
            {html.escape(fac["diff"])}
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-caption">Tap salah satu jurusan di bawah untuk membuka penjelasan awam &amp; mapel SNBP.</div>',
        unsafe_allow_html=True,
    )

    if len(fac["groups"]) > 1:
        tab_labels = [
            f"{re.sub(r'^[A-Z]\.\s*', '', g['title'])} ({len(g['items'])})"
            for g in fac["groups"]
        ]
        tabs = st.tabs(tab_labels)
        for tab, group in zip(tabs, fac["groups"]):
            with tab:
                for prodi in group["items"]:
                    with st.expander(prodi_expander_label(prodi), expanded=False):
                        render_prodi_detail(prodi)
    else:
        for group in fac["groups"]:
            for prodi in group["items"]:
                with st.expander(prodi_expander_label(prodi), expanded=False):
                    render_prodi_detail(prodi)

    st.markdown("")
    with st.expander("🎤 Catatan Presenter (Kalimat Pembuka 10–15 Detik)", expanded=False):
        st.markdown(
            f"""
            <div class="soft-card soft-blue" style="margin-bottom:0;">
                <span class="card-kicker">Kalimat Pembuka Siap Ucap</span>
                {html.escape(fac["pitch"])}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Prev / Next faculty navigation at the bottom
    cur_idx = next(i for i, f in enumerate(FACULTIES) if f["id"] == fac["id"])
    prev_fac = FACULTIES[(cur_idx - 1) % len(FACULTIES)]
    next_fac = FACULTIES[(cur_idx + 1) % len(FACULTIES)]

    st.markdown('<div class="nav-label">Pindah Fakultas</div>', unsafe_allow_html=True)
    col_prev, col_next = st.columns(2, gap="small")
    with col_prev:
        st.button(
            f"← {prev_fac['emoji']} {prev_fac['code']}",
            key=f"nav_prev_{fac['id']}",
            width="stretch",
            on_click=open_faculty,
            args=(prev_fac["id"], False),
        )
    with col_next:
        st.button(
            f"{next_fac['emoji']} {next_fac['code']} →",
            key=f"nav_next_{fac['id']}",
            width="stretch",
            on_click=open_faculty,
            args=(next_fac["id"], False),
        )


def main() -> None:
    init_state()
    inject_calm_ios_css()

    selected_fac_id = st.session_state["selected_faculty"]

    if selected_fac_id:
        fac = get_faculty_by_id(selected_fac_id)
        if fac:
            render_faculty_detail(fac)
            return

    total_n, s1_n, d4_n = count_prodi_breakdown()
    st.markdown(
        f"""
        <div class="hero-wrap">
            <div class="hero-pill">🎓 ITS Surabaya · {len(FACULTIES)} Fakultas · {s1_n} S1 &amp; {d4_n} D4 ({total_n} Prodi)</div>
            <h1 class="hero-title">Mau kenal jurusan apa hari ini?</h1>
            <p class="hero-sub">Cari langsung, pilih fakultas, atau cocokkan dengan minatmu—lengkap dengan penjelasan santai &amp; mapel SNBP.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Always keep st.text_input at the same DOM position to prevent losing keyboard focus
    query = st.text_input(
        "Cari jurusan",
        key="search_query",
        placeholder="Cari: bioteknologi, pertambangan, AI, s1 sipil, d4, portofolio...",
        label_visibility="collapsed",
    )

    clean_query = query.strip()

    if clean_query:
        col_info, col_clear = st.columns([3.8, 1.6], vertical_alignment="center")
        with col_info:
            st.markdown(
                f'<div class="section-caption" style="margin:0.1rem 0;">Hasil pencarian untuk <strong>“{html.escape(clean_query)}”</strong></div>',
                unsafe_allow_html=True,
            )
        with col_clear:
            st.button("Hapus pencarian", width="stretch", on_click=reset_search)

        render_matching_majors(clean_query)
    else:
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

    st.markdown("")
    with st.expander("💡 Tips Singkat untuk Presenter", expanded=False):
        for idx, (title, body) in enumerate(PRESENTER_TIPS, start=1):
            st.markdown(f"**{idx}. {title}** — {body}")


if __name__ == "__main__":
    main()
