"""
Screen 8: Romantic Photo Gallery displaying 5-7 images with
Pillow optimization, graceful missing-file placeholders,
previous/next navigation, lightbox view, and slideshow controls.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
import streamlit as st

from config.gallery_config import (
    GALLERY_MAIN_CAPTION,
    GALLERY_PHOTOS,
    GALLERY_TITLE,
)
from components.navigation import render_nav_buttons


@st.cache_data(show_spinner=False)
def _load_optimized_image(rel_path: str, max_width: int = 960) -> Image.Image:
    """Load, orient, and resize an image; return a romantic placeholder if missing."""
    path = Path(rel_path)
    if path.exists() and path.is_file():
        try:
            with Image.open(path) as img:
                img = ImageOps.exif_transpose(img).convert("RGB")
                if img.width > max_width:
                    ratio = max_width / float(img.width)
                    new_h = int(img.height * ratio)
                    img = img.resize((max_width, new_h), Image.Resampling.LANCZOS)
                return img
        except Exception:
            pass

    # Graceful fallback placeholder if file is missing or unreadable
    placeholder = Image.new("RGB", (800, 600), (255, 228, 236))
    draw = ImageDraw.Draw(placeholder)
    draw.rounded_rectangle([24, 24, 776, 576], radius=24, outline=(225, 29, 72), width=4)
    draw.text((250, 285), "Photo Placeholder ❤️", fill=(159, 18, 57))
    return placeholder


def _render_gallery_viewer() -> None:
    """Render the active photo, controls, lightbox, and thumbnail selector."""
    photos = GALLERY_PHOTOS[:7]  # Enforce max 7 photographs
    total = len(photos)
    if total == 0:
        st.warning("No photos configured in config/gallery_config.py.")
        return

    idx = st.session_state.gallery_index % total
    current_photo = photos[idx]
    img = _load_optimized_image(
        current_photo["path"],
        max_width=1280 if st.session_state.gallery_lightbox else 900,
    )

    # Lightbox or standard frame
    if st.session_state.gallery_lightbox:
        st.markdown(
            """
            <div style="background:rgba(76,5,25,0.92); padding:1rem; border-radius:20px;
                 border:2px solid #fb7185; margin-bottom:0.75rem;">
            """,
            unsafe_allow_html=True,
        )
        st.image(img, use_container_width=True)
        st.markdown(
            f"""
                <div style="text-align:center; color:#fff1f2; font-weight:700; margin-top:0.4rem;">
                    {current_photo['title']} ({idx + 1} / {total}) — {current_photo['caption']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="romantic-card" style="padding:1rem; text-align:center;">
                <div style="font-weight:700; color:#be123c; margin-bottom:0.5rem;">
                    {current_photo['title']} &nbsp;•&nbsp; {idx + 1} of {total}
                </div>
            """,
            unsafe_allow_html=True,
        )
        st.image(img, use_container_width=True)
        st.markdown(
            f"""
                <div style="color:#881337; font-weight:600; margin-top:0.55rem; font-size:0.98rem;">
                    {current_photo['caption']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Controls: Previous | Enlarge/Close | Play/Pause Slideshow | Next
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("⬅️ Prev", key="gal_prev", type="secondary"):
            st.session_state.gallery_index = (idx - 1) % total
            st.rerun()
    with c2:
        lb_label = "Close 🔍" if st.session_state.gallery_lightbox else "Enlarge 🔍"
        if st.button(lb_label, key="gal_lightbox", type="secondary"):
            st.session_state.gallery_lightbox = not st.session_state.gallery_lightbox
            st.rerun()
    with c3:
        ss_label = "Pause ⏸️" if st.session_state.gallery_slideshow else "Slideshow ▶️"
        if st.button(ss_label, key="gal_slideshow", type="secondary"):
            st.session_state.gallery_slideshow = not st.session_state.gallery_slideshow
            st.rerun()
    with c4:
        if st.button("Next ➡️", key="gal_next"):
            st.session_state.gallery_index = (idx + 1) % total
            st.rerun()

    # Quick dot / number jump bar
    dot_cols = st.columns(total)
    for i in range(total):
        with dot_cols[i]:
            marker = f"💖 {i+1}" if i == idx else f"{i+1}"
            if st.button(marker, key=f"gal_dot_{i}", type="secondary" if i != idx else "primary"):
                st.session_state.gallery_index = i
                st.rerun()


@st.fragment(run_every=3)
def _slideshow_fragment() -> None:
    """Auto-advance gallery when slideshow is active."""
    if st.session_state.gallery_slideshow:
        total = min(len(GALLERY_PHOTOS), 7)
        if total > 0:
            st.session_state.gallery_index = (st.session_state.gallery_index + 1) % total
    _render_gallery_viewer()


def render_photo_gallery_screen() -> None:
    """Render Screen 8: Photo Gallery."""
    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center;">
            <h1 class="romantic-title">{GALLERY_TITLE}</h1>
            <p class="romantic-subtitle" style="font-style:italic;">"{GALLERY_MAIN_CAPTION}"</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.gallery_slideshow:
        _slideshow_fragment()
    else:
        _render_gallery_viewer()

    render_nav_buttons(
        back_screen="letter",
        next_screen="final",
        next_label="Next: Final Gift 🎁 →",
    )
