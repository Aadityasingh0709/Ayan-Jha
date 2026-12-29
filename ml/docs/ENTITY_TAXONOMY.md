# Shakti Phase 2 — Entity Taxonomy

Phase 2 extracts nine deterministic entity categories:

| ID | Category | Example |
|---|---|---|
| E01 | LOCATION | Kolkata, Darjeeling, दिल्ली |
| E02 | DATE_TIME | tomorrow, this weekend, अगले शुक्रवार |
| E03 | DURATION | 3 days, one week |
| E04 | WEATHER_CONDITION | rain, snowfall, heat, wind |
| E05 | TEMPERATURE | 38°C, 100°F |
| E06 | TRAVEL_MODE | train, flight, car, bus |
| E07 | ACTIVITY | trekking, camping, sightseeing |
| E08 | GROUP_SIZE | family of four, 2 adults |
| E09 | BUDGET | ₹15,000, 500 dollars |

Offsets are Unicode character offsets and `end_offset` is exclusive. Entity type
and semantic role are separate fields. Relative date normalization requires an
explicit reference datetime and IANA timezone; otherwise `MISSING_CONTEXT` is
returned. No geographic coordinates or live place-provider lookup is performed.
