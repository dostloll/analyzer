import argparse
import json
from analyzer.preprocess import clean_text
from analyzer.sentiment import analyze_sentiment
from analyzer.keywords import extract_keywords

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def main():
    parser = argparse.ArgumentParser(
        description="AI Text Analyzer CLI"
    )

    parser.add_argument(
        "text",
        nargs="?",
        help="Text to analyze"
    )

    parser.add_argument(
        "--file",
        help="Path to text file"
    )

    parser.add_argument(
        "--keywords",
        type=int,
        default=5,
        help="Number of keywords to extract"
    )

    parser.add_argument(
        "--pretty",
        action="store_true",
        help="Pretty JSON output"
    )

    args = parser.parse_args()

    if not args.text and not args.file:
        parser.error("Provide text or --file")

    raw_text = args.text if args.text else read_file(args.file)
    cleaned_text = clean_text(raw_text)

    sentiment = analyze_sentiment(cleaned_text)
    keywords = extract_keywords(cleaned_text, args.keywords)

    result = {
        "sentiment": sentiment,
        "keywords": keywords
    }

    if args.pretty:
        print(json.dumps(result, indent=4))
    else:
        print(json.dumps(result))

if __name__ == "__main__":
    main()

