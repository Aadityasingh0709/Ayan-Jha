"""Reproducible multilingual text preprocessing and context-aware input building.

Preserves Devanagari (Hindi) and Roman (English/Hinglish) scripts without destructive
transliteration or translation.
"""

import re
import unicodedata

# Matches Unicode letters (including Devanagari \u0900-\u097F), marks (matras/nukta),
# digits, and whitespace; replaces other punctuation symbols with spaces.
_WHITESPACE_RE = re.compile(r"\s+")
_PUNCT_KEEP_DEVANAGARI_RE = re.compile(r"[^\w\s\u0900-\u097F]", flags=re.UNICODE)


def normalize_text(text: str | None, keep_punctuation: bool = True) -> str:
    """Normalize Unicode (NFC), lowercase Latin characters, and collapse whitespace.

    Devanagari combining marks (matras, anusvara, chandrabindu, nukta) are preserved.
    """
    if text is None:
        return ""
    s = unicodedata.normalize("NFC", str(text))
    s = s.casefold()
    if not keep_punctuation:
        s = _PUNCT_KEEP_DEVANAGARI_RE.sub(" ", s)
    s = _WHITESPACE_RE.sub(" ", s).strip()
    return s


def normalize_for_dedupe(text: str | None) -> str:
    """Aggressive whitespace/punctuation normalization for duplicate detection only."""
    return normalize_text(text, keep_punctuation=False)


def build_model_input(text_original: str | None, context_text: str | None = None) -> str:
    """Deterministically combine prior context (if present) and current utterance.

    Does NOT use gold `language` or `intent_label` so inference matches training.
    """
    utterance = normalize_text(text_original, keep_punctuation=True)
    ctx = normalize_text(context_text, keep_punctuation=True)
    if not utterance:
        return ""
    if ctx:
        return f"ctx: {ctx} | msg: {utterance}"
    return utterance
