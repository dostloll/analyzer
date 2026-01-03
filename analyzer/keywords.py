"""Keyword extraction module using TF-IDF and frequency analysis."""

from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from .preprocess import clean_text, remove_stopwords, tokenize

# Common tech skills for resume matching
TECH_SKILLS = {
    'python', 'javascript', 'java', 'c++', 'c#', 'ruby', 'go', 'rust', 'swift',
    'kotlin', 'typescript', 'php', 'sql', 'html', 'css', 'react', 'angular',
    'vue', 'node', 'nodejs', 'express', 'django', 'flask', 'fastapi', 'spring',
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'github',
    'gitlab', 'mongodb', 'postgresql', 'mysql', 'redis', 'elasticsearch',
    'graphql', 'rest', 'api', 'microservices', 'agile', 'scrum', 'devops',
    'ci/cd', 'linux', 'machine learning', 'ml', 'ai', 'deep learning',
    'tensorflow', 'pytorch', 'pandas', 'numpy', 'data science', 'analytics',
    'tableau', 'power bi', 'excel', 'figma', 'sketch', 'ui', 'ux'
}

# Soft skills for resume matching
SOFT_SKILLS = {
    'leadership', 'communication', 'teamwork', 'problem solving', 'analytical',
    'creative', 'organized', 'detail oriented', 'self motivated', 'adaptable',
    'collaborative', 'innovative', 'strategic', 'proactive', 'mentor',
    'presentation', 'negotiation', 'time management', 'project management'
}


def extract_keywords(text: str, top_n: int = 10) -> dict:
    """
    Extract keywords using TF-IDF and frequency analysis.
    
    Args:
        text: Input text
        top_n: Number of top keywords to return
        
    Returns:
        Dictionary with extracted keywords and skills
    """
    cleaned = clean_text(text)
    no_stopwords = remove_stopwords(cleaned)
    tokens = tokenize(no_stopwords)
    
    # Frequency-based keywords
    word_freq = Counter(tokens)
    freq_keywords = [word for word, count in word_freq.most_common(top_n) if len(word) > 2]
    
    # TF-IDF keywords (treating the text as a single document)
    tfidf_keywords = []
    if len(cleaned) > 10:
        try:
            vectorizer = TfidfVectorizer(max_features=top_n, stop_words='english')
            tfidf_matrix = vectorizer.fit_transform([cleaned])
            feature_names = vectorizer.get_feature_names_out()
            tfidf_keywords = list(feature_names)
        except ValueError:
            # Not enough content for TF-IDF
            pass
    
    # Extract tech skills mentioned
    text_lower = text.lower()
    found_tech_skills = [skill for skill in TECH_SKILLS if skill in text_lower]
    
    # Extract soft skills mentioned
    found_soft_skills = [skill for skill in SOFT_SKILLS if skill in text_lower]
    
    # Combine and deduplicate keywords
    all_keywords = list(set(freq_keywords + tfidf_keywords))[:top_n]
    
    return {
        "keywords": all_keywords,
        "tech_skills": found_tech_skills,
        "soft_skills": found_soft_skills,
        "word_count": len(tokens),
        "unique_words": len(set(tokens))
    }
