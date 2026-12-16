"""
Screen 7: Personalized Love Letter with animated envelope and
elegant typography preserving the exact closing for Yuvasri.
"""

import html as html_lib
import streamlit as st
import streamlit.components.v1 as components

from config.birthday_config import (
    LETTER_PROMPT,
    LETTER_TITLE,
    LOVE_LETTER_BODY,
    LOVE_LETTER_CLOSING_LINE,
    LOVE_LETTER_SALUTATION,
    LOVE_LETTER_SIGNATURE,
    RECIPIENT_NAME,
)
from components.navigation import render_nav_buttons


def _render_envelope_visual(opened: bool) -> None:
    """Render an animated SVG envelope (closed or opened)."""
    flap_transform = "rotateX(180deg)" if opened else "rotateX(0deg)"
    letter_rise = "translateY(-16px)" if opened else "translateY(0px)"

    svg_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        body {{
            margin: 0;
            padding: 0;
            background: transparent;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 175px;
            overflow: hidden;
        }}
        .env-box {{
            position: relative;
            width: 220px;
            height: 145px;
            perspective: 600px;
            animation: floatEnv 3s ease-in-out infinite;
        }}
        @keyframes floatEnv {{
            0%, 100% {{ transform: translateY(0); }}
            50% {{ transform: translateY(-6px); }}
        }}
        .env-body {{
            width: 220px;
            height: 135px;
            background: linear-gradient(135deg, #ffe4e6, #fecdd3);
            border: 2px solid #f43f5e;
            border-radius: 12px;
            position: relative;
            box-shadow: 0 12px 26px rgba(225, 29, 72, 0.18);
            overflow: hidden;
        }}
        .env-flap {{
            position: absolute;
            top: 0;
            left: 0;
            width: 0;
            height: 0;
            border-left: 110px solid transparent;
            border-right: 110px solid transparent;
            border-top: 74px solid #fb7185;
            transform-origin: top center;
            transform: {flap_transform};
            transition: transform 0.6s ease;
            z-index: 3;
        }}
        .env-seal {{
            position: absolute;
            top: 52px;
            left: 50%;
            transform: translateX(-50%);
            font-size: 26px;
            z-index: 4;
        }}
        .env-card {{
            position: absolute;
            top: 22px;
            left: 20px;
            width: 180px;
            height: 90px;
            background: #fffdf9;
            border-radius: 8px;
            border: 1px solid #fda4af;
            display: flex;
            align-items: center;
            justify-content: center;
            font-family: Georgia, serif;
            color: #be123c;
            font-weight: bold;
            font-size: 14px;
            transform: {letter_rise};
            transition: transform 0.6s ease;
            z-index: 2;
        }}
        @media (prefers-reduced-motion: reduce) {{
            .env-box {{ animation: none !important; }}
        }}
    </style>
    </head>
    <body>
        <div class="env-box">
            <div class="env-body">
                <div class="env-card">For {RECIPIENT_NAME} ❤️</div>
            </div>
            <div class="env-flap"></div>
            <div class="env-seal">💌</div>
        </div>
    </body>
    </html>
    """
    components.html(svg_html, height=175)


def render_love_letter_screen() -> None:
    """Render Screen 7: Personalized Love Letter."""
    opened = st.session_state.letter_opened

    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center;">
            <h1 class="romantic-title">{LETTER_TITLE}</h1>
            <p class="romantic-subtitle">{LETTER_PROMPT if not opened else "Read every word with all my love ❤️"}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _render_envelope_visual(opened=opened)

    if not opened:
        col1, col2, col3 = st.columns([0.5, 2, 0.5])
        with col2:
            if st.button("Open Envelope 💌", key="open_letter_btn"):
                st.session_state.letter_opened = True
                st.rerun()
    else:
        paragraphs_html = "".join(
            f'<p class="letter-paragraph">{html_lib.escape(p)}</p>'
            for p in LOVE_LETTER_BODY
        )
        sig_html = html_lib.escape(LOVE_LETTER_SIGNATURE).replace("\n", "<br>")
        closing_html = html_lib.escape(LOVE_LETTER_CLOSING_LINE)
        salutation_html = html_lib.escape(LOVE_LETTER_SALUTATION)

        st.markdown(
            f"""
            <div class="letter-paper">
                <div class="letter-salutation">{salutation_html}</div>
                {paragraphs_html}
                <div class="letter-closing">
                    {closing_html}<br><br>
                    {sig_html}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    render_nav_buttons(
        back_screen="candle",
        next_screen="gallery",
        next_label="Next: Photo Gallery 📸 →",
        next_disabled=not opened,
    )
