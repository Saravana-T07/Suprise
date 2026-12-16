"""
Screen 1: Welcome Screen with romantic greeting, floating hearts,
live browser-side Asia/Kolkata birthday countdown, and glowing Start button.
"""

from datetime import datetime, timedelta
import streamlit as st
import streamlit.components.v1 as components

from config.birthday_config import (
    BIRTHDAY_DATE,
    BIRTHDAY_TIMEZONE,
    RECIPIENT_NAME,
    WELCOME_BUTTON_TEXT,
    WELCOME_SUBTITLE,
    WELCOME_TITLE,
)
from components.navigation import go_to_screen


def _render_countdown() -> None:
    """Render a live JavaScript countdown synchronized to Asia/Kolkata (IST)."""
    try:
        bday_date = datetime.strptime(BIRTHDAY_DATE, "%Y-%m-%d").date()
    except ValueError:
        st.info("🎂 Every day is a celebration of you!")
        return

    next_day_str = (bday_date + timedelta(days=1)).strftime("%Y-%m-%d")
    target_iso_ist = f"{BIRTHDAY_DATE}T00:00:00+05:30"
    end_iso_ist = f"{next_day_str}T00:00:00+05:30"
    recipient_upper = RECIPIENT_NAME.upper()

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Quicksand:wght@600;700&display=swap');

        * {{
            box-sizing: border-box;
        }}
        html, body {{
            margin: 0;
            padding: 0;
            background: transparent;
            font-family: 'Quicksand', -apple-system, BlinkMacSystemFont, sans-serif;
            overflow: hidden;
            color: #4c0519;
        }}
        .wrapper {{
            position: relative;
            width: 100%;
            min-height: 210px;
            padding: 8px 4px 12px 4px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }}
        .status-caption {{
            text-align: center;
            font-size: clamp(0.95rem, 2.8vw, 1.12rem);
            font-weight: 700;
            color: #be123c;
            margin-bottom: 12px;
            text-shadow: 0 1px 8px rgba(244, 63, 94, 0.14);
            position: relative;
            z-index: 2;
        }}
        .countdown-grid {{
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 10px;
            width: 100%;
            max-width: 560px;
            position: relative;
            z-index: 2;
        }}
        .countdown-box {{
            background: linear-gradient(180deg, rgba(255, 255, 255, 0.96) 0%, #fff1f2 100%);
            border: 1.5px solid #fda4af;
            border-radius: 18px;
            padding: 14px 6px;
            text-align: center;
            box-shadow: 0 8px 20px rgba(244, 63, 94, 0.14), 0 0 14px rgba(251, 113, 133, 0.18);
            animation: cardGlow 2.4s ease-in-out infinite alternate;
        }}
        @keyframes cardGlow {{
            from {{ box-shadow: 0 8px 18px rgba(244, 63, 94, 0.12), 0 0 10px rgba(251, 113, 133, 0.14); }}
            to {{ box-shadow: 0 10px 24px rgba(225, 29, 72, 0.22), 0 0 18px rgba(244, 63, 94, 0.28); }}
        }}
        .countdown-num {{
            font-family: 'Playfair Display', Georgia, serif;
            font-size: clamp(1.5rem, 4.8vw, 2.25rem);
            font-weight: 700;
            color: #e11d48;
            line-height: 1.1;
            transition: transform 0.22s ease, opacity 0.22s ease;
            font-variant-numeric: tabular-nums;
        }}
        .countdown-num.tick {{
            transform: scale(1.08);
        }}
        .countdown-label {{
            font-size: clamp(0.66rem, 2vw, 0.78rem);
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #9f1239;
            margin-top: 5px;
        }}
        .tz-note {{
            margin-top: 10px;
            font-size: 0.76rem;
            font-weight: 600;
            color: #9f1239;
            opacity: 0.85;
            text-align: center;
            position: relative;
            z-index: 2;
        }}
        .celebration-card {{
            width: 100%;
            max-width: 580px;
            background: linear-gradient(135deg, rgba(255, 241, 242, 0.96), rgba(252, 231, 243, 0.96));
            border: 2px solid #e11d48;
            border-radius: 22px;
            padding: 24px 18px;
            text-align: center;
            box-shadow: 0 12px 30px rgba(225, 29, 72, 0.22);
            animation: cardGlow 1.5s ease-in-out infinite alternate;
            position: relative;
            z-index: 2;
        }}
        .celebration-title {{
            font-family: 'Playfair Display', Georgia, serif;
            font-size: clamp(1.35rem, 4.4vw, 2rem);
            font-weight: 700;
            color: #be123c;
            margin: 6px 0 4px 0;
            letter-spacing: 0.02em;
        }}
        .celebration-sub {{
            font-size: 0.98rem;
            font-weight: 600;
            color: #881337;
            margin-top: 6px;
        }}
        .after-card {{
            width: 100%;
            max-width: 580px;
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.92), rgba(255, 228, 230, 0.92));
            border: 1.5px solid #fb7185;
            border-radius: 20px;
            padding: 22px 18px;
            text-align: center;
            box-shadow: 0 10px 26px rgba(225, 29, 72, 0.14);
            position: relative;
            z-index: 2;
        }}
        #fxCanvas {{
            position: fixed;
            inset: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 1;
        }}
        .hearts-layer {{
            position: fixed;
            inset: 0;
            pointer-events: none;
            overflow: hidden;
            z-index: 1;
        }}
        .bday-heart {{
            position: absolute;
            bottom: -24px;
            animation: riseHeart linear infinite;
            opacity: 0.85;
            user-select: none;
        }}
        @keyframes riseHeart {{
            0% {{ transform: translateY(0) scale(0.8); opacity: 0; }}
            20% {{ opacity: 0.9; }}
            100% {{ transform: translateY(-260px) scale(1.2); opacity: 0; }}
        }}
        @media (max-width: 480px) {{
            .countdown-grid {{ gap: 7px; }}
            .countdown-box {{ padding: 11px 4px; border-radius: 14px; }}
        }}
        @media (prefers-reduced-motion: reduce) {{
            .countdown-box, .celebration-card, .bday-heart {{
                animation: none !important;
            }}
            .countdown-num {{ transition: none !important; }}
        }}
    </style>
    </head>
    <body>
        <canvas id="fxCanvas"></canvas>
        <div id="heartsLayer" class="hearts-layer" aria-hidden="true"></div>
        <div id="countdownRoot" class="wrapper" aria-live="polite"></div>

        <script>
        (function() {{
            const TARGET_DATE_STR = "{BIRTHDAY_DATE}";
            const TIMEZONE = "{BIRTHDAY_TIMEZONE}";
            const TARGET_START_MS = Date.parse("{target_iso_ist}");
            const TARGET_END_MS = Date.parse("{end_iso_ist}");
            const RECIPIENT_UPPER = "{recipient_upper}";

            const root = document.getElementById("countdownRoot");
            const canvas = document.getElementById("fxCanvas");
            const ctx = canvas.getContext("2d");
            const heartsLayer = document.getElementById("heartsLayer");
            const reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

            let timerId = null;
            let fxRafId = null;
            let celebrationStarted = false;
            let currentState = null;

            function getISTDateString(nowDate) {{
                const formatter = new Intl.DateTimeFormat("en-US", {{
                    timeZone: TIMEZONE,
                    year: "numeric",
                    month: "2-digit",
                    day: "2-digit"
                }});
                const parts = formatter.formatToParts(nowDate);
                const map = {{}};
                for (let i = 0; i < parts.length; i++) {{
                    map[parts[i].type] = parts[i].value;
                }}
                return map.year + "-" + map.month + "-" + map.day;
            }}

            function pad2(n) {{
                return String(Math.max(0, Math.floor(n))).padStart(2, "0");
            }}

            function resizeCanvas() {{
                canvas.width = window.innerWidth;
                canvas.height = window.innerHeight;
            }}

            function startBirthdayEffects() {{
                if (celebrationStarted) return;
                celebrationStarted = true;
                resizeCanvas();
                window.addEventListener("resize", resizeCanvas);

                // Floating hearts inside celebration banner
                const heartEmojis = ["❤️", "💖", "💕", "🎂", "✨"];
                let heartHtml = "";
                for (let i = 0; i < 14; i++) {{
                    const left = 4 + ((i * 7) % 92);
                    const dur = 3.2 + (i % 4) * 0.8;
                    const delay = (i % 5) * 0.5;
                    const size = 14 + (i % 3) * 5;
                    heartHtml += '<span class="bday-heart" style="left:' + left + '%;font-size:' + size + 'px;animation-duration:' + dur + 's;animation-delay:-' + delay + 's;">' + heartEmojis[i % heartEmojis.length] + '</span>';
                }}
                heartsLayer.innerHTML = heartHtml;

                // Confetti canvas animation
                const colors = ["#f43f5e", "#fb7185", "#e11d48", "#f472b6", "#c084fc", "#fbbf24"];
                const pieces = [];
                for (let i = 0; i < 75; i++) {{
                    pieces.push({{
                        x: Math.random() * canvas.width,
                        y: Math.random() * canvas.height - canvas.height,
                        w: Math.random() * 8 + 4,
                        h: Math.random() * 5 + 3,
                        color: colors[i % colors.length],
                        vx: (Math.random() - 0.5) * 2.0,
                        vy: Math.random() * 2.2 + 1.4,
                        rot: Math.random() * Math.PI * 2,
                        vRot: (Math.random() - 0.5) * 0.12
                    }});
                }}

                if (reducedMotion) {{
                    ctx.clearRect(0, 0, canvas.width, canvas.height);
                    for (let i = 0; i < pieces.length; i++) {{
                        const p = pieces[i];
                        ctx.fillStyle = p.color;
                        ctx.fillRect(p.x, Math.abs(p.y) % canvas.height, p.w, p.h);
                    }}
                    return;
                }}

                function drawFrame() {{
                    ctx.clearRect(0, 0, canvas.width, canvas.height);
                    for (let i = 0; i < pieces.length; i++) {{
                        const p = pieces[i];
                        p.x += p.vx;
                        p.y += p.vy;
                        p.rot += p.vRot;
                        if (p.y > canvas.height + 16) {{
                            p.y = -12;
                            p.x = Math.random() * canvas.width;
                        }}
                        ctx.save();
                        ctx.translate(p.x, p.y);
                        ctx.rotate(p.rot);
                        ctx.fillStyle = p.color;
                        ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
                        ctx.restore();
                    }}
                    fxRafId = window.requestAnimationFrame(drawFrame);
                }}
                drawFrame();
            }}

            function stopBirthdayEffects() {{
                if (fxRafId !== null) {{
                    window.cancelAnimationFrame(fxRafId);
                    fxRafId = null;
                }}
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                heartsLayer.innerHTML = "";
                celebrationStarted = false;
            }}

            function renderCountdownStructure() {{
                root.innerHTML =
                    '<div class="status-caption">Something special is waiting for you, {RECIPIENT_NAME}! ❤️</div>' +
                    '<div class="countdown-grid">' +
                        '<div class="countdown-box"><div id="cdDays" class="countdown-num">00</div><div class="countdown-label">Days</div></div>' +
                        '<div class="countdown-box"><div id="cdHours" class="countdown-num">00</div><div class="countdown-label">Hours</div></div>' +
                        '<div class="countdown-box"><div id="cdMins" class="countdown-num">00</div><div class="countdown-label">Minutes</div></div>' +
                        '<div class="countdown-box"><div id="cdSecs" class="countdown-num">00</div><div class="countdown-label">Seconds</div></div>' +
                    '</div>' +
                    '<div class="tz-note">19 December 2026 • 00:00:00 IST (Asia/Kolkata)</div>';
            }}

            function pulseEl(el, value) {{
                if (!el || el.textContent === value) return;
                el.textContent = value;
                if (!reducedMotion) {{
                    el.classList.add("tick");
                    setTimeout(function() {{ el.classList.remove("tick"); }}, 180);
                }}
            }}

            function update() {{
                const now = new Date();
                const nowMs = now.getTime();
                const istToday = getISTDateString(now);

                if (nowMs < TARGET_START_MS && istToday < TARGET_DATE_STR) {{
                    if (currentState !== "before") {{
                        stopBirthdayEffects();
                        renderCountdownStructure();
                        currentState = "before";
                    }}
                    const diffSec = Math.max(0, Math.floor((TARGET_START_MS - nowMs) / 1000));
                    const days = Math.floor(diffSec / 86400);
                    const hours = Math.floor((diffSec % 86400) / 3600);
                    const mins = Math.floor((diffSec % 3600) / 60);
                    const secs = diffSec % 60;

                    pulseEl(document.getElementById("cdDays"), String(days));
                    pulseEl(document.getElementById("cdHours"), pad2(hours));
                    pulseEl(document.getElementById("cdMins"), pad2(mins));
                    pulseEl(document.getElementById("cdSecs"), pad2(secs));
                }} else if (istToday === TARGET_DATE_STR || (nowMs >= TARGET_START_MS && nowMs < TARGET_END_MS)) {{
                    if (currentState !== "birthday") {{
                        currentState = "birthday";
                        root.innerHTML =
                            '<div class="celebration-card">' +
                                '<div style="font-size:2rem;">🎂🎉💖</div>' +
                                '<div class="celebration-title">HAPPY BIRTHDAY, ' + RECIPIENT_UPPER + '! ❤️</div>' +
                                '<div class="celebration-sub">Today is finally here — tap below to unwrap your surprises! ✨</div>' +
                            '</div>';
                        startBirthdayEffects();
                    }}
                }} else {{
                    if (currentState !== "after") {{
                        stopBirthdayEffects();
                        currentState = "after";
                        root.innerHTML =
                            '<div class="after-card">' +
                                '<div style="font-size:1.85rem; margin-bottom:4px;">🎂💖✨</div>' +
                                '<div class="celebration-title" style="font-size:clamp(1.15rem, 3.6vw, 1.55rem);">The celebration continues! Happy Birthday, {RECIPIENT_NAME}! ❤️</div>' +
                                '<div class="celebration-sub">Every day with you is worth celebrating 💕</div>' +
                            '</div>';
                    }}
                }}
            }}

            function cleanup() {{
                if (timerId !== null) {{
                    clearInterval(timerId);
                    timerId = null;
                }}
                stopBirthdayEffects();
            }}

            update();
            timerId = setInterval(update, 1000);
            window.addEventListener("beforeunload", cleanup);
            window.addEventListener("pagehide", cleanup);
        }})();
        </script>
    </body>
    </html>
    """
    components.html(html, height=225)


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

    st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([0.5, 2, 0.5])
    with col2:
        if st.button(WELCOME_BUTTON_TEXT, key="welcome_start_btn"):
            go_to_screen("passcode")
