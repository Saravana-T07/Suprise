"""
Screen 6: Candle Wish with glowing birthday candle, optional microphone
hint, reliable tap-to-blow fallback button, smoke animation, and confetti.
"""

import streamlit as st
import streamlit.components.v1 as components

from config.birthday_config import (
    CANDLE_BLOWN_MESSAGE,
    CANDLE_BLOWN_TITLE,
    CANDLE_SUBTITLE,
    CANDLE_TITLE,
)
from components.animations import render_confetti_canvas
from components.navigation import render_nav_buttons


def _render_candle_cake(blown: bool) -> None:
    """Render birthday cake with either a glowing flame or rising smoke."""
    flame_or_smoke = (
        """
        <!-- Rising Smoke -->
        <g class="smoke">
            <circle cx="95" cy="24" r="5" fill="#cbd5e1" opacity="0.7"/>
            <circle cx="101" cy="14" r="7" fill="#e2e8f0" opacity="0.55"/>
            <circle cx="93" cy="4" r="8" fill="#f1f5f9" opacity="0.4"/>
        </g>
        """
        if blown
        else """
        <!-- Glowing Flame -->
        <ellipse cx="95" cy="20" rx="18" ry="18" fill="#fef08a" opacity="0.35" class="glow"/>
        <g class="flame">
            <path d="M95 5 C104 17 104 28 95 31 C86 28 86 17 95 5 Z" fill="#f59e0b"/>
            <path d="M95 12 C99 19 99 27 95 29 C91 27 91 19 95 12 Z" fill="#fef08a"/>
        </g>
        """
    )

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
            height: 215px;
            overflow: hidden;
        }}
        .flame {{
            transform-origin: center bottom;
            animation: flicker 0.55s ease-in-out infinite alternate;
        }}
        .glow {{
            animation: pulse 1.2s ease-in-out infinite alternate;
        }}
        .smoke {{
            animation: rise 2.4s ease-out infinite;
        }}
        @keyframes flicker {{
            0% {{ transform: scaleY(1) rotate(-3deg); }}
            100% {{ transform: scaleY(1.15) rotate(3deg); }}
        }}
        @keyframes pulse {{
            0% {{ opacity: 0.25; transform: scale(0.95); }}
            100% {{ opacity: 0.5; transform: scale(1.1); }}
        }}
        @keyframes rise {{
            0% {{ transform: translateY(4px); opacity: 0.85; }}
            100% {{ transform: translateY(-22px); opacity: 0; }}
        }}
        @media (prefers-reduced-motion: reduce) {{
            .flame, .glow, .smoke {{ animation: none !important; }}
        }}
    </style>
    </head>
    <body>
        <svg width="200" height="190" viewBox="0 0 190 180" xmlns="http://www.w3.org/2000/svg">
            <ellipse cx="95" cy="166" rx="82" ry="10" fill="#fecdd3" stroke="#f43f5e" stroke-width="2"/>
            <rect x="28" y="114" width="134" height="48" rx="12" fill="#fb7185" stroke="#be123c" stroke-width="2"/>
            <path d="M28 128 Q45 140 62 128 Q79 116 95 128 Q111 140 128 128 Q145 116 162 128 L162 114 L28 114 Z" fill="#fff1f2"/>
            <rect x="46" y="72" width="98" height="44" rx="10" fill="#f43f5e" stroke="#be123c" stroke-width="2"/>
            <path d="M46 84 Q62 96 78 84 Q95 72 112 84 Q128 96 144 84 L144 72 L46 72 Z" fill="#ffe4e6"/>
            <rect x="89" y="38" width="12" height="34" rx="4" fill="#fffbeb" stroke="#f59e0b" stroke-width="1.5"/>
            <line x1="95" y1="38" x2="95" y2="30" stroke="#451a03" stroke-width="2"/>
            {flame_or_smoke}
        </svg>
    </body>
    </html>
    """
    components.html(html, height=215)


def _render_optional_mic_meter() -> None:
    """Optional browser microphone blow meter (does not gate progress)."""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        body {
            margin: 0;
            padding: 6px 0;
            background: transparent;
            font-family: sans-serif;
            text-align: center;
            color: #881337;
        }
        .mic-btn {
            background: #fff1f2;
            border: 1.5px solid #fda4af;
            color: #be123c;
            border-radius: 999px;
            padding: 6px 14px;
            font-size: 13px;
            font-weight: 700;
            cursor: pointer;
        }
        .mic-status {
            font-size: 12px;
            margin-top: 6px;
            color: #9f1239;
        }
    </style>
    </head>
    <body>
        <button class="mic-btn" id="micBtn">🎤 Optional: Test Mic Blow</button>
        <div class="mic-status" id="micStatus">Or simply tap the button below to blow out the candle!</div>
        <script>
        const btn = document.getElementById('micBtn');
        const status = document.getElementById('micStatus');
        btn.addEventListener('click', async () => {
            if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
                status.textContent = 'Microphone not supported here — use the tap button below!';
                return;
            }
            try {
                const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
                const ctx = new (window.AudioContext || window.webkitAudioContext)();
                const src = ctx.createMediaStreamSource(stream);
                const analyser = ctx.createAnalyser();
                analyser.fftSize = 256;
                src.connect(analyser);
                const data = new Uint8Array(analyser.frequencyBinCount);
                status.textContent = 'Blow gently toward your mic... 🌬️';
                let blown = false;
                function check() {
                    if (blown) return;
                    analyser.getByteFrequencyData(data);
                    const avg = data.reduce((a, b) => a + b, 0) / data.length;
                    if (avg > 45) {
                        blown = true;
                        status.textContent = '🌬️ Whoosh! Great blow! Now tap "Blow Out the Candle" below to seal your wish! ✨';
                        stream.getTracks().forEach(t => t.stop());
                        return;
                    }
                    requestAnimationFrame(check);
                }
                check();
            } catch (e) {
                status.textContent = 'Mic permission skipped — tap the button below to blow out the candle!';
            }
        });
        </script>
    </body>
    </html>
    """
    components.html(html, height=70)


def render_candle_wish_screen() -> None:
    """Render Screen 6: Candle Wish."""
    blown = st.session_state.candle_blown

    st.markdown(
        f"""
        <div class="romantic-card" style="text-align:center;">
            <h1 class="romantic-title">{CANDLE_TITLE}</h1>
            <p class="romantic-subtitle">{CANDLE_SUBTITLE}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _render_candle_cake(blown=blown)

    if not blown:
        _render_optional_mic_meter()
        col1, col2, col3 = st.columns([0.5, 2, 0.5])
        with col2:
            if st.button("Blow Out the Candle 🌬️🕯️", key="blow_candle_btn"):
                st.session_state.candle_blown = True
                st.rerun()
    else:
        st.markdown(
            f"""
            <div class="pin-success-banner">
                <div style="font-size:1.15rem; margin-bottom:0.3rem;">{CANDLE_BLOWN_TITLE}</div>
                <div style="font-weight:500;">{CANDLE_BLOWN_MESSAGE}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        render_confetti_canvas(height=160, mode="confetti")

    render_nav_buttons(
        back_screen="balloons",
        next_screen="letter",
        next_label="Next: Love Letter 💌 →",
        next_disabled=not blown,
    )
