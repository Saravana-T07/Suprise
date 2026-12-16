"""
Screen 2: Secret Passcode Screen with an interactive 4-digit keypad,
animated error/success states, and secure verification.
"""

import streamlit as st

from config.birthday_config import (
    PASSCODE_ERROR_TEXT,
    PASSCODE_PROMPT,
    PASSCODE_SUCCESS_TEXT,
    PASSCODE_TITLE,
    SECRET_PASSCODE,
)
from components.animations import render_confetti_canvas
from components.navigation import go_to_screen, render_nav_buttons


def _handle_digit(digit: str) -> None:
    """Append a digit to passcode_input and verify when 4 digits are entered."""
    if st.session_state.passcode_verified:
        return

    st.session_state.passcode_error = False
    current = st.session_state.passcode_input
    if len(current) < 4:
        current += digit
        st.session_state.passcode_input = current

    if len(current) == 4:
        if current == SECRET_PASSCODE:
            st.session_state.passcode_verified = True
            st.session_state.passcode_success = True
            st.session_state.passcode_error = False
        else:
            st.session_state.passcode_error = True
            st.session_state.passcode_input = ""


def _handle_clear() -> None:
    st.session_state.passcode_input = ""
    st.session_state.passcode_error = False


def _handle_backspace() -> None:
    st.session_state.passcode_input = st.session_state.passcode_input[:-1]
    st.session_state.passcode_error = False


def render_passcode_screen() -> None:
    """Render Screen 2: Secret Passcode."""
    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center;">
            <div style="font-size: 2.5rem; margin-bottom: 0.25rem;">🔐💕</div>
            <h1 class="romantic-title">{PASSCODE_TITLE}</h1>
            <p class="romantic-subtitle">{PASSCODE_PROMPT}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    entered = st.session_state.passcode_input
    dots_html = []
    for i in range(4):
        filled = i < len(entered)
        cls = "pin-dot filled" if filled else "pin-dot"
        char = "❤️" if filled else ""
        dots_html.append(f'<div class="{cls}">{char}</div>')

    st.markdown(
        f'<div class="pin-display">{"".join(dots_html)}</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.passcode_error:
        st.markdown(
            f'<div class="pin-error-banner">{PASSCODE_ERROR_TEXT}</div>',
            unsafe_allow_html=True,
        )

    if st.session_state.passcode_verified:
        st.markdown(
            f'<div class="pin-success-banner">✨ {PASSCODE_SUCCESS_TEXT} ✨</div>',
            unsafe_allow_html=True,
        )
        render_confetti_canvas(height=150, mode="confetti")
        col1, col2, col3 = st.columns([0.5, 2, 0.5])
        with col2:
            if st.button("Open My Birthday Surprise ❤️", key="passcode_continue_btn"):
                go_to_screen("greeting")
        render_nav_buttons(back_screen="welcome")
        return

    # 4-digit keypad centered
    pad_left, pad_center, pad_right = st.columns([0.6, 2.2, 0.6])
    with pad_center:
        rows = [
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"],
            ["Clear", "0", "⌫"],
        ]
        for row in rows:
            cols = st.columns(3)
            for idx, label in enumerate(row):
                with cols[idx]:
                    if label == "Clear":
                        if st.button("Clear", key="key_clear", type="secondary"):
                            _handle_clear()
                            st.rerun()
                    elif label == "⌫":
                        if st.button("⌫", key="key_back", type="secondary"):
                            _handle_backspace()
                            st.rerun()
                    else:
                        if st.button(label, key=f"key_{label}"):
                            _handle_digit(label)
                            st.rerun()

    render_nav_buttons(back_screen="welcome")
