# Shakti Phase 3 — Qrels Annotation Execution Plan

## Batch structure

The 87 static knowledge query IDs are grouped sequentially into batches of
four query IDs, except for the final batch when fewer remain. Each batch contains
all candidate query–chunk rows for those query IDs.

## Workflow

1. Open the next `batch_*.csv` or matching XLSX working copy.
2. Review the exact query, language and complete candidate passage.
3. Enter a grade only after human judgement.
4. Enter reviewer identity and UTC timestamp.
5. Set review status to APPROVED, NEEDS_ADJUDICATION or REJECTED.
6. Record ambiguity or missing information in reviewer_notes.
7. Validate the batch before marking it complete.
8. Resume from the first PENDING row if interrupted.

Do not alter query IDs, chunk IDs, document IDs, source URLs or passage text.
Do not modify the locked source CSV/XLSX.
