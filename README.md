# FAQ Chatbot

A lightweight, beginner-friendly FAQ assistant built with Python and Streamlit. It searches a curated FAQ knowledge base, ranks answers using TF-IDF similarity, and shows related questions when confidence is low.

## Features
- Clean Streamlit chat interface
- TF-IDF based semantic-ish matching using scikit-learn
- Confidence-aware fallback instead of pretending to know
- Editable JSON knowledge base
- Simple tests for retrieval logic

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Customize
Edit `data/faqs.json` to add your own questions and answers. Keep each item as an object with `question`, `answer`, and optional `category`.

## Tech stack
Python · Streamlit · scikit-learn

## Note
This project uses a local FAQ dataset. It does not call a paid LLM API or send user questions to an external service.
