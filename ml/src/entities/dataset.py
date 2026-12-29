"""Build the unreviewed Phase 2 annotation-ready candidate dataset."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any

from ml.src.entities.extractor import extract_entities

PHASE2_DATASET_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase2"
RAW_PHASE1_PATH = Path(__file__).resolve().parents[2] / "datasets" / "raw" / "shakti_phase1_llm_candidates_2026-12-29.csv"
ANNOTATION_READY_PATH = PHASE2_DATASET_DIR / "shakti_phase2_annotation_ready_candidates.csv"
DATASET_REPORT_PATH = PHASE2_DATASET_DIR / "shakti_phase2_dataset_report.json"

ENTITY_ANNOTATION_COLUMNS = [
    "candidate_id",
    "text_original",
    "context_text",
    "language",
    "conversation_id",
    "turn_id",
    "entity_annotations",
    "entity_category_ids",
    "annotation_count",
    "source_type",
    "source_dataset",
    "source_row",
    "provenance",
    "review_status",
    "human_review_decision",
    "candidate_readiness",
]


GENERATED_TEMPLATES = [
    ("EN", "Is it going to rain in {location} tomorrow?", "WEATHER"),
    ("EN", "Plan a {duration} trip to {location} by {travel}.", "TRAVEL"),
    ("EN", "What will the temperature be in {location} this weekend?", "WEATHER"),
    ("EN", "I am travelling with family of {group} to {location}.", "TRAVEL"),
    ("EN", "We have a budget of ₹{budget} and want to go sightseeing.", "TRAVEL"),
    ("EN", "Can we go trekking near {location} in {duration}?", "ACTIVITY"),
    ("EN", "Will there be snowfall in {location} next Friday?", "WEATHER"),
    ("EN", "What should I pack for a {duration} trip by flight?", "TRAVEL"),
    ("EN", "Is 38°C too hot for camping with {group} people?", "WEATHER"),
    ("EN", "The trip from {origin} to {destination} is by bus.", "TRAVEL"),
    ("EN", "What about the weather there tomorrow?", "CONTEXT"),
    ("EN", "I meant {location}, not {other_location}.", "CONTEXT"),
    ("EN", "Maybe next week, or is that unclear?", "AMBIGUOUS"),
    ("EN", "Tomorrow?", "SHORT"),
    ("EN", "What is the weather?", "SHORT"),
    ("EN", "Will it rain?", "SHORT"),
    ("EN", "Book something for xyzzy.", "OUT_OF_SCOPE"),
    ("EN", "Could you sort this list?", "OUT_OF_SCOPE"),
    ("EN", "We need a 3-day stay with 2 adults and a $500 budget.", "TRAVEL"),
    ("EN", "Will humidity be high in {location} after 5 PM?", "WEATHER"),
    ("HI", "क्या कल {location} में बारिश होगी?", "WEATHER"),
    ("HI", "हम {duration} के लिए ट्रेन से {location} जा रहे हैं।", "TRAVEL"),
    ("HI", "अगले शुक्रवार को शिमला जाना है, क्या वहाँ बर्फबारी होगी?", "WEATHER"),
    ("HI", "चार लोगों के परिवार के लिए कैंपिंग और ट्रेकिंग की योजना है।", "ACTIVITY"),
    ("HI", "मेरा बजट ₹{budget} है और हमें घूमना है।", "TRAVEL"),
    ("HI", "कल का मौसम कैसा रहेगा?", "WEATHER"),
    ("HI", "तीन दिन बाद क्या मौसम रहेगा?", "WEATHER"),
    ("HI", "इस सप्ताहांत में 38°C गर्मी होगी?", "WEATHER"),
    ("HI", "बस से दिल्ली से जयपुर जाना है।", "TRAVEL"),
    ("HI", "क्या अगले सप्ताह घूमने जाना संभव है?", "TRAVEL"),
    ("HI", "वहाँ कल मौसम कैसा रहेगा?", "CONTEXT"),
    ("HI", "मेरे मतलब शिमला से है, मनाली नहीं।", "CONTEXT"),
    ("HI", "कल?", "SHORT"),
    ("HI", "मौसम?", "SHORT"),
    ("HINGLISH", "Kal {location} mein snowfall hone ke chances hain kya?", "WEATHER"),
    ("HINGLISH", "Hum {duration} ke liye {location} ja rahe hain, train se.", "TRAVEL"),
    ("HINGLISH", "Shukravaar ko {location} mein rain rahegi kya?", "WEATHER"),
    ("HINGLISH", "Family of {group} ke saath camping aur trekking plan hai.", "ACTIVITY"),
    ("HINGLISH", "Budget ₹{budget} hai, 2 adults hain.", "TRAVEL"),
    ("HINGLISH", "Kal Delhi se Jaipur bus se jaana hai.", "TRAVEL"),
    ("HINGLISH", "Agla Friday {location} mein 38°C heat rahegi?", "WEATHER"),
    ("HINGLISH", "Teen din baad weather kaisa rahega?", "WEATHER"),
    ("HINGLISH", "Wahan kal kya weather rahega?", "CONTEXT"),
    ("HINGLISH", "Mera matlab Shimla hai, Manali nahi.", "CONTEXT"),
    ("HINGLISH", "Kal?", "SHORT"),
    ("HINGLISH", "Weather?", "SHORT"),
]

LOCATION_PAIRS = [
    ("Kolkata", "Darjeeling", "Mumbai", "Delhi"),
    ("Goa", "Shimla", "Kochi", "Jaipur"),
    ("Manali", "Udaipur", "Nagpur", "Chennai"),
]


def _render_templates() -> list[dict[str, str]]:
    values = []
    for index in range(6):
        location, other, origin, destination = LOCATION_PAIRS[index % len(LOCATION_PAIRS)]
        for language, template, category in GENERATED_TEMPLATES:
            rendered = template.format(
                location=location,
                other_location=other,
                origin=origin,
                destination=destination,
                duration="3 days",
                travel="train",
                group=4,
                budget="15000",
            )
            values.append(
                {
                    "candidate_id": f"P2GEN-{len(values) + 1:04d}",
                    "text_original": rendered,
                    "context_text": "Previous turn: I am planning a trip to Darjeeling." if category == "CONTEXT" else "",
                    "language": language,
                    "conversation_id": f"P2CONV-{len(values) + 1:04d}",
                    "turn_id": "1",
                    "source_type": "LLM_GENERATED_UNREVIEWED",
                    "source_dataset": "PHASE2_GENERATED_CANDIDATE",
                    "source_row": str(index + 1),
                    "provenance": "Phase 2 synthetic candidate generated for annotation bootstrapping",
                    "review_status": "UNREVIEWED",
                    "human_review_decision": "PENDING",
                    "candidate_readiness": "CANDIDATE_ONLY_NOT_APPROVED",
                }
            )
    return values


def _phase1_rows() -> list[dict[str, str]]:
    output = []
    with RAW_PHASE1_PATH.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for index, row in enumerate(reader, start=1):
            output.append(
                {
                    "candidate_id": f"P2P1-{index:04d}",
                    "text_original": row["text_original"],
                    "context_text": row.get("context_text", ""),
                    "language": row["language"],
                    "conversation_id": row.get("conversation_id", ""),
                    "turn_id": row.get("turn_id", ""),
                    "source_type": "LLM_GENERATED_UNREVIEWED",
                    "source_dataset": "PHASE1_RAW_USER_MESSAGES",
                    "source_row": str(index),
                    "provenance": "Original Phase 1 user message reused as candidate text only; intent label excluded",
                    "review_status": "UNREVIEWED",
                    "human_review_decision": "PENDING",
                    "candidate_readiness": "CANDIDATE_ONLY_NOT_APPROVED",
                }
            )
    return output


def build_annotation_ready_dataset(output_path: Path = ANNOTATION_READY_PATH) -> dict[str, Any]:
    rows = _phase1_rows() + _render_templates()
    annotations = []
    for row in rows:
        extraction = extract_entities(
            row["text_original"],
            previous_context=row["context_text"] or None,
        )
        row["entity_annotations"] = json.dumps(extraction["entities"], ensure_ascii=False, separators=(",", ":"))
        row["entity_category_ids"] = "|".join(sorted({item["entity_type"] for item in extraction["entities"]}))
        row["annotation_count"] = str(len(extraction["entities"]))
        annotations.append(row)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=ENTITY_ANNOTATION_COLUMNS)
        writer.writeheader()
        writer.writerows(annotations)

    digest = hashlib.sha256(output_path.read_bytes()).hexdigest().upper()
    report = {
        "path": str(output_path),
        "sha256": digest,
        "row_count": len(annotations),
        "language_counts": {language: sum(row["language"] == language for row in annotations) for language in ("EN", "HI", "HINGLISH")},
        "entity_category_counts": {
            entity_type: sum(entity_type in row["entity_category_ids"].split("|") for row in annotations)
            for entity_type in ("E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08", "E09")
        },
        "review_status_counts": {"UNREVIEWED": sum(row["review_status"] == "UNREVIEWED" for row in annotations)},
        "source_dataset_counts": {
            source: sum(row["source_dataset"] == source for row in annotations)
            for source in ("PHASE1_RAW_USER_MESSAGES", "PHASE2_GENERATED_CANDIDATE")
        },
    }
    DATASET_REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


if __name__ == "__main__":
    print(json.dumps(build_annotation_ready_dataset(), ensure_ascii=False, indent=2))
