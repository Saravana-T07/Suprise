"""
Screen 1: Welcome Screen with romantic greeting, floating hearts,
configurable birthday countdown, and glowing Start button.
"""

from datetime import datetime, date
import streamlit as st

from config.birthday_config import (
    BIRTHDAY_DATE,
    WELCOME_BUTTON_TEXT,
    WELCOME_SUBTITLE,
    WELCOME_TITLE,
)
from components.navigation import go_to_screen


def _render_countdown() -> None:
    """Parse BIRTHDAY_DATE and render a graceful countdown or celebration banner."""
    try:
        bday = datetime.strptime(BIRTHDAY_DATE, "%Y-%m-%d").date()
    except ValueError:
        st.info("🎂 Every day is a celebration of you!")
        return

    today = date.today()
    now = datetime.now()

    if today == bday or (today.month == bday.month and today.day == bday.day):
        st.markdown(
            """
            <div class="pin-success-banner" style="font-size: 1.15rem;">
                🎉 Today is Your Special Day! Happy Birthday, Yuvasri! ❤️🎂
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    # Check if configured birthday date has already passed
    passed_banner = ""
    if today > bday:
        days_since = (today - bday).days
        passed_banner = (
            f"<div style='text-align:center; color:#9f1239; font-weight:600; "
            f"font-size:0.95rem; margin-bottom:0.65rem;'>"
            f"🎂 Your birthday ({bday.strftime('%B %d, %Y')}) was {days_since} "
            f"day{'s' if days_since != 1 else ''} ago — and we're still celebrating you! ❤️"
            f"</div>"
        )
        # Compute next upcoming birthday occurrence
        next_bday = date(today.year, bday.month, bday.day)
        if next_bday <= today:
            next_bday = date(today.year + 1, bday.month, bday.day)
        target_dt = datetime.combine(next_bday, datetime.min.time())
        countdown_caption = f"Countdown to your next birthday ({next_bday.strftime('%B %d, %Y')}):"
    else:
        target_dt = datetime.combine(bday, datetime.min.time())
        countdown_caption = f"Counting down to {bday.strftime('%B %d, %Y')}:"

    delta = target_dt - now
    total_seconds = max(0, int(delta.total_seconds()))
    days = total_seconds // 86400
    hours = (total_seconds % 86400) // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60

    st.markdown(
        f"""
        {passed_banner}
        <div style="text-align:center; font-size:0.9rem; font-weight:700; color:#be123c; margin-bottom:0.25rem;">
            {countdown_caption}
        </div>
        <div class="countdown-grid">
            <div class="countdown-box">
                <div class="countdown-num">{days}</div>
                <div class="countdown-label">Days</div>
            </div>
            <div class="countdown-box">
                <div class="countdown-num">{hours:02d}</div>
                <div class="countdown-label">Hours</div>
            </div>
            <div class="countdown-box">
                <div class="countdown-num">{minutes:02d}</div>
                <div class="countdown-label">Mins</div>
            </div>
            <div class="countdown-box">
                <div class="countdown-num">{seconds:02d}</div>
                <div class="countdown-label">Secs</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_welcome_screen() -> None:
    """Render Screen 1: Welcome Screen."""
    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center; padding-top:2.2rem; padding-bottom:2rem;">
            <div style="font-size: 3.2rem; margin-bottom: 0.4rem;">💖✨🎂</div>
            <h1 class="romantic-title">{WELCOME_TITLE}</h1>
            <p class="romantic-subtitle">{WELCOME_SUBTITLE}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container():
        _render_countdown()

    st.markdown("<div style='height: 0.8rem;'></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([0.5, 2, 0.5])
    with col2:
        if st.button(WELCOME_BUTTON_TEXT, key="welcome_start_btn"):
            go_to_screen("passcode")
