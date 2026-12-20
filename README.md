# CodeAlpha FAQ Chatbot

A complete FAQ chatbot built for **CodeAlpha Artificial Intelligence Internship Task 2**.

Suggested GitHub repository name: `CodeAlpha_FAQChatbot`.

## Features

- A curated FAQ dataset
- Text normalization and tokenization
- Stop-word removal
- TF-IDF vectorization
- Cosine-similarity FAQ matching
- Confidence threshold and fallback response
- Responsive chat interface
- Suggested questions and quick replies
- Character limit and loading/error states
- REST API endpoints

## NLP approach

The application converts FAQ questions and user input into cleaned tokens, builds TF-IDF vectors with unigram and bigram features, and uses cosine similarity to find the closest FAQ. A low-confidence match produces a fallback response instead of an unrelated answer.

## Run locally

```cmd
cd "F:\SAAD\CodeAlpha Internship\CodeAlpha_FAQChatbot"
"F:\SAAD\CodeAlpha Internship\.venv\Scripts\python.exe" app.py
```

Open `http://127.0.0.1:5000`.

## Test

```cmd
"F:\SAAD\CodeAlpha Internship\.venv\Scripts\python.exe" -m pytest tests -v
```

## API

- `GET /api/faqs` — returns all FAQs
- `POST /api/chat` — sends `{ "message": "How many tasks do I need?" }`

## Project structure

- `app.py` — Flask server and NLP matching logic
- `faqs.json` — FAQ questions and answers
- `templates/index.html` — chatbot page
- `static/styles.css` — responsive interface styles
- `static/app.js` — browser chat behavior
- `tests/test_app.py` — endpoint and matching tests
