"""
Screen 3: Birthday Greeting with animated cake, floating balloons,
confetti canvas, and playful interactive Yes / Not yet buttons.
"""

import streamlit as st
import streamlit.components.v1 as components

from config.birthday_config import (
    GREETING_NO_RESPONSE,
    GREETING_QUESTION,
    GREETING_SUBTITLE,
    GREETING_TITLE,
    GREETING_YES_RESPONSE,
)
from components.animations import render_confetti_canvas
from components.navigation import go_to_screen, render_nav_buttons


def _render_cake_and_balloons() -> None:
    """Render an animated SVG birthday cake and floating balloons."""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        body {
            margin: 0;
            padding: 0;
            background: transparent;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 240px;
            overflow: hidden;
            font-family: sans-serif;
        }
        .stage {
            position: relative;
            width: 100%;
            max-width: 460px;
            height: 230px;
            display: flex;
            justify-content: center;
            align-items: flex-end;
        }
        .balloon {
            position: absolute;
            font-size: 38px;
            animation: bob 3.2s ease-in-out infinite;
            user-select: none;
        }
        .b1 { left: 8%; top: 18px; animation-delay: 0s; }
        .b2 { left: 20%; top: 45px; animation-delay: 0.6s; }
        .b3 { right: 20%; top: 42px; animation-delay: 1.1s; }
        .b4 { right: 8%; top: 15px; animation-delay: 0.4s; }
        @keyframes bob {
            0%, 100% { transform: translateY(0px) rotate(-4deg); }
            50% { transform: translateY(-16px) rotate(4deg); }
        }
        .cake-wrap {
            position: relative;
            z-index: 2;
            animation: cakeBounce 2.6s ease-in-out infinite;
        }
        @keyframes cakeBounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-5px); }
        }
        .flame {
            transform-origin: center bottom;
            animation: flicker 0.6s ease-in-out infinite alternate;
        }
        @keyframes flicker {
            0% { transform: scaleY(1) scaleX(1) rotate(-3deg); opacity: 0.95; }
            100% { transform: scaleY(1.16) scaleX(0.92) rotate(3deg); opacity: 1; }
        }
        @media (prefers-reduced-motion: reduce) {
            .balloon, .cake-wrap, .flame { animation: none !important; }
        }
    </style>
    </head>
    <body>
        <div class="stage">
            <div class="balloon b1">🎈</div>
            <div class="balloon b2">🩷</div>
            <div class="balloon b3">💖</div>
            <div class="balloon b4">🎈</div>

            <div class="cake-wrap">
                <svg width="190" height="175" viewBox="0 0 190 175" xmlns="http://www.w3.org/2000/svg">
                    <!-- Plate -->
                    <ellipse cx="95" cy="160" rx="82" ry="11" fill="#fecdd3" stroke="#f43f5e" stroke-width="2"/>
                    <!-- Bottom Tier -->
                    <rect x="28" y="108" width="134" height="48" rx="12" fill="#fb7185" stroke="#be123c" stroke-width="2"/>
                    <path d="M28 122 Q45 135 62 122 Q79 109 95 122 Q111 135 128 122 Q145 109 162 122 L162 108 L28 108 Z" fill="#fff1f2"/>
                    <!-- Top Tier -->
                    <rect x="46" y="66" width="98" height="44" rx="10" fill="#f43f5e" stroke="#be123c" stroke-width="2"/>
                    <path d="M46 78 Q62 90 78 78 Q95 66 112 78 Q128 90 144 78 L144 66 L46 66 Z" fill="#ffe4e6"/>
                    <!-- Candle -->
                    <rect x="89" y="34" width="12" height="32" rx="4" fill="#fffbeb" stroke="#f59e0b" stroke-width="1.5"/>
                    <line x1="95" y1="34" x2="95" y2="27" stroke="#451a03" stroke-width="2"/>
                    <!-- Flame -->
                    <g class="flame">
                        <path d="M95 8 C103 18 103 28 95 30 C87 28 87 18 95 8 Z" fill="#f59e0b"/>
                        <path d="M95 14 C99 20 99 27 95 28 C91 27 91 20 95 14 Z" fill="#fef08a"/>
                    </g>
                    <!-- Decorative Hearts -->
                    <text x="58" y="145" font-size="16" fill="#fff1f2">♥</text>
                    <text x="90" y="147" font-size="16" fill="#fff1f2">♥</text>
                    <text x="122" y="145" font-size="16" fill="#fff1f2">♥</text>
                </svg>
            </div>
        </div>
    </body>
    </html>
    """
    components.html(html, height=240)


def render_birthday_greeting_screen() -> None:
    """Render Screen 3: Birthday Greeting."""
    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center;">
            <h1 class="romantic-title">{GREETING_TITLE}</h1>
            <p class="romantic-subtitle">{GREETING_SUBTITLE}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _render_cake_and_balloons()
    render_confetti_canvas(height=120, mode="confetti")

    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center;">
            <p class="romantic-script" style="margin-bottom:0.6rem;">{GREETING_QUESTION}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Yes! 🎉❤️", key="greeting_yes_btn"):
            st.session_state.greeting_ready_answer = "yes"
            st.balloons()
            st.rerun()
    with col2:
        if st.button("Not yet! 🙈", key="greeting_no_btn", type="secondary"):
            st.session_state.greeting_ready_answer = "no"
            st.rerun()

    answer = st.session_state.greeting_ready_answer
    if answer == "yes":
        st.markdown(
            f'<div class="pin-success-banner">{GREETING_YES_RESPONSE}</div>',
            unsafe_allow_html=True,
        )
    elif answer == "no":
        st.markdown(
            f'<div class="pin-error-banner" style="animation:none; background:#fff1f2;">{GREETING_NO_RESPONSE}</div>',
            unsafe_allow_html=True,
        )

    render_nav_buttons(
        back_screen="passcode",
        next_screen="bouquet",
        next_label="Next: Rose Bouquet 🌹 →",
    )
