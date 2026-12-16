"""
Reusable HTML/CSS/Canvas JavaScript animations for hearts, confetti,
fireworks, and falling rose petals.
"""

import random
import streamlit as st
import streamlit.components.v1 as components


def render_floating_hearts(count: int = 14) -> None:
    """Render subtle CSS floating hearts across the viewport."""
    hearts = ["❤️", "💖", "💕", "💗", "🌸"]
    rng = random.Random(42)  # Deterministic layout across reruns
    spans = []
    for i in range(count):
        left = rng.randint(2, 96)
        size = rng.randint(16, 30)
        duration = rng.uniform(9.0, 17.0)
        delay = rng.uniform(0.0, 10.0)
        emoji = hearts[i % len(hearts)]
        spans.append(
            f'<span class="floating-heart" style="left:{left}%;'
            f'font-size:{size}px;animation-duration:{duration:.1f}s;'
            f'animation-delay:-{delay:.1f}s;">{emoji}</span>'
        )
    html = f'<div class="floating-hearts-bg" aria-hidden="true">{"".join(spans)}</div>'
    st.markdown(html, unsafe_allow_html=True)


def render_confetti_canvas(height: int = 220, mode: str = "confetti") -> None:
    """
    Render a canvas-based confetti or fireworks+confetti animation
    using streamlit.components.v1.html.
    mode: 'confetti' | 'fireworks'
    """
    is_fireworks = "true" if mode == "fireworks" else "false"
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        html, body {{
            margin: 0;
            padding: 0;
            overflow: hidden;
            background: transparent;
            width: 100%;
            height: 100%;
        }}
        canvas {{
            display: block;
            width: 100%;
            height: 100%;
        }}
    </style>
    </head>
    <body>
    <canvas id="fxCanvas"></canvas>
    <script>
    (function() {{
        const reducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        const canvas = document.getElementById('fxCanvas');
        const ctx = canvas.getContext('2d');
        const fireworksMode = {is_fireworks};

        function resize() {{
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        }}
        resize();
        window.addEventListener('resize', resize);

        const colors = ['#f43f5e', '#fb7185', '#e11d48', '#f472b6', '#c084fc', '#fbbf24', '#ffffff'];
        const confetti = [];
        const sparks = [];

        function createConfetti(count) {{
            for (let i = 0; i < count; i++) {{
                confetti.push({{
                    x: Math.random() * canvas.width,
                    y: Math.random() * canvas.height - canvas.height,
                    w: Math.random() * 9 + 5,
                    h: Math.random() * 5 + 4,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    vx: (Math.random() - 0.5) * 2.2,
                    vy: Math.random() * 2.5 + 1.8,
                    rot: Math.random() * Math.PI * 2,
                    vRot: (Math.random() - 0.5) * 0.14
                }});
            }}
        }}

        function launchFirework() {{
            const cx = Math.random() * canvas.width * 0.7 + canvas.width * 0.15;
            const cy = Math.random() * canvas.height * 0.55 + canvas.height * 0.15;
            const col = colors[Math.floor(Math.random() * colors.length)];
            const count = 36;
            for (let i = 0; i < count; i++) {{
                const angle = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.2;
                const speed = Math.random() * 3.8 + 1.5;
                sparks.push({{
                    x: cx,
                    y: cy,
                    vx: Math.cos(angle) * speed,
                    vy: Math.sin(angle) * speed,
                    alpha: 1,
                    color: col,
                    size: Math.random() * 2.8 + 1.8
                }});
            }}
        }}

        createConfetti(fireworksMode ? 75 : 95);
        if (fireworksMode && !reducedMotion) {{
            launchFirework();
            setInterval(launchFirework, 1100);
        }}

        if (reducedMotion) {{
            // Draw one static celebratory frame
            for (const p of confetti) {{
                ctx.save();
                ctx.translate(p.x, Math.abs(p.y) % canvas.height);
                ctx.fillStyle = p.color;
                ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
                ctx.restore();
            }}
            return;
        }}

        function tick() {{
            ctx.clearRect(0, 0, canvas.width, canvas.height);

            for (const p of confetti) {{
                p.x += p.vx;
                p.y += p.vy;
                p.rot += p.vRot;
                if (p.y > canvas.height + 20) {{
                    p.y = -15;
                    p.x = Math.random() * canvas.width;
                }}
                ctx.save();
                ctx.translate(p.x, p.y);
                ctx.rotate(p.rot);
                ctx.fillStyle = p.color;
                ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
                ctx.restore();
            }}

            for (let i = sparks.length - 1; i >= 0; i--) {{
                const s = sparks[i];
                s.x += s.vx;
                s.y += s.vy;
                s.vy += 0.045;
                s.alpha -= 0.016;
                if (s.alpha <= 0) {{
                    sparks.splice(i, 1);
                    continue;
                }}
                ctx.save();
                ctx.globalAlpha = s.alpha;
                ctx.fillStyle = s.color;
                ctx.beginPath();
                ctx.arc(s.x, s.y, s.size, 0, Math.PI * 2);
                ctx.fill();
                ctx.restore();
            }}

            requestAnimationFrame(tick);
        }}
        tick();
    }})();
    </script>
    </body>
    </html>
    """
    components.html(html, height=height)
