"""
Personalized Birthday Surprise Web Application for Yuvasri ❤️
Built with Python & Streamlit, ready for Streamlit Community Cloud.
"""

import streamlit as st

st.set_page_config(
    page_title="A Special Surprise for Yuvasri ❤️",
    page_icon="🎂",
    layout="centered",
    initial_sidebar_state="collapsed",
)

from components.animations import render_floating_hearts
from components.balloon_game import render_balloon_game_screen
from components.birthday_greeting import render_birthday_greeting_screen
from components.candle_wish import render_candle_wish_screen
from components.final_surprise import render_final_surprise_screen
from components.love_letter import render_love_letter_screen
from components.navigation import (
    enforce_screen_guard,
    init_session_state,
    render_progress_indicator,
)
from components.passcode import render_passcode_screen
from components.photo_gallery import render_photo_gallery_screen
from components.rose_bouquet import render_rose_bouquet_screen
from components.styles import inject_global_styles
from components.welcome import render_welcome_screen


SCREEN_RENDERERS = {
    "welcome": render_welcome_screen,
    "passcode": render_passcode_screen,
    "greeting": render_birthday_greeting_screen,
    "bouquet": render_rose_bouquet_screen,
    "balloons": render_balloon_game_screen,
    "candle": render_candle_wish_screen,
    "letter": render_love_letter_screen,
    "gallery": render_photo_gallery_screen,
    "final": render_final_surprise_screen,
}


def main() -> None:
    """Initialize state, apply romantic styling, and render active screen."""
    init_session_state()
    enforce_screen_guard()

    inject_global_styles()
    render_floating_hearts(count=14)
    render_progress_indicator()

    current = st.session_state.current_screen
    renderer = SCREEN_RENDERERS.get(current, render_welcome_screen)
    renderer()


if __name__ == "__main__":
    main()
