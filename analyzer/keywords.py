from collections import Counter
import re

STOPWORDS = {
    "the", "is", "and", "a", "to", "of", "in", "it", "for", "on",
    "this", "that", "with", "as", "are", "was", "but"
}

def extract_keywords(text: str, top_n: int = 5) -> list:
    """
    Extracts top N keywords based on word frequency
    """
    words = re.findall(r"\b[a-z]{3,}\b", text)
    words = [w for w in words if w not in STOPWORDS]

    counter = Counter(words)
    return [word for word, _ in counter.most_common(top_n)]

