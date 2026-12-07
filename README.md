# Metropolia Knowledge Finder

An AI-powered academic knowledge discovery prototype
built with Python, Flask and traditional NLP techniques.

## Problem

Students may need to search through different sources
to find academic information and student support resources.

This prototype explores how an intelligent document
retrieval system could make information discovery easier.

## Solution

Metropolia Knowledge Finder allows users to ask questions
in natural language and retrieves relevant documents.

The application uses:

- TF-IDF for text vectorization
- Cosine Similarity for document similarity
- Similarity ranking to order search results
- Flask for the web application
- Jinja and HTML/CSS for the user interface

## Features

- Natural-language question input
- Document relevance ranking
- Similarity scores
- Source attribution
- Empty-query handling
- No-result handling
- Automated tests with pytest

## Technology Stack

- Python
- Flask
- scikit-learn
- HTML
- CSS
- pytest
- JSON

## Project Structure

```text
metropolia-knowledge-finder/
├── app.py
├── data/
│   └── data.json
├── services/
│   ├── __init__.py
│   └── retrieval.py
├── templates/
│   └── index.html
├── static/
│   └── css/
│       └── style.css
├── tests/
│   └── test_retrieval.py
├── screenshots/
│   └── home.png
│   └── search_results
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository.

2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate the environment.

   macOS / Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Run the Application

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

## Run Tests

```bash
python -m pytest -v
```

## Current Limitations

- Uses a small demonstration dataset.
- TF-IDF mainly matches terms and does not fully understand meaning.
- Similarity scores are not confidence scores.
- The application does not currently connect to an official Metropolia knowledge base.
- The document index is rebuilt for each search request.

## Future Improvements

- Use verified public Metropolia information sources.
- Add more document collections.
- Improve retrieval quality.
- Add explanations of matching terms.
- Cache the document index for better performance.

## Data Disclaimer

The current documents are demonstration data created
for this prototype. They are not official Metropolia
policies, guidance or institutional information.

## Screenshots

### Home Page
![HOME_Page](screenshots/home.png)

## Search Results
![Search_Results](screenshots/search-results.png)