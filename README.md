# 🌐 AI Language Translation Tool (Internship-Grade Edition)

[![Python Version](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)
[![Code Style: PEP8](https://img.shields.io/badge/Code%20Style-PEP8-indigo.svg)](https://peps.python.org/pep-0008/)

An enterprise-ready, full-stack **AI Language Translation Web Application** built using **Python Flask**, **deep-translator**, and **Vanilla JavaScript (ES6)**. Designed with a sleek, modern **Glassmorphism UI**, dark/light themes, and rich accessibility features inspired by Google Translate and Microsoft Translator.

---

## 📖 Project Overview

The **AI Language Translation Tool** provides instantaneous neural language translation across **100+ languages**. It is engineered as a complete, modular, production-style software project suitable for internship submissions and real-world deployment.

### Key Highlights
- **No Paid APIs**: Built entirely on `deep-translator` (`GoogleTranslator`), ensuring free and reliable language translation.
- **Offline & Network Resilience**: Gracefully handles network loss with cached translation history and offline alert banners without crashing.
- **Zero Framework Bloat**: Custom CSS3 glassmorphism styling and Vanilla ES6 JavaScript without heavy frontend frameworks or Bootstrap.

---

## ✨ Features

### Core Capabilities
- **Instant Translation**: Real-time neural translation between 100+ languages.
- **Auto-Detect Source Language**: Intelligent script and word detection automatically identifies the input language.
- **Swap Languages**: One-click language and text swapping with smooth rotation animation.
- **Translation History**: Automatically persists up to 30 recent translations in browser `localStorage` with click-to-restore, copy, delete, and export capabilities.
- **Voice Input (Speech-to-Text)**: Natively integrated Web Speech API (`SpeechRecognition`) for microphone voice dictation.
- **Audio Listen (Text-to-Speech)**: Natively integrated `SpeechSynthesis` to read out translated text in natural pronunciations.
- **Download TXT**: Export structured translation results as downloadable `.txt` files.

### Professional UI/UX & Design Aesthetics
- **Modern Glassmorphism**: Ambient backdrop lighting, frosted glass cards, and smooth CSS transitions.
- **Dark & Light Themes**: Persistent theme switcher tailored with harmonious HSL colors and high contrast accessibility.
- **Character Counter**: Live character tracking with 5,000-character validation and visual warnings.
- **Typing Animation**: Neural engine typing animation effect for presenting translations smoothly.
- **Quick-Select Chips**: Instant access to popular languages (English, Hindi, Spanish, French, German, Chinese, Arabic, Japanese).

### Accessibility & Keyboard Shortcuts
- **ARIA Labeled**: Fully accessible keyboard navigation and ARIA attributes for screen readers.
- **Keyboard Shortcuts Modal**: Interactive reference table accessible via `?` or `Alt+K`.

| Action | Shortcut Key |
| :--- | :--- |
| **Translate Text** | <kbd>Enter</kbd> or <kbd>Ctrl</kbd> + <kbd>Enter</kbd> |
| **Swap Languages** | <kbd>Alt</kbd> + <kbd>S</kbd> |
| **Clear Input Text** | <kbd>Esc</kbd> |
| **Copy Translation** | <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>C</kbd> |
| **Listen (Text-to-Speech)** | <kbd>Alt</kbd> + <kbd>L</kbd> |
| **Voice Input (Mic)** | <kbd>Alt</kbd> + <kbd>V</kbd> |
| **Toggle Dark / Light Theme** | <kbd>Alt</kbd> + <kbd>T</kbd> |

---

## 🛠️ Technologies & Tech Stack

### Backend
- **Python 3.12**: Core runtime environment.
- **Flask 3.0.3**: Lightweight, robust web framework and API backend.
- **deep-translator 1.11.4**: Neural translation integration via `GoogleTranslator`.
- **WSGI / Gunicorn**: Production-grade application server ready.

### Frontend
- **HTML5**: Semantic markup with ARIA roles and custom error pages (`404.html`, `500.html`).
- **CSS3**: Custom HSL tokens, CSS Grid/Flexbox responsive layout, keyframe animations, and glassmorphism.
- **Vanilla JavaScript (ES6)**: Modern async `fetch()`, Web Speech API, Clipboard API, and Local Storage management.

---

## 📁 Folder Structure

```text
Language_Translation_Tool/
│
├── app.py                     # Main Flask Application & Route Handlers
├── translator.py              # Modular Translation Service & Exception Handling
├── config.py                  # Application Configuration & Security Settings
├── test_app.py                # Automated Test Suite (10 Comprehensive Tests)
├── requirements.txt           # Python Project Dependencies
├── README.md                  # Comprehensive Documentation
├── .gitignore                 # Git Ignored Files & Caches
├── LICENSE                    # MIT License
│
├── static/
│   ├── css/
│   │   └── style.css          # Full Custom CSS with Dark/Light Themes
│   ├── js/
│   │   ├── app.js             # Core App Controller, Speech, & History Logic
│   │   └── ui.js              # UI Manager (Theme, Toast, Modals, Spinners)
│   └── images/
│       └── logo.png           # Custom Brand Logo
│
├── templates/
│   ├── index.html             # Homepage & Dual-Card Translation Workspace
│   ├── 404.html               # Glassmorphic 404 Page Not Found
│   └── 500.html               # Glassmorphic 500 Internal Server Error
│
└── screenshots/
    ├── home.png               # Homepage UI Mockup
    └── translation.png        # Active Translation UI Mockup
```

---

## 🚀 Installation & Setup

### 1. Prerequisites
- **Python 3.10+** (Python 3.12 recommended)
- **pip** package manager

### 2. Clone or Navigate to Project
```bash
cd "Language Translation Tool"
```

### 3. Install Requirements
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

The application will start immediately on `http://localhost:5000`.

---

## 🧪 Testing

The repository includes a comprehensive automated test suite verifying 10 required translation and edge-case scenarios:

```bash
python test_app.py
```

### Test Coverage
1. `test_01_homepage_renders`: Validates HTTP GET `/` returns 200 OK.
2. `test_02_get_languages`: Validates HTTP GET `/languages` returns supported languages dictionary.
3. `test_03_english_to_hindi`: Verifies English → Hindi translation accuracy.
4. `test_04_hindi_to_english`: Verifies Hindi → English Devanagari translation accuracy.
5. `test_05_french_to_german`: Verifies French → German translation accuracy.
6. `test_06_auto_detect`: Verifies automatic source language identification (`source='auto'`).
7. `test_07_empty_input`: Validates empty/whitespace input returns clean 400 Bad Request error.
8. `test_08_large_text`: Validates input exceeding 5,000 characters returns 400 Bad Request error.
9. `test_09_special_characters_and_emoji`: Verifies punctuation and emoji translation handling.
10. `test_10_numbers`: Verifies numeric string translation handling.

---

## 🖼️ Screenshots

### 1. Homepage & Translation Workspace
![Homepage Dashboard](screenshots/home.png)

### 2. Active Translation & History
![Active Translation](screenshots/translation.png)

---

## 🔌 API Reference

### 1. Translate Text
- **Endpoint**: `POST /translate`
- **Content-Type**: `application/json`

#### Request Payload
```json
{
  "text": "Hello world",
  "source": "auto",
  "target": "hi"
}
```

#### Response (200 OK)
```json
{
  "translated_text": "नमस्ते दुनिया",
  "source": "en",
  "target": "hi",
  "character_count": 11,
  "time_taken_ms": 245.12,
  "status": "success"
}
```

#### Error Response (400 Bad Request)
```json
{
  "error": "Input text exceeds maximum length of 5000 characters. Provided length: 5005.",
  "code": "TextTooLongError",
  "status": "error"
}
```

---

### 2. Retrieve Supported Languages
- **Endpoint**: `GET /languages`

#### Response (200 OK)
```json
{
  "languages": {
    "af": "Afrikaans",
    "ar": "Arabic",
    "de": "German",
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "hi": "Hindi",
    "ja": "Japanese",
    "zh-cn": "Chinese (Simplified)"
  },
  "total": 133,
  "status": "success"
}
```

---

## 🔮 Future Improvements
1. **Document Translation (.pdf / .docx)**: Extend file upload parsing to translate entire Word and PDF files.
2. **Offline Local Models**: Integrate lightweight Hugging Face transformers (e.g., MarianMT / NLLB-200) for completely offline neural translation.
3. **Glossary & Custom Terminology**: Allow users to upload custom dictionary overrides for domain-specific terminology (e.g., medical or legal terms).
4. **Multi-Target Comparison**: Display simultaneous translations in up to 3 target languages side-by-side.

---

## ☁️ Deployment Guide

### Deploying with Gunicorn (Linux / Production Server)
1. Install WSGI server:
   ```bash
   pip install gunicorn
   ```
2. Run Gunicorn with 4 worker processes:
   ```bash
   gunicorn --workers=4 --bind=0.0.0.0:5000 "app:create_app()"
   ```

### Deploying on Render / Heroku / Railway
1. Include a `Procfile` in the repository root:
   ```text
   web: gunicorn "app:create_app()" --bind 0.0.0.0:$PORT
   ```
2. Set environment variable `PYTHON_VERSION=3.12.0`.
3. Connect your repository and deploy automatically.

---

## 📄 License
This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.
