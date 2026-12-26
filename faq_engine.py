"""FAQ retrieval engine using TF-IDF cosine similarity."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_faqs(path: str | Path = "data/faqs.json") -> list[dict[str, Any]]:
    """Load and validate FAQ entries from a JSON file."""
    file_path = Path(path)
    with file_path.open("r", encoding="utf-8") as file:
        faqs = json.load(file)
    if not isinstance(faqs, list) or not faqs:
        raise ValueError("The FAQ file must contain a non-empty list.")
    for index, item in enumerate(faqs):
        if not isinstance(item, dict) or not item.get("question") or not item.get("answer"):
            raise ValueError(f"FAQ entry {index} must contain question and answer.")
    return faqs


class FAQEngine:
    """Ranks FAQ questions and returns the closest answer."""

    def __init__(self, faqs: list[dict[str, Any]], threshold: float = 0.16):
        if not faqs:
            raise ValueError("At least one FAQ is required.")
        self.faqs = faqs
        self.threshold = threshold
        self.questions = [item["question"] for item in faqs]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        self.question_matrix = self.vectorizer.fit_transform(self.questions)

    def ask(self, query: str) -> dict[str, Any]:
        query = query.strip()
        if not query:
            return {"matched": False, "answer": "Please enter a question.", "score": 0.0, "related": []}

        query_vector = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.question_matrix).flatten()
        best_index = int(scores.argmax())
        best_score = float(scores[best_index])
        related_indices = scores.argsort()[::-1][:3]
        related = [self.faqs[int(i)]["question"] for i in related_indices if scores[int(i)] > 0]

        if best_score < self.threshold:
            return {
                "matched": False,
                "answer": "I couldn't find a confident answer in my FAQ knowledge base. Try one of the related questions or add this topic to data/faqs.json.",
                "score": best_score,
                "related": related,
            }

        item = self.faqs[best_index]
        return {
            "matched": True,
            "answer": item["answer"],
            "category": item.get("category", "General"),
            "matched_question": item["question"],
            "score": best_score,
            "related": related,
        }
