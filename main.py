#!/usr/bin/env python3
"""
AI Resume/Text Analyzer CLI
Analyzes text for sentiment and extracts keywords.
"""

import argparse
import json
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from analyzer.preprocess import clean_text
from analyzer.sentiment import analyze_sentiment
from analyzer.keywords import extract_keywords


def read_pdf(file_path: str) -> str:
    """Extract text from PDF file."""
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except ImportError:
        print("Error: PyPDF2 not installed. Run: pip install PyPDF2")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading PDF: {e}")
        sys.exit(1)


def read_text_file(file_path: str) -> str:
    """Read text from a file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


def analyze_text(text: str, verbose: bool = False) -> dict:
    """
    Perform full analysis on text.
    
    Args:
        text: Input text to analyze
        verbose: Include detailed analysis
        
    Returns:
        Analysis results dictionary
    """
    # Clean the text
    cleaned = clean_text(text)
    
    # Get sentiment analysis
    sentiment = analyze_sentiment(text)
    
    # Get keywords
    keywords = extract_keywords(text)
    
    result = {
        "sentiment": sentiment,
        "keywords": keywords
    }
    
    if verbose:
        result["cleaned_text"] = cleaned[:500] + "..." if len(cleaned) > 500 else cleaned
    
    return result


def print_results(results: dict, output_format: str = "pretty"):
    """Print analysis results."""
    if output_format == "json":
        print(json.dumps(results, indent=2))
    else:
        # Pretty print
        print("\n" + "="*50)
        print("📊 ANALYSIS RESULTS")
        print("="*50)
        
        # Sentiment
        sent = results["sentiment"]
        emoji = "😊" if sent["sentiment"] == "positive" else "😐" if sent["sentiment"] == "neutral" else "😔"
        print(f"\n🎭 SENTIMENT: {sent['sentiment'].upper()} {emoji}")
        print(f"   Confidence: {sent['confidence']}")
        print(f"   Polarity: {sent['polarity']} (TextBlob)")
        print(f"   Subjectivity: {sent['subjectivity']}")
        
        # Keywords
        kw = results["keywords"]
        print(f"\n🔑 KEYWORDS:")
        print(f"   Top words: {', '.join(kw['keywords'][:8])}")
        
        if kw["tech_skills"]:
            print(f"\n💻 TECH SKILLS DETECTED:")
            print(f"   {', '.join(kw['tech_skills'])}")
        
        if kw["soft_skills"]:
            print(f"\n🤝 SOFT SKILLS DETECTED:")
            print(f"   {', '.join(kw['soft_skills'])}")
        
        print(f"\n📈 STATS:")
        print(f"   Word count: {kw['word_count']}")
        print(f"   Unique words: {kw['unique_words']}")
        
        if "cleaned_text" in results:
            print(f"\n📝 CLEANED TEXT PREVIEW:")
            print(f"   {results['cleaned_text'][:200]}...")
        
        print("\n" + "="*50)


def main():
    parser = argparse.ArgumentParser(
        description="AI Resume/Text Analyzer - Analyze sentiment and extract keywords",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py -t "I am a skilled Python developer with 5 years experience"
  python main.py -f resume.pdf
  python main.py -f resume.txt --json
  python main.py --interactive
        """
    )
    
    input_group = parser.add_mutually_exclusive_group()
    input_group.add_argument('-t', '--text', type=str, help='Text to analyze')
    input_group.add_argument('-f', '--file', type=str, help='File to analyze (PDF or TXT)')
    input_group.add_argument('-i', '--interactive', action='store_true', help='Interactive mode')
    
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    text = None
    source = "text"
    
    if args.file:
        file_path = Path(args.file)
        if not file_path.exists():
            print(f"Error: File not found: {args.file}")
            sys.exit(1)
        
        source = str(file_path)
        if file_path.suffix.lower() == '.pdf':
            text = read_pdf(args.file)
        else:
            text = read_text_file(args.file)
            
    elif args.text:
        text = args.text
        
    elif args.interactive:
        print("\n🔍 AI Resume/Text Analyzer")
        print("-" * 30)
        print("Enter/paste your text (press Ctrl+D or Ctrl+Z when done):\n")
        try:
            lines = []
            while True:
                try:
                    line = input()
                    lines.append(line)
                except EOFError:
                    break
            text = '\n'.join(lines)
        except KeyboardInterrupt:
            print("\n\nExiting...")
            sys.exit(0)
    else:
        # Default: show help
        parser.print_help()
        print("\n💡 Quick start: python main.py -t \"Your text here\"")
        sys.exit(0)
    
    if not text or len(text.strip()) < 10:
        print("Error: Please provide text with at least 10 characters")
        sys.exit(1)
    
    # Perform analysis
    results = analyze_text(text, verbose=args.verbose)
    results["input_source"] = source
    results["character_count"] = len(text)
    
    # Output results
    output_format = "json" if args.json else "pretty"
    print_results(results, output_format)


if __name__ == "__main__":
    main()