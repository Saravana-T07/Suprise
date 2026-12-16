"""
Screen 4: Rose Bouquet Surprise with an animated red rose bouquet,
falling rose petals, and romantic floating messages.
"""

import streamlit as st
import streamlit.components.v1 as components

from config.birthday_config import (
    BOUQUET_SUBTITLE,
    BOUQUET_TITLE,
    ROSE_MESSAGES,
)
from components.navigation import render_nav_buttons


def _render_bouquet_animation() -> None:
    """Render an animated SVG rose bouquet with falling petals."""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        body {
            margin: 0;
            padding: 0;
            background: transparent;
            overflow: hidden;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 270px;
        }
        .bouquet-stage {
            position: relative;
            width: 100%;
            height: 270px;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .bouquet-svg {
            animation: bloomIn 1.1s ease-out both, gentleSway 4s ease-in-out infinite 1.1s;
            z-index: 2;
        }
        @keyframes bloomIn {
            from { opacity: 0; transform: scale(0.75) translateY(18px); }
            to { opacity: 1; transform: scale(1) translateY(0); }
        }
        @keyframes gentleSway {
            0%, 100% { transform: rotate(-2deg); }
            50% { transform: rotate(2deg); }
        }
        .petal {
            position: absolute;
            top: -20px;
            font-size: 20px;
            animation: petalFall linear infinite;
            opacity: 0.8;
            user-select: none;
        }
        @keyframes petalFall {
            0% { transform: translateY(-10px) translateX(0) rotate(0deg); opacity: 0; }
            15% { opacity: 0.9; }
            100% { transform: translateY(280px) translateX(35px) rotate(240deg); opacity: 0; }
        }
        @media (prefers-reduced-motion: reduce) {
            .bouquet-svg, .petal { animation: none !important; }
        }
    </style>
    </head>
    <body>
        <div class="bouquet-stage">
            <span class="petal" style="left:12%; animation-duration:5.5s; animation-delay:0s;">🌹</span>
            <span class="petal" style="left:26%; animation-duration:6.8s; animation-delay:1.2s;">🌸</span>
            <span class="petal" style="left:44%; animation-duration:5.2s; animation-delay:0.6s;">🌺</span>
            <span class="petal" style="left:65%; animation-duration:6.1s; animation-delay:1.8s;">🌹</span>
            <span class="petal" style="left:82%; animation-duration:5.7s; animation-delay:0.4s;">🌸</span>

            <svg class="bouquet-svg" width="230" height="240" viewBox="0 0 230 240" xmlns="http://www.w3.org/2000/svg">
                <!-- Wrapping Paper -->
                <polygon points="55,115 175,115 115,228" fill="#ffe4e6" stroke="#fb7185" stroke-width="2.5"/>
                <polygon points="75,115 155,115 115,228" fill="#fecdd3"/>
                <!-- Ribbon -->
                <path d="M92 175 Q115 190 138 175" stroke="#e11d48" stroke-width="6" fill="none" stroke-linecap="round"/>
                <circle cx="115" cy="180" r="7" fill="#be123c"/>
                <!-- Leaves -->
                <ellipse cx="70" cy="100" rx="22" ry="11" transform="rotate(-30 70 100)" fill="#16a34a"/>
                <ellipse cx="160" cy="100" rx="22" ry="11" transform="rotate(30 160 100)" fill="#15803d"/>
                <ellipse cx="115" cy="70" rx="14" ry="24" fill="#22c55e"/>
                <!-- Roses -->
                <!-- Center Rose -->
                <circle cx="115" cy="78" r="24" fill="#e11d48"/>
                <circle cx="115" cy="78" r="16" fill="#be123c"/>
                <path d="M107 78 Q115 68 123 78 Q115 88 107 78" fill="#fb7185"/>
                <!-- Left Rose -->
                <circle cx="80" cy="95" r="21" fill="#f43f5e"/>
                <circle cx="80" cy="95" r="13" fill="#be123c"/>
                <circle cx="80" cy="95" r="6" fill="#fda4af"/>
                <!-- Right Rose -->
                <circle cx="150" cy="95" r="21" fill="#f43f5e"/>
                <circle cx="150" cy="95" r="13" fill="#be123c"/>
                <circle cx="150" cy="95" r="6" fill="#fda4af"/>
                <!-- Upper Left Rose -->
                <circle cx="92" cy="58" r="18" fill="#be123c"/>
                <circle cx="92" cy="58" r="10" fill="#fb7185"/>
                <!-- Upper Right Rose -->
                <circle cx="138" cy="58" r="18" fill="#be123c"/>
                <circle cx="138" cy="58" r="10" fill="#fb7185"/>
            </svg>
        </div>
    </body>
    </html>
    """
    components.html(html, height=275)


def render_rose_bouquet_screen() -> None:
    """Render Screen 4: Rose Bouquet Surprise."""
    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center;">
            <h1 class="romantic-title">{BOUQUET_TITLE}</h1>
            <p class="romantic-subtitle">{BOUQUET_SUBTITLE}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _render_bouquet_animation()

    for idx, msg in enumerate(ROSE_MESSAGES):
        delay = idx * 0.15
        st.markdown(
            f"""
            <div class="romantic-card" style="padding:0.95rem 1.25rem; margin:0.5rem 0;
                 text-align:center; animation-delay:{delay:.2f}s;">
                <span style="font-size:1.05rem; font-weight:600; color:#881337;">🌹 {msg}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    render_nav_buttons(
        back_screen="greeting",
        next_screen="balloons",
        next_label="Next: Balloon Game 🎈 →",
    )
