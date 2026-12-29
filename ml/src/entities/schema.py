"""Entity schema and constants for Shakti ML Phase 2."""

from __future__ import annotations

ENTITY_TYPES = {
    "E01": "LOCATION",
    "E02": "DATE_TIME",
    "E03": "DURATION",
    "E04": "WEATHER_CONDITION",
    "E05": "TEMPERATURE",
    "E06": "TRAVEL_MODE",
    "E07": "ACTIVITY",
    "E08": "GROUP_SIZE",
    "E09": "BUDGET",
}

RESOLUTION_STATUSES = {
    "RESOLVED",
    "PARTIALLY_RESOLVED",
    "AMBIGUOUS",
    "UNRESOLVED",
    "MISSING_CONTEXT",
}

CONFIDENCE_TYPES = {"RULE_MATCH", "RULE_MATCH_WITH_CONTEXT"}
