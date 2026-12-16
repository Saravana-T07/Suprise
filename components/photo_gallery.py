"""
Screen 8: Romantic Photo Gallery displaying 5-7 images with
Pillow optimization, graceful missing-file placeholders,
previous/next navigation, lightbox view, and slideshow controls.
"""

import base64
import html as html_lib
from io import BytesIO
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
def _load_optimized_image_b64(rel_path: str, max_dim: int = 1080) -> str:
    """Load, orient, and resize an image, returning a base64 JPEG data URI."""
    path = Path(rel_path)
    img_obj: Image.Image | None = None
    if path.exists() and path.is_file():
        try:
            with Image.open(path) as opened:
                opened = ImageOps.exif_transpose(opened).convert("RGB")
                opened.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
                img_obj = opened.copy()
        except Exception:
            img_obj = None

    if img_obj is None:
        img_obj = Image.new("RGB", (800, 600), (255, 228, 236))
        draw = ImageDraw.Draw(img_obj)
        draw.rounded_rectangle([24, 24, 776, 576], radius=24, outline=(225, 29, 72), width=4)
        draw.text((250, 285), "Photo Placeholder", fill=(159, 18, 57))

    buf = BytesIO()
    img_obj.save(buf, format="JPEG", quality=88, optimize=True)
    encoded = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def _render_gallery_viewer() -> None:
    """Render the active photo, controls, lightbox, and thumbnail selector."""
    photos = GALLERY_PHOTOS[:7]  # Enforce max 7 photographs
    total = len(photos)
    if total == 0:
        st.warning("No photos configured in config/gallery_config.py.")
        return

    idx = st.session_state.gallery_index % total
    current_photo = photos[idx]
    img_src = _load_optimized_image_b64(
        current_photo["path"],
        max_dim=1280 if st.session_state.gallery_lightbox else 1080,
    )
    title_html = html_lib.escape(current_photo["title"])
    caption_html = html_lib.escape(current_photo["caption"])

    # Lightbox or unified centered gallery card
    if st.session_state.gallery_lightbox:
        st.markdown(
            f"""
            <div class="gallery-lightbox-card">
                <div class="gallery-lightbox-stage">
                    <img src="{img_src}" alt="{title_html}" />
                </div>
                <div style="color:#fff1f2; font-weight:700; margin-top:0.75rem; font-size:1rem;">
                    {title_html} ({idx + 1} / {total}) — {caption_html}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="romantic-card gallery-card">
                <div style="font-weight:700; color:#be123c; margin-bottom:0.75rem; font-size:1rem;">
                    {title_html} &nbsp;•&nbsp; {idx + 1} of {total}
                </div>
                <div class="gallery-stage">
                    <img src="{img_src}" alt="{title_html}" />
                </div>
                <div style="color:#881337; font-weight:600; margin-top:0.8rem; font-size:0.98rem;">
                    {caption_html}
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
