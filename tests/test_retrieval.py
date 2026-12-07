
from services.retrieval import search_documents


def test_empty_question():
    """An empty question should return an empty list."""

    results = search_documents("")

    assert results == []


def test_unrelated_question():
    """An unrelated question should return no results."""

    results = search_documents(
        "quantum physics spacecraft"
    )

    assert results == []


def test_library_search():
    """A library question should rank Library Services first."""

    results = search_documents(
        "Where can I find books and library resources?"
    )

    assert len(results) > 0

    assert results[0]["title"] == "Library Services"


def test_results_are_sorted():
    """Search results should be sorted by similarity score."""

    results = search_documents(
        "student study support and academic guidance",
        top_k=5
    )

    scores = [item["score"] for item in results]

    assert scores == sorted(scores, reverse=True)


def test_top_k_limit():
    """The search should respect the requested result limit."""

    results = search_documents(
        "student learning and academic support",
        top_k=2
    )

    assert len(results) <= 2
