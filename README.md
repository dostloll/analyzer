# AI Resume/Text Analyzer 📄🔍

A lightweight NLP tool that analyzes sentiment and extracts keywords from resumes and text.

## Features

- **Sentiment Analysis** - Detect positive, negative, or neutral sentiment using TextBlob & VADER
- **Keyword Extraction** - Extract important keywords using TF-IDF and frequency analysis  
- **Skill Detection** - Automatically identify tech skills and soft skills
- **Multiple Input Formats** - Supports text, TXT files, and PDF files
- **CLI Interface** - Easy-to-use command line interface
- **JSON Output** - Machine-readable JSON output for integrations

## Installation

```bash
# Clone the repository
git clone <repo-url>
cd analyzer

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Analyze Text Directly
```bash
python main.py -t "I am a skilled Python developer with 5 years of experience in React and AWS"
```

### Analyze a File
```bash
# Text file
python main.py -f resume.txt

# PDF file
python main.py -f resume.pdf
```

### Interactive Mode
```bash
python main.py -i
# Paste your text, then press Ctrl+D (Mac/Linux) or Ctrl+Z (Windows)
```

### JSON Output
```bash
python main.py -t "Your text here" --json
```

### Verbose Mode
```bash
python main.py -f resume.pdf -v
```

## Sample Output

```
==================================================
📊 ANALYSIS RESULTS
==================================================

🎭 SENTIMENT: POSITIVE 😊
   Confidence: 0.72
   Polarity: 0.45 (TextBlob)
   Subjectivity: 0.38

🔑 KEYWORDS:
   Top words: python, react, development, backend, experience

💻 TECH SKILLS DETECTED:
   python, react, api, docker, aws

🤝 SOFT SKILLS DETECTED:
   leadership, teamwork, communication

📈 STATS:
   Word count: 48
   Unique words: 35

==================================================
```

## Project Structure

```
analyzer/
├── analyzer/
│   ├── __init__.py
│   ├── sentiment.py      # Sentiment analysis (TextBlob + VADER)
│   ├── keywords.py       # Keyword extraction (TF-IDF)
│   └── preprocess.py     # Text preprocessing utilities
├── examples/
│   └── sample_output.json
├── main.py               # CLI entry point
├── requirements.txt
└── README.md
```

## Libraries Used

- **TextBlob** - Simple NLP library for sentiment analysis
- **VADER** - Valence Aware Dictionary for sentiment analysis
- **scikit-learn** - TF-IDF keyword extraction
- **NLTK** - Natural language processing toolkit
- **PyPDF2** - PDF text extraction

## License

MIT
