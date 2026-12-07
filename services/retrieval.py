import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "data.json"

def load_documents():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        documents = json.load(file)
    return documents

def search_documents(question, top_k=3):
    if not question or not question.strip():
        return []

    documents = load_documents()
    document_texts = [
        f"{doc['title']} {doc['category']} {doc['content']}"
        for doc in documents
    ]

    vectorizer = TfidfVectorizer()

    document_vectors = vectorizer.fit_transform(document_texts)

    question_vector = vectorizer.transform([question])

    scores = cosine_similarity(
        question_vector,
        document_vectors
    ).flatten()

    results = []

    for document, score in zip(documents, scores):
        if score > 0:
            results.append({
                **document,
                "score": round(float(score), 4)
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]