"""
Global romantic styles, responsive layout rules, and theme CSS.
"""

import streamlit as st


def inject_global_styles() -> None:
    """Inject custom romantic pink-and-red CSS into the Streamlit app."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@600;700&family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Quicksand:wght@400;500;600;700&display=swap');

        :root {
            --pink-light: #fff1f2;
            --pink-soft: #ffe4e6;
            --rose-pink: #fb7185;
            --rose-vibrant: #f43f5e;
            --deep-red: #be123c;
            --wine-dark: #4c0519;
            --lavender-soft: #f5d0fe;
            --card-bg: rgba(255, 255, 255, 0.86);
            --card-border: rgba(244, 63, 94, 0.22);
        }

        /* Main app background */
        .stApp {
            background: linear-gradient(135deg, #fff1f2 0%, #ffe4e6 35%, #fce7f3 70%, #f5d0fe 100%);
            background-attachment: fixed;
            font-family: 'Quicksand', -apple-system, BlinkMacSystemFont, sans-serif;
            color: var(--wine-dark);
        }

        /* Hide default Streamlit chrome for a cleaner gift experience */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {
            background: transparent;
        }

        /* Main container sizing */
        .block-container {
            max-width: 760px !important;
            padding-top: 1.5rem !important;
            padding-bottom: 3rem !important;
        }

        /* Romantic Typography */
        .romantic-title {
            font-family: 'Playfair Display', Georgia, serif;
            color: var(--deep-red);
            text-align: center;
            font-weight: 700;
            font-size: clamp(1.85rem, 4.5vw, 2.75rem);
            line-height: 1.2;
            margin-bottom: 0.5rem;
            text-shadow: 0 2px 10px rgba(244, 63, 94, 0.14);
        }

        .romantic-script {
            font-family: 'Dancing Script', cursive;
            color: var(--rose-vibrant);
            font-size: clamp(1.4rem, 3.5vw, 2rem);
            text-align: center;
        }

        .romantic-subtitle {
            font-family: 'Quicksand', sans-serif;
            color: #881337;
            text-align: center;
            font-size: clamp(0.98rem, 2.5vw, 1.12rem);
            font-weight: 500;
            margin-bottom: 1.25rem;
            line-height: 1.55;
        }

        /* Glassmorphic romantic card */
        .romantic-card {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1.5px solid var(--card-border);
            border-radius: 24px;
            padding: 1.75rem 1.5rem;
            box-shadow: 0 14px 36px rgba(190, 18, 60, 0.10), 0 4px 12px rgba(244, 63, 94, 0.08);
            margin: 0.75rem 0 1.25rem 0;
            animation: fadeSlideUp 0.55s ease-out both;
        }

        /* Glowing primary-style buttons */
        div.stButton > button {
            width: 100%;
            border-radius: 999px !important;
            border: 1.5px solid rgba(255, 255, 255, 0.7) !important;
            background: linear-gradient(135deg, #f43f5e 0%, #e11d48 55%, #be123c 100%) !important;
            color: #ffffff !important;
            font-family: 'Quicksand', sans-serif !important;
            font-weight: 700 !important;
            font-size: 1.02rem !important;
            padding: 0.65rem 1.25rem !important;
            box-shadow: 0 6px 20px rgba(225, 29, 72, 0.30) !important;
            transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease !important;
        }

        div.stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 10px 26px rgba(225, 29, 72, 0.42) !important;
            filter: brightness(1.06) !important;
        }

        div.stButton > button:active {
            transform: translateY(0px) scale(0.98) !important;
        }

        div.stButton > button:disabled {
            background: linear-gradient(135deg, #fda4af 0%, #fecdd3 100%) !important;
            color: #9f1239 !important;
            opacity: 0.65 !important;
            box-shadow: none !important;
            transform: none !important;
        }

        /* Secondary button override via stButton[kind="secondary"] or custom wrapper */
        div[data-testid="stButton"] button[kind="secondary"] {
            background: rgba(255, 255, 255, 0.9) !important;
            color: #be123c !important;
            border: 1.5px solid #fda4af !important;
            box-shadow: 0 4px 12px rgba(190, 18, 60, 0.08) !important;
        }

        /* Progress Bar */
        .progress-wrapper {
            margin-bottom: 1.1rem;
        }
        .progress-meta {
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 0.85rem;
            font-weight: 700;
            color: #9f1239;
            margin-bottom: 0.4rem;
        }
        .progress-track {
            width: 100%;
            height: 10px;
            background: rgba(255, 255, 255, 0.75);
            border-radius: 999px;
            overflow: hidden;
            border: 1px solid rgba(244, 63, 94, 0.2);
        }
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #fb7185, #e11d48, #c026d3);
            border-radius: 999px;
            transition: width 0.45s ease;
        }

        /* Countdown boxes */
        .countdown-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 0.65rem;
            margin: 1rem 0;
        }
        .countdown-box {
            background: linear-gradient(180deg, #ffffff 0%, #fff1f2 100%);
            border: 1.5px solid #fecdd3;
            border-radius: 16px;
            padding: 0.75rem 0.35rem;
            text-align: center;
            box-shadow: 0 4px 12px rgba(244, 63, 94, 0.08);
        }
        .countdown-num {
            font-family: 'Playfair Display', serif;
            font-size: clamp(1.35rem, 4vw, 1.9rem);
            font-weight: 700;
            color: #e11d48;
            line-height: 1.1;
        }
        .countdown-label {
            font-size: 0.72rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #9f1239;
            margin-top: 0.2rem;
        }

        /* Passcode PIN dots */
        .pin-display {
            display: flex;
            justify-content: center;
            gap: 1rem;
            margin: 1.1rem 0 1.4rem 0;
        }
        .pin-dot {
            width: 48px;
            height: 54px;
            border-radius: 14px;
            border: 2px solid #fda4af;
            background: #ffffff;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            font-weight: 700;
            color: #e11d48;
            box-shadow: inset 0 2px 6px rgba(244, 63, 94, 0.08);
            transition: all 0.2s ease;
        }
        .pin-dot.filled {
            border-color: #e11d48;
            background: #fff1f2;
            transform: scale(1.05);
        }
        .pin-error-banner {
            background: #ffe4e6;
            border: 1.5px solid #f43f5e;
            color: #9f1239;
            border-radius: 14px;
            padding: 0.7rem 1rem;
            text-align: center;
            font-weight: 700;
            margin-bottom: 1rem;
            animation: shake 0.45s ease-in-out;
        }
        .pin-success-banner {
            background: linear-gradient(135deg, #fce7f3, #ffe4e6);
            border: 1.5px solid #e11d48;
            color: #881337;
            border-radius: 14px;
            padding: 0.85rem 1rem;
            text-align: center;
            font-weight: 700;
            margin-bottom: 1rem;
            animation: pulseGlow 1s ease-in-out infinite alternate;
        }

        /* Love Letter Paper */
        .letter-paper {
            background: linear-gradient(180deg, #fffdf9 0%, #fff5f7 100%);
            border: 2px solid #fecdd3;
            border-radius: 20px;
            padding: 2rem 2rem;
            box-shadow: 0 16px 40px rgba(190, 18, 60, 0.12);
            animation: fadeSlideUp 0.7s ease-out both;
            position: relative;
            text-align: left;
            max-width: 620px;
            margin: 0 auto;
        }
        .letter-salutation {
            font-family: 'Dancing Script', cursive;
            font-size: 1.85rem;
            color: #be123c;
            margin-bottom: 1rem;
            text-align: left;
        }
        .letter-paragraph {
            font-family: 'Playfair Display', Georgia, serif;
            font-size: 1.05rem;
            line-height: 1.85;
            color: #4c0519;
            margin-bottom: 1rem;
            text-align: left;
        }
        .letter-closing {
            font-family: 'Dancing Script', cursive;
            font-size: 1.65rem;
            color: #e11d48;
            margin-top: 1.25rem;
            line-height: 1.4;
            text-align: left;
        }

        /* Keyframes */
        @keyframes fadeSlideUp {
            from { opacity: 0; transform: translateY(14px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes shake {
            0%, 100% { transform: translateX(0); }
            20% { transform: translateX(-8px); }
            40% { transform: translateX(8px); }
            60% { transform: translateX(-6px); }
            80% { transform: translateX(6px); }
        }
        @keyframes pulseGlow {
            from { box-shadow: 0 0 8px rgba(244, 63, 94, 0.25); }
            to { box-shadow: 0 0 22px rgba(244, 63, 94, 0.55); }
        }

        /* Floating Hearts Overlay */
        .floating-hearts-bg {
            position: fixed;
            inset: 0;
            pointer-events: none;
            overflow: hidden;
            z-index: 0;
        }
        .floating-heart {
            position: absolute;
            bottom: -40px;
            opacity: 0.38;
            animation: floatUp linear infinite;
            user-select: none;
        }
        @keyframes floatUp {
            0% {
                transform: translateY(0) rotate(0deg) scale(0.85);
                opacity: 0;
            }
            15% {
                opacity: 0.42;
            }
            85% {
                opacity: 0.32;
            }
            100% {
                transform: translateY(-110vh) rotate(25deg) scale(1.15);
                opacity: 0;
            }
        }

        /* Gallery image framing (centered & organized for both landscape and portrait) */
        .gallery-card {
            padding: 1.25rem 1.25rem 1.15rem 1.25rem;
            text-align: center;
        }
        .gallery-stage {
            width: 100%;
            height: 460px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(255, 241, 242, 0.75);
            border: 1.5px solid rgba(251, 113, 133, 0.25);
            border-radius: 18px;
            padding: 0.65rem;
            box-sizing: border-box;
            overflow: hidden;
        }
        .gallery-stage img {
            max-width: 100%;
            max-height: 100%;
            width: auto;
            height: auto;
            object-fit: contain;
            border-radius: 14px;
            box-shadow: 0 10px 26px rgba(190, 18, 60, 0.16);
            display: block;
            margin: 0 auto;
        }
        .gallery-lightbox-card {
            background: rgba(76, 5, 25, 0.94);
            padding: 1.1rem;
            border-radius: 22px;
            border: 2px solid #fb7185;
            margin: 0.5rem 0 1rem 0;
            text-align: center;
            box-shadow: 0 18px 40px rgba(76, 5, 25, 0.28);
        }
        .gallery-lightbox-stage {
            width: 100%;
            max-height: 72vh;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
        }
        .gallery-lightbox-stage img {
            max-width: 100%;
            max-height: 70vh;
            width: auto;
            height: auto;
            object-fit: contain;
            border-radius: 14px;
            display: block;
            margin: 0 auto;
        }
        @media (max-width: 640px) {
            .gallery-stage {
                height: 360px;
            }
        }

        /* Mobile responsiveness */
        @media (max-width: 640px) {
            .block-container {
                padding-left: 0.9rem !important;
                padding-right: 0.9rem !important;
                padding-top: 1rem !important;
            }
            .romantic-card {
                padding: 1.25rem 1rem;
                border-radius: 18px;
            }
            .letter-paper {
                padding: 1.35rem 1.15rem;
            }
        }

        /* Reduced motion support */
        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
            }
            .floating-hearts-bg {
                display: none !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
