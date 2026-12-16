# Personalized Birthday Surprise for Yuvasri ❤️

An interactive, romantic, multi-screen birthday surprise web application built with **Python** and **Streamlit**, ready for **Streamlit Community Cloud** deployment.

---

## ✨ Features & Journey

1. **Welcome Screen** — Romantic pink-and-rose greeting, floating hearts, and a configurable birthday countdown (gracefully handles upcoming, today, and past dates).
2. **Secret Passcode** — Interactive 4-digit keypad with animated error/success states and route protection for later screens.
3. **Birthday Greeting** — Animated birthday cake, floating balloons, confetti canvas, and playful interactive `"Yes!"` / `"Not yet!"` buttons.
4. **Rose Bouquet Surprise** — Animated red rose bouquet with falling petals and romantic messages.
5. **Balloon Popping Game** — 4 colorful balloons to pop, each revealing a personal message, with session-state progress tracking and confetti upon completion.
6. **Candle Wish** — Glowing birthday candle with optional browser mic test and a reliable tap-to-blow fallback, followed by smoke and confetti animations.
7. **Personalized Love Letter** — Animated envelope that opens to reveal a custom letter for Yuvasri.
8. **Photo Gallery** — Responsive 5–7 photo gallery with Pillow optimization, previous/next navigation, dot selectors, enlarged lightbox view, and play/pause slideshow.
9. **Final Gift Surprise** — Animated gift box opening to fireworks, confetti, hearts, a heartfelt closing message, and a **Replay Our Surprise** button.

---

## 🛠️ Local Execution

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

---

## ☁️ Streamlit Community Cloud Deployment

1. Push the complete project to a GitHub repository.
2. Open [https://share.streamlit.io/](https://share.streamlit.io/)
3. Sign in using GitHub.
4. Select the birthday surprise repository.
5. Select the branch containing the project.
6. Set the main file path to `streamlit_app.py`.
7. Click **Deploy**.
8. Wait for the application to build and launch.
9. Open the generated public URL and test the complete experience.

---

## ⚙️ Customization Guide

### 1. Changing the Passcode, Birthday Date, & Messages

Open [`config/birthday_config.py`](config/birthday_config.py):

- **Passcode:** Update `SECRET_PASSCODE = "0402"` to any 4-digit string.
- **Birthday Date:** Update `BIRTHDAY_DATE = "2026-12-19"` in `YYYY-MM-DD` format.
- **Recipient & Text:** Edit `RECIPIENT_NAME`, `WELCOME_TITLE`, `ROSE_MESSAGES`, `BALLOON_MESSAGES`, `LOVE_LETTER_BODY`, `FINAL_SURPRISE_MESSAGE`, etc.

### 2. Replacing the 5–7 Gallery Photographs

1. Place 5 to 7 photos (`.jpg`, `.jpeg`, or `.png`) inside `assets/images/gallery/` (for example `photo_1.jpg` through `photo_6.jpg`).
2. Open [`config/gallery_config.py`](config/gallery_config.py) and update the `GALLERY_PHOTOS` list with your relative file paths, titles, and captions.
3. Commit and push the images to GitHub so Streamlit Community Cloud can serve them.

---

## 📁 Project Structure

```text
├── streamlit_app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── config/
│   ├── birthday_config.py
│   └── gallery_config.py
├── components/
│   ├── styles.py
│   ├── animations.py
│   ├── navigation.py
│   ├── welcome.py
│   ├── passcode.py
│   ├── birthday_greeting.py
│   ├── rose_bouquet.py
│   ├── balloon_game.py
│   ├── candle_wish.py
│   ├── love_letter.py
│   ├── photo_gallery.py
│   └── final_surprise.py
└── assets/
    ├── images/
    │   ├── gallery/
    │   ├── birthday/
    │   └── decorations/
    └── fonts/
```
