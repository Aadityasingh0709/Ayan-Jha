"""Canonical constants and schema definitions for Shakti Phase 1."""

from pathlib import Path

ML_ROOT = Path(__file__).resolve().parents[2]
RAW_DATASET_PATH = ML_ROOT / "datasets" / "raw" / "shakti_phase1_llm_candidates_2026-12-29.csv"
PROCESSED_DIR = ML_ROOT / "datasets" / "processed"
MODELS_PROVISIONAL_DIR = ML_ROOT / "models" / "provisional"
EXPERIMENTS_DIR = ML_ROOT / "experiments"
DOCS_DIR = ML_ROOT / "docs"

EXPERIMENT_TAG = "PROVISIONAL_SYNTHETIC_CANDIDATE_EXPERIMENT"
MODEL_VERSION = "0.1.0-provisional"
RANDOM_SEED = 42

CANONICAL_INTENTS: dict[str, str] = {
    "I01": "CURRENT_WEATHER",
    "I02": "WEATHER_FORECAST",
    "I03": "HEAT_RISK",
    "I04": "TRAVEL_WEATHER",
    "I05": "PACKING_ADVICE",
    "I06": "ACTIVITY_SUGGESTION",
    "I07": "DESTINATION_DISCOVERY",
    "I08": "SAFETY_INFORMATION",
    "I09": "FOLLOW_UP",
    "I10": "CLARIFICATION",
    "I11": "OUT_OF_SCOPE",
    "I12": "UNKNOWN",
}

LABEL_TO_ID: dict[str, str] = {v: k for k, v in CANONICAL_INTENTS.items()}

ALLOWED_LANGUAGES: set[str] = {"EN", "HI", "HINGLISH"}

CONTEXT_REQUIRED_INTENTS: set[str] = {"I09", "I10"}

ALLOWED_REVIEW_RECOMMENDATIONS: set[str] = {
    "RECOMMEND_APPROVE",
    "RECOMMEND_EDIT",
    "RECOMMEND_REJECT",
    "HUMAN_ADJUDICATION",
}

EXPECTED_RAW_COLUMNS: list[str] = [
    "sample_id",
    "generator_id",
    "submission_id",
    "source_provider",
    "source_file",
    "source_row",
    "original_sample_id",
    "original_generator_id",
    "conversation_id",
    "turn_id",
    "segment_id",
    "text_original",
    "context_text",
    "language",
    "intent_id",
    "intent_label",
    "annotation_status",
    "confidence",
    "source_type",
    "variation_focus",
    "notes",
    "duplicate_count",
    "duplicate_sources",
    "dedupe_key_status",
    "near_duplicate_pair_count",
    "quality_flags",
    "human_review_decision",
    "human_review_notes",
    "candidate_readiness",
]

REQUIRED_NON_EMPTY_COLUMNS: list[str] = [
    "sample_id",
    "source_provider",
    "text_original",
    "language",
    "intent_id",
    "intent_label",
    "annotation_status",
    "source_type",
    "human_review_decision",
    "candidate_readiness",
]
