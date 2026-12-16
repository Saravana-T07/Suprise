"""
Screen 5: Balloon Popping Game with 4 colorful animated balloons,
hidden romantic messages, session-state tracking, and confetti on completion.
"""

import streamlit as st

from config.birthday_config import (
    BALLOON_COMPLETE_MESSAGE,
    BALLOON_GAME_SUBTITLE,
    BALLOON_GAME_TITLE,
    BALLOON_MESSAGES,
)
from components.animations import render_confetti_canvas
from components.navigation import render_nav_buttons

BALLOON_COLORS = [
    ("#f43f5e", "#fda4af", "Rose"),
    ("#ec4899", "#f9a8d4", "Pink"),
    ("#a855f7", "#d8b4fe", "Lavender"),
    ("#e11d48", "#fecdd3", "Ruby"),
]


def render_balloon_game_screen() -> None:
    """Render Screen 5: Balloon Popping Game."""
    popped = st.session_state.popped_balloons
    total = len(BALLOON_MESSAGES)

    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center;">
            <h1 class="romantic-title">{BALLOON_GAME_TITLE}</h1>
            <p class="romantic-subtitle">{BALLOON_GAME_SUBTITLE}</p>
            <div style="font-weight:700; color:#be123c; font-size:1rem;">
                🎈 Popped: {len(popped)} / {total}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(2)
    for idx in range(total):
        color_main, color_light, label = BALLOON_COLORS[idx % len(BALLOON_COLORS)]
        is_popped = idx in popped
        with cols[idx % 2]:
            if not is_popped:
                st.markdown(
                    f"""
                    <div style="text-align:center; padding:1rem 0.5rem 0.4rem 0.5rem;
                         background:rgba(255,255,255,0.85); border-radius:20px;
                         border:2px solid {color_light}; margin-bottom:0.5rem;
                         box-shadow:0 8px 20px rgba(244,63,94,0.10);">
                        <svg width="84" height="108" viewBox="0 0 84 108" xmlns="http://www.w3.org/2000/svg">
                            <ellipse cx="42" cy="40" rx="28" ry="34" fill="{color_main}"/>
                            <ellipse cx="32" cy="28" rx="7" ry="12" fill="{color_light}" opacity="0.65" transform="rotate(-20 32 28)"/>
                            <polygon points="37,73 47,73 42,80" fill="{color_main}"/>
                            <path d="M42 80 Q36 92 44 104" stroke="#9f1239" stroke-width="1.8" fill="none"/>
                        </svg>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(f"Pop {label} Balloon #{idx + 1} 💥", key=f"pop_balloon_{idx}"):
                    if idx not in st.session_state.popped_balloons:
                        st.session_state.popped_balloons = [*st.session_state.popped_balloons, idx]
                    st.rerun()
            else:
                st.markdown(
                    f"""
                    <div class="romantic-card" style="padding:1rem; margin:0 0 0.85rem 0;
                         border-color:{color_main}; text-align:center;">
                        <div style="font-size:1.5rem; margin-bottom:0.35rem;">✨💖✨</div>
                        <div style="font-size:0.96rem; font-weight:600; color:#881337; line-height:1.45;">
                            {BALLOON_MESSAGES[idx]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    all_popped = len(popped) >= total
    if all_popped:
        st.markdown(
            f'<div class="pin-success-banner" style="margin-top:0.75rem;">{BALLOON_COMPLETE_MESSAGE}</div>',
            unsafe_allow_html=True,
        )
        render_confetti_canvas(height=160, mode="confetti")
    else:
        st.info("🎈 Pop all four balloons to unlock your celebration and continue!")

    render_nav_buttons(
        back_screen="bouquet",
        next_screen="candle",
        next_label="Continue to Candle Wish 🕯️ →",
        next_disabled=not all_popped,
    )
