"""
Navigation, screen routing, progress indicator, and session state management.
"""

import streamlit as st

SCREENS = [
    ("welcome", "Welcome"),
    ("passcode", "Secret Code"),
    ("greeting", "Birthday Greeting"),
    ("bouquet", "Rose Bouquet"),
    ("balloons", "Balloon Pop"),
    ("candle", "Candle Wish"),
    ("letter", "Love Letter"),
    ("gallery", "Photo Gallery"),
    ("final", "Final Gift"),
]

SCREEN_IDS = [s[0] for s in SCREENS]
PROTECTED_SCREENS = set(SCREEN_IDS[2:])  # Screens 3..9 require passcode verification


def init_session_state() -> None:
    """Initialize all required session state keys safely."""
    defaults = {
        "current_screen": "welcome",
        "passcode_verified": False,
        "passcode_input": "",
        "passcode_error": False,
        "passcode_success": False,
        "greeting_ready_answer": None,
        "popped_balloons": [],
        "candle_blown": False,
        "letter_opened": False,
        "gallery_index": 0,
        "gallery_lightbox": False,
        "gallery_slideshow": False,
        "gift_opened": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def enforce_screen_guard() -> None:
    """Prevent accessing protected screens before passcode verification."""
    if (
        st.session_state.current_screen in PROTECTED_SCREENS
        and not st.session_state.passcode_verified
    ):
        st.session_state.current_screen = "passcode"


def go_to_screen(screen_id: str) -> None:
    """Navigate to a specific screen and trigger a Streamlit rerun."""
    if screen_id in PROTECTED_SCREENS and not st.session_state.passcode_verified:
        st.session_state.current_screen = "passcode"
    else:
        st.session_state.current_screen = screen_id
    st.rerun()


def reset_surprise() -> None:
    """Reset the entire experience back to the Welcome screen."""
    st.session_state.current_screen = "welcome"
    st.session_state.passcode_verified = False
    st.session_state.passcode_input = ""
    st.session_state.passcode_error = False
    st.session_state.passcode_success = False
    st.session_state.greeting_ready_answer = None
    st.session_state.popped_balloons = []
    st.session_state.candle_blown = False
    st.session_state.letter_opened = False
    st.session_state.gallery_index = 0
    st.session_state.gallery_lightbox = False
    st.session_state.gallery_slideshow = False
    st.session_state.gift_opened = False
    st.rerun()


def render_progress_indicator() -> None:
    """Render a romantic progress bar showing the current stage."""
    current = st.session_state.current_screen
    idx = SCREEN_IDS.index(current) if current in SCREEN_IDS else 0
    total = len(SCREENS)
    label = SCREENS[idx][1]
    pct = int(((idx + 1) / total) * 100)

    st.markdown(
        f"""
        <div class="progress-wrapper">
            <div class="progress-meta">
                <span>💖 Step {idx + 1} of {total}</span>
                <span>{label}</span>
            </div>
            <div class="progress-track">
                <div class="progress-fill" style="width: {pct}%;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_nav_buttons(
    back_screen: str | None = None,
    next_screen: str | None = None,
    next_label: str = "Next ✨",
    back_label: str = "← Back",
    next_disabled: bool = False,
) -> None:
    """Render consistent Back and Next navigation buttons."""
    st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
    col1, col_spacer, col2 = st.columns([1, 0.4, 1])

    with col1:
        if back_screen is not None:
            if st.button(back_label, key=f"nav_back_{st.session_state.current_screen}", type="secondary"):
                go_to_screen(back_screen)

    with col2:
        if next_screen is not None:
            if st.button(
                next_label,
                key=f"nav_next_{st.session_state.current_screen}",
                disabled=next_disabled,
            ):
                go_to_screen(next_screen)
