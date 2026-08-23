# 🌐 AI Language Translation Tool (Internship-Grade Edition)

[![Python Version](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)
[![Code Style: PEP8](https://img.shields.io/badge/Code%20Style-PEP8-indigo.svg)](https://peps.python.org/pep-0008/)
[![Live Demo](https://img.shields.io/badge/Live-Vercel-brightgreen.svg)](https://language-translation-tool-tawny.vercel.app/)

> **🚀 Live Application Demo:** [https://language-translation-tool-tawny.vercel.app/](https://language-translation-tool-tawny.vercel.app/)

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
- **HTML5**: Semantic markup with ARIA roles and custom error pages (`404.html`, `500.html`)[cite: 1, 4, 5].
- **CSS3**: Custom HSL tokens, CSS Grid/Flexbox responsive layout, keyframe animations, and glassmorphism[cite: 1, 4, 5].
- **Vanilla JavaScript (ES6)**: Modern async `fetch()`, Web Speech API, Clipboard API, and Local Storage management[cite: 1, 4, 5].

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
