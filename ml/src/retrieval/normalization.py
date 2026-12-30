"""Unicode-safe text normalization for retrieval."""

from __future__ import annotations

import re
import unicodedata

_WHITESPACE = re.compile(r"\s+")
_TOKENS = re.compile(r"\w+", re.UNICODE)


def normalize_text(text: str) -> str:
    normalized = unicodedata.normalize("NFC", text or "")
    normalized = normalized.casefold()
    return _WHITESPACE.sub(" ", normalized).strip()


def tokenize(text: str) -> list[str]:
    return _TOKENS.findall(normalize_text(text))
