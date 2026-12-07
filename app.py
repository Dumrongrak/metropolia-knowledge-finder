from flask import Flask, render_template, request
from services.retrieval import search_documents

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    question = request.form.get("question","").strip()

    if not question:
        return render_template(
            "index.html",
            error="Please enter a question."
        )
    results = search_documents(question)
    return render_template(
        "index.html",
        question=question,
        results=results
    )

if __name__ == "__main__":
    app.run(debug=True)