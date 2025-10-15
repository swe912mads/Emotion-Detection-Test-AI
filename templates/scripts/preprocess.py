"""Text preprocessing helpers.

Provides `clean_text(text)` which lowercases, strips punctuation/numbers and
removes stopwords when NLTK is available. If NLTK is missing, it still returns
a cleaned string (without stopword removal) so the app stays functional.
"""
from typing import Set
import re
import string

# Try to import NLTK stopwords; fall back to empty set if unavailable
try:
    import nltk
    from nltk.corpus import stopwords

    try:
        nltk.data.find("corpora/stopwords")
    except LookupError:
        # attempt to download quietly; if this fails we'll still proceed
        try:
            nltk.download("stopwords", quiet=True)
        except Exception:
            pass

    STOPWORDS: Set[str] = set(stopwords.words("english"))
except Exception:
    STOPWORDS = set()


def clean_text(text: str) -> str:
    """Return a cleaned version of `text` suitable for prediction.

    Steps:
    - ensure string and lowercase
    - remove punctuation and digits
    - strip extra whitespace
    - remove stopwords if available
    """
    if not text:
        return ""

    s = str(text).lower()
    # remove punctuation
    s = s.translate(str.maketrans("", "", string.punctuation))
    # remove digits
    s = re.sub(r"\d+", "", s)
    # collapse whitespace
    tokens = [w for w in s.split() if w]
    if STOPWORDS:
        tokens = [w for w in tokens if w not in STOPWORDS]

    return " ".join(tokens)

__all__ = ["clean_text"]
