#!/usr/bin/env python3
"""Create a portable Codex research pipeline workspace."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


DIRS = [
    "library/papers_raw",
    "library/metadata",
    "library/bib",
    "00_topic",
    "01_literature/paper_cards",
    "01_literature/topics",
    "02_ideas",
    "03_experiments",
    "04_manuscript/figures",
    "04_manuscript/figures/src",
    "05_review/reviews",
    "06_release",
]


def write(path: Path, content: str, force: bool) -> None:
    if path.exists() and not force:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def agents_md() -> str:
    return """# Research Lab Agent Rules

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
"""


def pipeline_yaml(args: argparse.Namespace) -> str:
    return f"""project:
  name: "{args.name}"
  field: "{args.field}"
  target_venue: "{args.venue}"
  year_range: [{args.year_start}, {args.year_end}]
  language: "{args.language}"

sources:
  metadata:
    - openalex
    - semantic_scholar
    - arxiv
    - crossref
    - unpaywall
  pdf_policy: "auto_open_access_else_manual"
  bibliography: "library/bib/references.bib"

models:
  orchestrator: "codex"
  reviewer_panel:
    - domain
    - methods
    - writing
    - adversarial

gates:
  topic_selection: manual
  idea_selection: manual
  experiment_plan: manual
  manuscript_review: manual
  final_integrity: mandatory

paths:
  raw_papers: "library/papers_raw"
  metadata: "library/metadata"
  index: "library/index.jsonl"
  paper_cards: "01_literature/paper_cards"
  evidence_bank: "01_literature/evidence_bank.md"
  ideas: "02_ideas"
  experiments: "03_experiments"
  manuscript: "04_manuscript"
  review: "05_review"
  release: "06_release"

release:
  overleaf:
    enabled: false
    mode: "zip"
    project_id: ""
    project_name: ""
    git_remote: ""
    branch: "master"
    main_file: "main.tex"
    upload_dir: "06_release/overleaf_upload"
"""


def topic_brief(args: argparse.Namespace) -> str:
    return f"""# Topic Brief

Project: {args.name}
Field: {args.field}
Target venue: {args.venue}
Year range: {args.year_start}-{args.year_end}

## Candidate Directions

TODO: Generate 5-10 candidate research directions.

## Recommended Direction

TODO: Select one direction after ranking novelty, feasibility, evidence availability, and venue fit.

## Scope

In scope:
- TODO

Out of scope:
- TODO

## Checkpoint

Gate: topic_selection
Decision: pending
"""


def search_plan(args: argparse.Namespace) -> str:
    return f"""topic:
  field: "{args.field}"
  target_venue: "{args.venue}"
  year_range: [{args.year_start}, {args.year_end}]

queries:
  - name: "core"
    query: "TODO"
  - name: "recent_methods"
    query: "TODO"
  - name: "benchmarks"
    query: "TODO"

sources:
  - openalex
  - semantic_scholar
  - arxiv
  - crossref

screening:
  include:
    - "peer-reviewed or credible preprint"
    - "directly relevant to selected topic"
  exclude:
    - "not in target language unless essential"
    - "no method or empirical relevance"

manual_downloads:
  policy: "record missing full text in library/manual_downloads.md"
"""


def empty_bib() -> str:
    return "% Add verified BibTeX entries here.\n"


def manual_downloads() -> str:
    return """# Manual Downloads

Record papers that need manual PDF acquisition.

| paper_id | title | source URL | reason | status |
|---|---|---|---|---|
"""


def evidence_bank() -> str:
    return """# Evidence Bank

Use this file as the bridge from literature to ideas and manuscript claims.

| evidence_id | claim | paper_ids | strength | notes |
|---|---|---|---|---|
"""


def ranking() -> str:
    return """# Idea Ranking

| idea_id | title | novelty | feasibility | evidence | risk | decision |
|---|---|---:|---:|---:|---:|---|
"""


def figure_plan() -> str:
    return """# Figure Plan

| fig_id | type | purpose | evidence/source | generator | output path | status |
|---|---|---|---|---|---|---|
"""


def figure_manifest() -> str:
    return json.dumps({"figures": []}, indent=2)


def claim_table() -> str:
    return """# Claim Evidence Table

| claim_id | manuscript claim | evidence source | file/path | status |
|---|---|---|---|---|
"""


def init_index(project_dir: Path, force: bool) -> None:
    index = project_dir / "library/index.jsonl"
    if not index.exists() or force:
        index.write_text("", encoding="utf-8")
    schema = {
        "paper_id": "P0001",
        "title": "",
        "year": 2026,
        "authors": [],
        "venue": "",
        "doi": "",
        "arxiv_id": "",
        "s2_id": "",
        "openalex_id": "",
        "pdf_path": "",
        "source_urls": [],
        "topic_tags": [],
        "status": "metadata_only",
        "notes": "",
    }
    write(project_dir / "library/index.schema.example.json", json.dumps(schema, indent=2), force)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-dir", required=True, help="Workspace directory to create")
    parser.add_argument("--name", default="research_project")
    parser.add_argument("--field", default="TBD")
    parser.add_argument("--venue", default="TBD")
    parser.add_argument("--year-start", type=int, default=2021)
    parser.add_argument("--year-end", type=int, default=2026)
    parser.add_argument("--language", default="en")
    parser.add_argument("--force", action="store_true", help="Overwrite existing template files")
    args = parser.parse_args()

    project_dir = Path(args.project_dir).expanduser().resolve()
    project_dir.mkdir(parents=True, exist_ok=True)

    for rel in DIRS:
        directory = project_dir / rel
        directory.mkdir(parents=True, exist_ok=True)
        write(directory / ".gitkeep", "", args.force)

    write(project_dir / "AGENTS.md", agents_md(), args.force)
    write(project_dir / "pipeline.yaml", pipeline_yaml(args), args.force)
    write(project_dir / "00_topic/topic_brief.md", topic_brief(args), args.force)
    write(project_dir / "00_topic/search_plan.yaml", search_plan(args), args.force)
    write(project_dir / "library/bib/references.bib", empty_bib(), args.force)
    write(project_dir / "library/manual_downloads.md", manual_downloads(), args.force)
    write(project_dir / "01_literature/evidence_bank.md", evidence_bank(), args.force)
    write(project_dir / "02_ideas/ranking.md", ranking(), args.force)
    write(project_dir / "04_manuscript/figure_plan.md", figure_plan(), args.force)
    write(project_dir / "04_manuscript/figures/figure_manifest.json", figure_manifest(), args.force)
    write(project_dir / "04_manuscript/claim_evidence_table.md", claim_table(), args.force)
    init_index(project_dir, args.force)

    print(f"Created research workspace: {project_dir}")
    print("Next: ask Codex to execute Stage 00 using codex-research-pipeline.")


if __name__ == "__main__":
    main()
