"""
Screen 9: Final Gift Surprise with animated gift box, fireworks, confetti,
hearts, final birthday message, and Replay Our Surprise button.
"""

import html as html_lib
import streamlit as st
import streamlit.components.v1 as components

from config.birthday_config import (
    FINAL_GIFT_PROMPT,
    FINAL_GIFT_TITLE,
    FINAL_SURPRISE_MESSAGE,
    REPLAY_BUTTON_TEXT,
)
from components.animations import render_confetti_canvas
from components.navigation import render_nav_buttons, reset_surprise


def _render_gift_box(opened: bool) -> None:
    """Render an animated SVG gift box."""
    lid_style = "transform: translateY(-28px) rotate(-12deg);" if opened else ""
    glow_display = "block" if opened else "none"
    html = f"""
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
            height: 190px;
            overflow: hidden;
        }}
        .gift-wrap {{
            position: relative;
            animation: bounceGift 2.4s ease-in-out infinite;
        }}
        .lid {{
            transition: transform 0.6s ease;
            transform-origin: center;
            {lid_style}
        }}
        .burst {{
            display: {glow_display};
            position: absolute;
            top: -12px;
            left: 50%;
            transform: translateX(-50%);
            font-size: 32px;
        }}
        @keyframes bounceGift {{
            0%, 100% {{ transform: translateY(0); }}
            50% {{ transform: translateY(-7px); }}
        }}
        @media (prefers-reduced-motion: reduce) {{
            .gift-wrap {{ animation: none !important; }}
        }}
    </style>
    </head>
    <body>
        <div class="gift-wrap">
            <div class="burst">💖✨🎉</div>
            <svg width="160" height="150" viewBox="0 0 160 150" xmlns="http://www.w3.org/2000/svg">
                <!-- Box Base -->
                <rect x="30" y="65" width="100" height="72" rx="10" fill="#f43f5e" stroke="#be123c" stroke-width="2.5"/>
                <rect x="72" y="65" width="16" height="72" fill="#ffe4e6"/>
                <!-- Lid -->
                <g class="lid">
                    <rect x="22" y="46" width="116" height="22" rx="7" fill="#e11d48" stroke="#9f1239" stroke-width="2.5"/>
                    <rect x="72" y="46" width="16" height="22" fill="#fff1f2"/>
                    <!-- Bow -->
                    <ellipse cx="66" cy="36" rx="16" ry="11" fill="#fb7185" stroke="#be123c" stroke-width="2"/>
                    <ellipse cx="94" cy="36" rx="16" ry="11" fill="#fb7185" stroke="#be123c" stroke-width="2"/>
                    <circle cx="80" cy="40" r="7" fill="#ffe4e6" stroke="#be123c" stroke-width="2"/>
                </g>
            </svg>
        </div>
    </body>
    </html>
    """
    components.html(html, height=190)


def render_final_surprise_screen() -> None:
    """Render Screen 9: Final Gift Surprise."""
    opened = st.session_state.gift_opened

    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center;">
            <h1 class="romantic-title">{FINAL_GIFT_TITLE}</h1>
            <p class="romantic-subtitle">{FINAL_GIFT_PROMPT if not opened else "With all my heart, forever and always ❤️"}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _render_gift_box(opened=opened)

    if not opened:
        col1, col2, col3 = st.columns([0.5, 2, 0.5])
        with col2:
            if st.button("Open Your Gift Box 🎁❤️", key="open_gift_btn"):
                st.session_state.gift_opened = True
                st.balloons()
                st.rerun()
    else:
        render_confetti_canvas(height=220, mode="fireworks")
        formatted_msg = html_lib.escape(FINAL_SURPRISE_MESSAGE).replace("\n", "<br>")
        st.markdown(
            f"""
            <div class="letter-paper" style="text-align:center;">
                <div style="font-size:2.2rem; margin-bottom:0.6rem;">🎆💖🎂💖🎆</div>
                <div class="romantic-subtitle" style="font-size:1.12rem; color:#4c0519; line-height:1.85; margin-bottom:0;">
                    {formatted_msg}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([0.5, 2, 0.5])
        with col2:
            if st.button(REPLAY_BUTTON_TEXT, key="replay_surprise_btn"):
                reset_surprise()

    render_nav_buttons(back_screen="gallery")
