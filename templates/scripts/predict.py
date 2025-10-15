"""Emotion prediction helpers.

This module exposes `predict_emotion(text)` which returns (label, confidence).
It will lazily load Hugging Face `transformers` pipeline when available. If the
library or model cannot be loaded, a small rule-based fallback is used instead
so the web app remains functional for testing and development.
"""
from typing import Tuple, Any, Optional

_MODEL_NAME = "j-hartmann/emotion-english-distilroberta-base"
_classifier: Optional[Any] = None


def _load_pipeline():
    global _classifier
    if _classifier is not None:
        return


    try:
        from transformers import pipeline
    except Exception:
        _classifier = None
        return

    # try to use GPU if available; if torch missing or no GPU, device=-1 for CPU
    device = -1
    try:
        import torch
        if torch.cuda.is_available():
            device = 0
    except Exception:
        device = -1

    try:
        _classifier = pipeline("text-classification", model=_MODEL_NAME, device=device)
    except Exception:
        new_func()

def new_func():
    _classifier = None


def _fallback_predict(text: str) -> Tuple[str, float, bool]:
    """A very small heuristic fallback for emotion detection.

    Returns a (label, confidence_percent) tuple.
    """
    t = text.lower()
    # simple keyword mapping
    mapping = {
        "happy": ["happy", "joy", "glad", "delighted", "pleased"],
        "sad": ["sad", "unhappy", "sorrow", "depressed"],
        "angry": ["angry", "mad", "furious", "irritat"],
        "fear": ["scared", "afraid", "fear", "terrified"],
        "surprise": ["surpris", "wow", "amazed"],
        "love": ["love", "adore", "cherish"],
    }

    for label, keywords in mapping.items():
        for kw in keywords:
            if kw in t:
                return label, 80.0, True

    # default neutral
    return "neutral", 50.0, True


def predict_emotion(text: str) -> Tuple[str, float, bool]:
    """Predict emotion for `text`.

    Returns (label, confidence_percent) where confidence_percent is a float
    between 0 and 100.
    """
    if not text:
        return "neutral", 0.0, False

    _load_pipeline()
    if _classifier is None:
        # Transformers not available or pipeline failed to load
        return _fallback_predict(text)

    try:
        result = _classifier(text, truncation=True)
        if not result:
            return "neutral", 0.0
        top = result[0]
        label = top.get("label", "unknown")
        score = float(top.get("score", 0.0))
        return label, round(score * 100.0, 2), False
    except Exception:
        return _fallback_predict(text)


__all__ = ["predict_emotion"]
