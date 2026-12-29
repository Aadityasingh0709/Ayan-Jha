"""Deterministic, multilingual rule and dictionary baseline for Phase 2."""

from __future__ import annotations

import re
from datetime import datetime, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from ml.src.entities.schema import ENTITY_TYPES

LOCATION_ALIASES = {
    "kolkata": "Kolkata",
    "कोलकाता": "Kolkata",
    "darjeeling": "Darjeeling",
    "delhi": "Delhi",
    "दिल्ली": "Delhi",
    "shimla": "Shimla",
    "शिमला": "Shimla",
    "manali": "Manali",
    "goa": "Goa",
    "mumbai": "Mumbai",
    "मुंबई": "Mumbai",
    "chennai": "Chennai",
    "bangalore": "Bangalore",
    "bengaluru": "Bengaluru",
    "jaipur": "Jaipur",
    "udaipur": "Udaipur",
    "nagpur": "Nagpur",
    "kochi": "Kochi",
    "dubai": "Dubai",
}

WEATHER_TERMS = {
    "rain": "RAIN",
    "rainy": "RAIN",
    "बारिश": "RAIN",
    "बरसात": "RAIN",
    "snow": "SNOW",
    "snowfall": "SNOW",
    "बर्फबारी": "SNOW",
    "heat": "HEAT",
    "heatwave": "HEAT",
    "गर्मी": "HEAT",
    "wind": "WIND",
    "हवा": "WIND",
    "humidity": "HUMIDITY",
    "नमी": "HUMIDITY",
    "storm": "STORM",
    "तूफान": "STORM",
    "fog": "FOG",
    "कोहरा": "FOG",
    "cloud": "CLOUD",
    "cloudy": "CLOUD",
    "बादल": "CLOUD",
}

TRAVEL_TERMS = {
    "train": "TRAIN",
    "ट्रेन": "TRAIN",
    "flight": "FLIGHT",
    "plane": "FLIGHT",
    "flight": "FLIGHT",
    "फ्लाइट": "FLIGHT",
    "car": "CAR",
    "कार": "CAR",
    "bus": "BUS",
    "बस": "BUS",
}

ACTIVITY_TERMS = {
    "trekking": "TREKKING",
    "ट्रेकिंग": "TREKKING",
    "camping": "CAMPING",
    "कैंपिंग": "CAMPING",
    "sightseeing": "SIGHTSEEING",
    "घूमना": "SIGHTSEEING",
    "hiking": "HIKING",
    "swimming": "SWIMMING",
}

LOCATION_ROLE_PATTERNS = [
    (re.compile(r"\b(?:from|origin)\b", re.I), "ORIGIN"),
    (re.compile(r"\b(?:to|for|in|at|visit|visiting)\b", re.I), "DESTINATION"),
]


def _entity(
    entity_type: str,
    surface: str,
    start: int,
    end: int,
    normalized: Any,
    role: str,
    language: str,
    confidence: float,
    status: str,
    rule: str,
    clarification: bool = False,
) -> dict[str, Any]:
    return {
        "entity_id": f"{entity_type}:{start}:{end}",
        "entity_type": entity_type,
        "surface_text": surface,
        "normalized_value": normalized,
        "semantic_role": role,
        "start_offset": start,
        "end_offset": end,
        "language": language,
        "confidence_score": confidence,
        "confidence_type": "RULE_MATCH",
        "resolution_status": status,
        "requires_clarification": clarification,
        "source_rule": rule,
    }


def _detect_language(text: str) -> str:
    if re.search(r"[\u0900-\u097F]", text):
        return "HI"
    latin = re.findall(r"[A-Za-z]+", text)
    hindi_markers = {"hai", "hain", "mein", "kal", "ke", "liye", "nahi", "chahiye", "kya"}
    if any(token.casefold() in hindi_markers for token in latin):
        return "HINGLISH"
    return "EN"


def _find_dictionary(text: str, dictionary: dict[str, str], entity_type: str, role: str, language: str) -> list[dict[str, Any]]:
    output = []
    flags = re.I | re.UNICODE
    for alias, normalized in sorted(dictionary.items(), key=lambda item: -len(item[0])):
        pattern = re.compile(rf"(?<!\w){re.escape(alias)}(?!\w)", flags)
        for match in pattern.finditer(text):
            output.append(
                _entity(
                    entity_type,
                    match.group(0),
                    match.start(),
                    match.end(),
                    normalized,
                    role,
                    language,
                    0.95,
                    "RESOLVED",
                    f"{entity_type}_dictionary",
                )
            )
    return output


def _extract_temperatures(text: str, language: str) -> list[dict[str, Any]]:
    output = []
    pattern = re.compile(r"(?<![\w])(-?\d+(?:\.\d+)?)\s*(°?\s*[CFcf]|°|degree(?:s)?\s*[CFcf])?", re.UNICODE)
    for match in pattern.finditer(text):
        value = match.group(1)
        unit_text = (match.group(2) or "").strip()
        unit = None
        if unit_text:
            normalized_unit = unit_text.upper().replace(" ", "")
            unit = "CELSIUS" if "C" in normalized_unit else "FAHRENHEIT" if "F" in normalized_unit else None
        status = "RESOLVED" if unit else "PARTIALLY_RESOLVED"
        output.append(
            _entity(
                "E05",
                match.group(0),
                match.start(),
                match.end(),
                {"value": float(value), "unit": unit},
                "TEMPERATURE",
                language,
                0.9 if unit else 0.75,
                status,
                "temperature_regex",
                not bool(unit),
            )
        )
    return output


def _extract_durations(text: str, language: str) -> list[dict[str, Any]]:
    output = []
    patterns = [
        (r"(\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s*(hours?|घंटे|घंटा)", "hours"),
        (r"(\d+|one|two|three|four|five|six|seven|eight|nine|ten)[- ]*(days?|din|दिन)", "days"),
        (r"(\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s*(nights?|raat|रात)", "nights"),
        (r"(\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s*(weeks?|haft[e]?|हफ्ते)", "weeks"),
        (r"(\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s*(months?|mahine|महीने)", "months"),
    ]
    number_map = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
    for pattern, unit in patterns:
        for match in re.finditer(pattern, text, re.I | re.UNICODE):
            raw = match.group(1).casefold()
            amount = int(raw) if raw.isdigit() else number_map[raw]
            iso = f"P{amount}{unit[0].upper()}"
            output.append(
                _entity(
                    "E03",
                    match.group(0),
                    match.start(),
                    match.end(),
                    {"amount": amount, "unit": unit, "iso8601": iso},
                    "TRIP_DURATION",
                    language,
                    0.95,
                    "RESOLVED",
                    "duration_regex",
                )
            )
    return output


def _extract_dates(
    text: str,
    language: str,
    reference_datetime: datetime | None,
    timezone_name: str | None,
) -> list[dict[str, Any]]:
    output = []
    expression_patterns = {
        "today": ["today", "आज"],
        "tomorrow": ["tomorrow", "कल", "kal"],
        "yesterday": ["yesterday", "कल था"],
        "this weekend": ["this weekend", "इस सप्ताहांत"],
        "next week": ["next week", "अगले सप्ताह"],
        "next friday": ["next friday", "अगले शुक्रवार"],
        "in three days": ["in three days", "तीन दिन बाद"],
    }
    for normalized, aliases in expression_patterns.items():
        for alias in aliases:
            for match in re.finditer(rf"(?<!\w){re.escape(alias)}(?!\w)", text, re.I | re.UNICODE):
                resolved = None
                status = "RESOLVED"
                if normalized in {"tomorrow", "today", "yesterday", "this weekend", "next week", "next friday", "in three days"}:
                    if reference_datetime is None or timezone_name is None:
                        status = "MISSING_CONTEXT"
                    else:
                        try:
                            ref = reference_datetime
                            if ref.tzinfo is None:
                                ref = ref.replace(tzinfo=ZoneInfo(timezone_name))
                            else:
                                ref = ref.astimezone(ZoneInfo(timezone_name))
                        except Exception:
                            status = "MISSING_CONTEXT"
                        else:
                            if normalized == "tomorrow":
                                resolved = (ref + timedelta(days=1)).date().isoformat()
                            elif normalized == "today":
                                resolved = ref.date().isoformat()
                            elif normalized == "yesterday":
                                resolved = (ref - timedelta(days=1)).date().isoformat()
                            elif normalized == "in three days":
                                resolved = (ref + timedelta(days=3)).date().isoformat()
                            elif normalized == "this weekend":
                                resolved = (ref + timedelta(days=(5 - ref.weekday()) % 7)).date().isoformat()
                            elif normalized == "next week":
                                resolved = (ref + timedelta(days=7)).date().isoformat()
                            elif normalized == "next friday":
                                resolved = (ref + timedelta(days=(4 - ref.weekday()) % 7 or 7)).date().isoformat()
                output.append(
                    _entity(
                        "E02",
                        match.group(0),
                        match.start(),
                        match.end(),
                        resolved if resolved is not None else normalized,
                        "FORECAST_DATE",
                        language,
                        0.9 if status == "RESOLVED" else 0.65,
                        status,
                        "relative_date_rule",
                        status == "MISSING_CONTEXT",
                    )
                )
    return output


def _extract_budgets(text: str, language: str) -> list[dict[str, Any]]:
    output = []
    pattern = re.compile(r"(₹|rs\.?|inr|\$|usd)\s*([\d,]+(?:\.\d+)?)|([\d,]+(?:\.\d+)?)\s*(₹|rs\.?|inr|\$|usd)", re.I)
    for match in pattern.finditer(text):
        currency = match.group(1) or match.group(4)
        amount = match.group(2) or match.group(3)
        normalized_currency = "INR" if currency and currency.upper().replace(".", "") in {"₹", "RS", "INR"} else "USD"
        output.append(
            _entity(
                "E09",
                match.group(0),
                match.start(),
                match.end(),
                {"amount": float(amount.replace(",", "")), "currency": normalized_currency},
                "BUDGET",
                language,
                0.95,
                "RESOLVED",
                "budget_regex",
            )
        )
    return output


def _extract_group_size(text: str, language: str) -> list[dict[str, Any]]:
    output = []
    pattern = re.compile(r"(family of\s+(\d+)|(\d+)\s*(?:adults?|people|persons?|लोग)|(\d+)\s*बच्चे)", re.I)
    for match in pattern.finditer(text):
        number = match.group(2) or match.group(3) or match.group(4)
        output.append(
            _entity(
                "E08",
                match.group(0),
                match.start(),
                match.end(),
                int(number),
                "GROUP_SIZE",
                language,
                0.9,
                "RESOLVED",
                "group_size_regex",
            )
        )
    return output


def extract_entities(
    text: str,
    *,
    previous_context: str | None = None,
    reference_datetime: datetime | None = None,
    timezone_name: str | None = None,
    intent_prediction: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Extract entities without requiring a gold language label."""
    if text is None:
        text = ""
    text = str(text)
    language = _detect_language(text)
    entities: list[dict[str, Any]] = []
    entities += _find_dictionary(text, LOCATION_ALIASES, "E01", "WEATHER_QUERY_LOCATION", language)
    entities += _extract_dates(text, language, reference_datetime, timezone_name)
    entities += _extract_durations(text, language)
    entities += _find_dictionary(text, WEATHER_TERMS, "E04", "WEATHER_CONDITION", language)
    entities += _extract_temperatures(text, language)
    entities += _find_dictionary(text, TRAVEL_TERMS, "E06", "TRAVEL_MODE", language)
    entities += _find_dictionary(text, ACTIVITY_TERMS, "E07", "ACTIVITY", language)
    entities += _extract_group_size(text, language)
    entities += _extract_budgets(text, language)

    if re.search(r"\b(?:there|wahan|वहाँ)\b", text, re.I | re.UNICODE) and previous_context:
        context_locations = _find_dictionary(previous_context, LOCATION_ALIASES, "E01", "WEATHER_QUERY_LOCATION", language)
        for item in context_locations:
            item["entity_id"] = f"E01:context:{item['start_offset']}:{item['end_offset']}"
            item["source_rule"] = "context_location_resolution"
            item["confidence_type"] = "RULE_MATCH_WITH_CONTEXT"
            item["semantic_role"] = "WEATHER_QUERY_LOCATION"
            item["surface_text"] = re.search(r"\b(?:there|wahan|वहाँ)\b", text, re.I | re.UNICODE).group(0)
            item["requires_clarification"] = False
            entities.append(item)

    entities.sort(key=lambda item: (item["start_offset"], item["end_offset"], item["entity_type"]))
    return {
        "text": text,
        "language": language,
        "entities": entities,
        "entity_count": len(entities),
        "intent_prediction": intent_prediction,
        "reference_datetime": reference_datetime.isoformat() if reference_datetime else None,
        "timezone": timezone_name,
    }
