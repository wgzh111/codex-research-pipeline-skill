# Research Lab Agent Rules

Codex is the research pipeline operator for this repository.

## Invariants

- Work one stage at a time unless explicitly instructed otherwise.
- Keep state in files, not chat memory.
- Never write unsupported manuscript claims.
- Record missing papers, missing data, failed experiments, and weak evidence explicitly.
- Do not overwrite raw experiment outputs; create a new run folder.
- Stop at manual and mandatory gates.

## Stages

00_topic -> 01_literature -> 02_ideas -> 03_experiments -> 04_manuscript -> 05_review -> 06_release

## Evidence Policy

Every major claim must map to one of:
- paper card ID,
- bibliography entry,
- experiment result file,
- figure/table file,
- explicit user-provided fact.

Unsupported claims must be removed or marked TODO.
