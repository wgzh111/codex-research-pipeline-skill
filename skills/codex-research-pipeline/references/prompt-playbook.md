# Prompt Playbook

Use these prompts as compact stage starters. Replace bracketed values with project-specific details.

## Scaffold

```text
Use codex-research-pipeline. Scaffold a new research workspace at [path] for:
- field: [field]
- target venue: [venue]
- year range: [start]-[end]
Create the standard directory tree, AGENTS.md, pipeline.yaml, and initial stage files. Stop after scaffolding.
```

## Stage 00 Topic

```text
Use codex-research-pipeline. Execute Stage 00 only.
Read pipeline.yaml and any seed notes. Generate candidate research directions, rank them, select a recommended broad topic, and write 00_topic/topic_brief.md and 00_topic/search_plan.yaml.
Stop at the topic-selection checkpoint.
```

## Stage 01 Literature Library

```text
Use codex-research-pipeline. Execute Stage 01 only.
Read 00_topic/search_plan.yaml. Search metadata sources, deduplicate papers, create library/index.jsonl, update library/bib/references.bib, and record missing PDFs in library/manual_downloads.md.
Do not write a literature review yet.
```

## Stage 02 Literature Review

```text
Use codex-research-pipeline. Execute Stage 02 only.
Read library/index.jsonl and available PDFs. Create paper cards, topic-wise review files, and 01_literature/evidence_bank.md.
Separate factual paper claims from interpretation. Stop at checkpoint.
```

## Stage 03 Ideas

```text
Use codex-research-pipeline. Execute Stage 03 only.
Read topic reviews and evidence_bank.md. Generate grounded research ideas, critique each idea, rank them, and produce selected_idea.md.
Each idea must cite paper IDs from the evidence bank.
```

## Stage 04 Experiments

```text
Use codex-research-pipeline. Execute Stage 04 for [idea_id].
First write experiment_plan.md and stop for approval unless already approved. After approval, implement code under 03_experiments/[idea_id]/code, run smoke tests, run experiments, and save results, figures, logs, manifest, and audit.
```

## Stage 05 Manuscript and Figures

```text
Use codex-research-pipeline. Execute Stage 05 only.
Read selected idea, evidence bank, bibliography, experiment audit, and results. Build outline.md, figure_plan.md, and claim_evidence_table.md before drafting main.md or main.tex.
Use available scientific drawing skills for workflow and architecture diagrams. Prefer fireworks-tech-graph if installed; otherwise choose an installed drawing skill or code-native diagram format.
Do not include unsupported claims or figures without provenance.
```

## Stage 06 Review and Release

```text
Use codex-research-pipeline. Execute Stage 06 only.
Run domain, methods, writing, figure/readability, and adversarial reviews. Write revision_plan.md, revise the manuscript and figures, write response_to_reviewers.md, and produce integrity_report.md. If Overleaf release is configured, sync the release package to the target Overleaf project and write overleaf_sync_report.md.
Final output must state remaining risks and whether the paper is a draft or submission candidate.
```

## Status Check

```text
Use codex-research-pipeline. Inspect this research workspace and report:
- current stage
- completed artifacts
- missing required outputs
- next safe action
- gates requiring user approval
Do not modify files.
```


## Figure Plan Only

```text
Use codex-research-pipeline. Create or update 04_manuscript/figure_plan.md only.
Classify figures as: result plot, workflow diagram, architecture diagram, conceptual schematic, table, or appendix figure.
For each figure, choose the best generator: experiment code, fireworks-tech-graph, another scientific drawing skill, Mermaid, Graphviz, TikZ, matplotlib/seaborn, or manual TODO.
Stop before generating figures.
```

## Overleaf Release

```text
Use codex-research-pipeline. Release the current manuscript to Overleaf.
Read pipeline.yaml and references/overleaf-release.md. Prefer a configured write-capable Overleaf MCP. If unavailable, use the Overleaf Git remote if configured. If neither is available, prepare 06_release/overleaf_upload.zip and write exact manual upload instructions.
Do not expose or store Overleaf tokens in repository files.
```
