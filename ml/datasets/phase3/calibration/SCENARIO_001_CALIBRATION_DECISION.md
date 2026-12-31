# Phase 3 Calibration Scenario 001

- **Scenario:** 001
- **Decision:** `USER_APPROVED_CALIBRATION_STANDARD`
- **Purpose:** Establish the initial relevance-grading standard for subsequent annotation.
- **Approval scope:** Calibration standard only; not completed relevance annotation.

| Candidate | Suggested grade | Calibration meaning |
|---|---:|---|
| A | 3 | Highly relevant |
| B | 2 | Relevant |
| C | 1 | Marginally relevant |
| D | 0 | Not relevant |

This decision is preserved separately from individual qrels judgments. It does
not populate `relevance_grade`, change `review_status`, or assign reviewer
identity/timestamps to any annotation row.
