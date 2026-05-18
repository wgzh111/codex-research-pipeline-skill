# Stage Contracts

Use these contracts as blocking acceptance criteria. A stage is incomplete until all required outputs exist or missing items are explicitly recorded as manual TODOs.

## 00 Topic and Background

Inputs:
- User research direction, target venue, target field, year range.
- Optional seed papers, lab preferences, available compute, datasets.

Required actions:
- Generate 5-10 candidate directions.
- Rank candidates by novelty, feasibility, lab fit, data availability, and publishability.
- Define the selected broad direction, scope boundaries, search queries, venues, and exclusion criteria.

Required outputs:
- `00_topic/topic_brief.md`
- `00_topic/search_plan.yaml`

Gate:
- Manual approval required before literature acquisition.

## 01 Literature Library

Inputs:
- `00_topic/search_plan.yaml`
- Metadata APIs or manual sources.

Required actions:
- Query metadata sources.
- Deduplicate by DOI, arXiv ID, Semantic Scholar ID, title similarity, and year.
- Download open PDFs when permitted.
- Record papers requiring manual download.
- Create or update BibTeX.

Required outputs:
- `library/index.jsonl`
- `library/bib/references.bib`
- `library/manual_downloads.md`
- PDFs under `library/papers_raw/` when available.

Minimum `index.jsonl` fields:

```json
{"paper_id":"P0001","title":"","year":2026,"authors":[],"venue":"","doi":"","arxiv_id":"","s2_id":"","openalex_id":"","pdf_path":"","source_urls":[],"topic_tags":[],"status":"metadata_only|pdf_available|screened|excluded","notes":""}
```

Gate:
- Proceed only when the selected topic has enough papers for review or the user approves a smaller corpus.

## 02 Topic-wise Review

Inputs:
- `library/index.jsonl`
- PDFs and metadata.

Required actions:
- Create one paper card per screened paper.
- Group papers by topic, method family, benchmark/dataset, and research gap.
- Write one topic review Markdown file per subtopic.
- Build an evidence bank of claims that can later support ideas and the manuscript.

Required outputs:
- `01_literature/paper_cards/Pxxxx.md`
- `01_literature/topics/<topic>.md`
- `01_literature/evidence_bank.md`

Paper card template:

```md
# P0001 - Short Title

Metadata:
- Year:
- Venue:
- DOI/arXiv/S2:
- PDF:

Research problem:
Method:
Data and experimental setup:
Key findings:
Important evidence for our project:
Limitations:
Reproducibility notes:
Possible follow-up ideas:
Confidence:
```

Gate:
- Manual approval recommended before idea generation if coverage is uneven.

## 03 Idea Generation

Inputs:
- Topic reviews.
- Evidence bank.
- Project constraints.

Required actions:
- Generate multiple ideas grounded in literature gaps.
- For each idea, write background, hypothesis, novelty, minimal experiment, expected result, risk, and citations.
- Critique ideas from novelty, feasibility, evidence, compute, and venue fit.
- Rank ideas and recommend one primary idea plus backup.

Required outputs:
- `02_ideas/I001/idea.md`, etc.
- `02_ideas/ranking.md`
- `02_ideas/selected_idea.md`

Idea template:

```md
# I001 - Idea Title

One-line thesis:
Background:
Literature gap:
Hypothesis:
Proposed method:
Minimum viable experiment:
Required data/code:
Expected evidence:
Risks and failure modes:
Related paper IDs:
Decision:
```

Gate:
- Manual approval required before experiment planning.

## 04 Experiment

Inputs:
- `02_ideas/selected_idea.md`
- Literature evidence and known baselines.

Required actions:
- Write an experiment plan before code.
- Implement baseline and proposed method where feasible.
- Run smoke tests before long runs.
- Save raw outputs, processed tables, figures, logs, and environment details.
- Create an experiment audit stating what passed, failed, and what cannot be claimed.

Required outputs:
- `03_experiments/<idea_id>/experiment_plan.md`
- `03_experiments/<idea_id>/code/`
- `03_experiments/<idea_id>/runs/<run_id>/`
- `03_experiments/<idea_id>/results/`
- `03_experiments/<idea_id>/figures/`
- `03_experiments/<idea_id>/experiment_manifest.json`
- `03_experiments/<idea_id>/experiment_audit.md`

Gate:
- Manual approval required before writing paper results.

## 05 Manuscript and Figures

Inputs:
- Selected idea.
- Evidence bank.
- Experiment audit and results.
- Figure assets from experiments, if any.

Required actions:
- Draft outline before full text.
- Build `figure_plan.md` before manuscript drafting. Include result plots, method workflow diagrams, architecture diagrams, ablation tables, and any conceptual figures.
- Use scientific drawing skills when available. Prefer `fireworks-tech-graph` for technical workflow/architecture diagrams when installed. Use other drawing skills, Mermaid, Graphviz, TikZ, matplotlib, seaborn, or draw.io-compatible exports when better suited.
- Build `claim_evidence_table.md` mapping each major claim to paper IDs, result files, figures, or tables.
- Write manuscript sections.
- Insert citations only from `library/bib/references.bib`.
- Mark weak claims as TODO or remove them.
- Ensure every figure has a source file, caption, and evidence/provenance entry.

Required outputs:
- `04_manuscript/outline.md`
- `04_manuscript/figure_plan.md`
- `04_manuscript/claim_evidence_table.md`
- `04_manuscript/main.md` or `main.tex`
- `04_manuscript/figures/`
- `04_manuscript/figures/figure_manifest.json`

Gate:
- Manual approval required before review.

## 06 Review, Revision, and Release

Inputs:
- Manuscript draft.
- Claim evidence table.
- Bibliography.
- Experiment outputs.

Required actions:
- Run at least five reviews: domain, methods, writing, figure/readability, adversarial.
- Convert review findings into a revision plan.
- Revise the manuscript and figures.
- Verify every citation exists, every referenced figure/table exists, and every numeric result maps to a result file.
- Package final outputs.
- If `pipeline.yaml` configures Overleaf release, sync via write-capable Overleaf MCP first; otherwise use Overleaf Git integration; otherwise produce a ZIP upload package.

Required outputs:
- `05_review/reviews/domain_review.md`
- `05_review/reviews/methods_review.md`
- `05_review/reviews/writing_review.md`
- `05_review/reviews/figure_review.md`
- `05_review/reviews/adversarial_review.md`
- `05_review/revision_plan.md`
- `05_review/response_to_reviewers.md`
- `06_release/final.md` or `final.tex`
- `06_release/integrity_report.md`
- `06_release/overleaf_sync_report.md` when Overleaf sync is requested
- `06_release/overleaf_upload.zip` when MCP/Git sync is unavailable

Final gate:
- Mandatory. Do not call the paper submission-ready if citations, claims, or result provenance fail verification.
