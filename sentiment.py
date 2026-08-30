"""Lexicon-based sentiment analyzer."""
import re

POSITIVE = {"good": 2, "great": 3, "excellent": 4, "love": 3, "amazing": 3,
            "happy": 2, "best": 3, "awesome": 3, "nice": 1, "perfect": 3}
NEGATIVE = {"bad": -2, "terrible": -3, "awful": -3, "hate": -3, "worst": -3,
            "poor": -2, "sad": -2, "horrible": -3, "worse": -2, "boring": -1}
NEGATORS = {"not", "never", "no", "neither", "hardly", "barely"}

def score(text: str) -> float:
    words = re.findall(r"[a-z']+", text.lower())
    total, count = 0.0, 0
    negate = False
    for w in words:
        if w in NEGATORS:
            negate = True
            continue
        s = POSITIVE.get(w, NEGATIVE.get(w, 0))
        if s:
            total += -s if negate else s
            count += 1
            negate = False
    return total / count if count else 0.0

def label(text: str) -> str:
    s = score(text)
    return "positive" if s > 0.2 else "negative" if s < -0.2 else "neutral"
