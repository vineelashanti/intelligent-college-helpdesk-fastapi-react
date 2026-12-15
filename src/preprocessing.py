
import re
import nltk
from nltk.corpus import stopwords

def get_stop_words():
    """
    Load English stop words from NLTK.
    Preserve important negation words.
    """

    try:
        words = set(stopwords.words("english"))

    except LookupError:
        nltk.download("stopwords")
        words = set(stopwords.words("english"))

    important_words = {"no", "not", "nor", "never"}

    words = words - important_words

    return words

STOP_WORDS = get_stop_words()


def normalize_text(text):
    """
    Convert text into lowercase and remove
    unnecessary punctuation and extra spaces.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text = text.lower()

    text = re.sub(r"[^a-z0-9\s]", " ", text)

    text = re.sub(r"\s+", " ", text).strip()

    return text


def tokenize_text(text):
    """
    Split a sentence into individual words.
    """

    normalized_text = normalize_text(text)

    tokens = normalized_text.split()

    return tokens


def remove_stopwords(tokens):
    """
    Remove common English words while preserving
    important negation words.
    """

    filtered_tokens = [
        word for word in tokens
        if word not in STOP_WORDS
    ]

    return filtered_tokens


def preprocess_text(text):
    """
    Complete preprocessing pipeline:
    1. Normalize text
    2. Tokenize text
    3. Remove stop words
    4. Join remaining words
    """
    normalized_text = normalize_text(text)

    tokens = normalized_text.split()

    filtered_tokens = remove_stopwords(tokens)

    processed_text = " ".join(filtered_tokens)

    return processed_text

if __name__ == "__main__":

    sample_questions = [
        "HOW can I APPLY for Admission?",
        "What is the admission process?",
        "How do I download my hall ticket?",
        "Is hostel accommodation NOT available?",
        "Where can I find scholarship information?"
    ]

    for question in sample_questions:

        print("\nOriginal Question:")
        print(question)

        print("Normalized Text:")
        print(normalize_text(question))

        print("Tokens:")
        print(tokenize_text(question))

        print("After Stop-word Removal:")
        print(preprocess_text(question))

        print("-" * 50)
