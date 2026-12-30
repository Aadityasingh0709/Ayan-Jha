"""Generate the unreviewed Phase 3 relevance-candidate pilot."""

from __future__ import annotations

import json
from pathlib import Path

PHASE3_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase3"
QUERY_PATH = PHASE3_DIR / "candidate_queries.jsonl"
QREL_PATH = PHASE3_DIR / "relevance_judgements_candidate.jsonl"

TEMPLATES = [
    ("EN", "What official guidance exists for extreme heat and health?"),
    ("EN", "What should travellers know about general travel health?"),
    ("EN", "How do public authorities define a disaster early warning system?"),
    ("EN", "What official tourism context is available for {place}?"),
    ("EN", "What hiking safety guidance does the competent park authority publish?"),
    ("EN", "What official entry-rule guidance applies for travel to {place}?"),
    ("HI", "भीषण गर्मी और स्वास्थ्य के लिए आधिकारिक मार्गदर्शन क्या है?"),
    ("HI", "यात्रियों के लिए सामान्य यात्रा स्वास्थ्य सलाह क्या है?"),
    ("HI", "आपदा प्रारंभिक चेतावनी प्रणाली को आधिकारिक स्रोत कैसे परिभाषित करता है?"),
    ("HI", "{place} के लिए आधिकारिक पर्यटन संदर्भ क्या है?"),
    ("HINGLISH", "Extreme heat aur health ke liye official guidance kya hai?"),
    ("HINGLISH", "International travel health ke liye general precautions kya hain?"),
    ("HINGLISH", "Disaster early warning system ka official meaning kya hai?"),
    ("HINGLISH", "{place} ke official tourism facts kya hain?"),
]

PLACES = ["India", "Japan", "Canada", "United States", "France", "Brazil"]


def build_candidate_dataset() -> dict[str, int]:
    PHASE3_DIR.mkdir(parents=True, exist_ok=True)
    queries = []
    qrels = []
    index = 1
    for language in ("EN", "HI", "HINGLISH"):
        language_templates = [template for template in TEMPLATES if template[0] == language]
        while sum(query["language"] == language for query in queries) < 40:
            template = language_templates[(index - 1) % len(language_templates)][1]
            query_text = template.format(place=PLACES[(index - 1) % len(PLACES)])
            query_id = f"P3Q-{index:04d}"
            queries.append(
                {
                    "query_id": query_id,
                    "text_original": query_text,
                    "language": language,
                    "domain": "HEALTH" if "health" in query_text.lower() or "स्वास्थ्य" in query_text else "GENERAL",
                    "jurisdiction": "GLOBAL",
                    "source_type": "LLM_GENERATED_UNREVIEWED",
                    "review_status": "UNREVIEWED",
                    "annotation_method": "PENDING",
                    "candidate_only": True,
                }
            )
            qrels.append(
                {
                    "query_id": query_id,
                    "document_id": "",
                    "chunk_id": "",
                    "relevance": 0,
                    "review_status": "UNREVIEWED",
                    "annotation_method": "PENDING",
                    "source_type": "LLM_GENERATED_UNREVIEWED",
                }
            )
            index += 1
    with QUERY_PATH.open("w", encoding="utf-8") as handle:
        for row in queries:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    with QREL_PATH.open("w", encoding="utf-8") as handle:
        for row in qrels:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return {"query_count": len(queries), "qrel_count": len(qrels)}


if __name__ == "__main__":
    print(json.dumps(build_candidate_dataset(), ensure_ascii=False, indent=2))
