"""Construct traceable retrieval queries using Phase 1 and Phase 2 outputs."""

from __future__ import annotations

from typing import Any

from ml.src.retrieval.schemas import RetrievalContext


def build_query(
    text: str,
    intent_prediction: dict[str, Any] | None = None,
    entities: list[dict[str, Any]] | None = None,
    retrieval_context: RetrievalContext | None = None,
) -> tuple[str, dict[str, Any]]:
    parts = [text.strip()]
    filters: dict[str, Any] = {}
    if intent_prediction:
        filters["intent_id"] = intent_prediction.get("predicted_intent_id")
    selected_roles = {
        "WEATHER_QUERY_LOCATION",
        "DESTINATION",
        "FORECAST_DATE",
        "VISIT_DATE",
        "TRIP_DURATION",
    }
    entity_values = []
    for entity in entities or []:
        role = entity.get("semantic_role")
        if role in selected_roles:
            value = entity.get("normalized_value")
            if value:
                entity_values.append(str(value))
    if entity_values:
        parts.append(" ".join(dict.fromkeys(entity_values)))

    if retrieval_context is not None:
        filters["jurisdiction_context"] = {
            "country_code": retrieval_context.country_code,
            "region": retrieval_context.region,
            "destination": retrieval_context.destination,
            "requires_jurisdiction_specific_guidance": retrieval_context.requires_jurisdiction_specific_guidance,
        }
    return " ".join(parts), filters
