from pathlib import Path
import json
import re

from flask import Flask, jsonify, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__)

with (BASE_DIR / "faqs.json").open("r", encoding="utf-8") as file:
    FAQS = json.load(file)

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "can", "do", "does",
    "for", "from", "how", "i", "if", "in", "is", "it", "me", "of", "on", "or",
    "should", "that", "the", "this", "to", "was", "what", "when", "where", "which",
    "with", "you", "your"
}


def preprocess(text):
    """Normalize, tokenize, remove stop words, and join text for TF-IDF matching."""
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return " ".join(token for token in tokens if token not in STOP_WORDS)


questions = [faq["question"] for faq in FAQS]
processed_questions = [preprocess(question) for question in questions]
vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
faq_vectors = vectorizer.fit_transform(processed_questions)


def find_answer(user_question):
    cleaned = preprocess(user_question)
    if not cleaned:
        return None, 0.0

    query_vector = vectorizer.transform([cleaned])
    scores = cosine_similarity(query_vector, faq_vectors)[0]
    best_index = int(scores.argmax())
    return FAQS[best_index], float(scores[best_index])


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    question = str(data.get("message", "")).strip()

    if not question:
        return jsonify({"error": "Please enter a question."}), 400
    if len(question) > 500:
        return jsonify({"error": "Question must be 500 characters or fewer."}), 400

    faq, score = find_answer(question)
    threshold = 0.18

    if faq is None or score < threshold:
        return jsonify({
            "answer": "I could not find a strong FAQ match. Try asking about courses, certificates, enrollment, deadlines, or payment.",
            "matched_question": None,
            "confidence": round(score, 3),
            "fallback": True
        })

    return jsonify({
        "answer": faq["answer"],
        "matched_question": faq["question"],
        "confidence": round(score, 3),
        "fallback": False
    })


@app.get("/api/faqs")
def get_faqs():
    return jsonify(FAQS)


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
