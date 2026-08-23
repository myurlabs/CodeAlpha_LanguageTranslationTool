# CodeAlpha_LanguageTranslationTool

An AI-powered multi-layer language translation tool built with Flask and Python, supporting 100+ languages with automatic source detection and resilient fallback translator clients.

## Run

```bash
pip install -r requirements.txt
python app.py
```

## API

- `GET /languages` → returns all supported languages (100+)
- `POST /translate` with JSON body:
  - `text` (required, non-empty, max 5000 chars)
  - `target_language` (required, language code or name)
  - `source_language` (optional, default: `auto`)

Responses use structured JSON error objects for validation and translation failures.
