---
name: codex-research-pipeline
description: End-to-end Codex-operated academic research pipeline for topic discovery, literature acquisition, local paper library organization, topic-wise literature review, evidence banking, idea generation and ranking, experiment design and execution, manuscript drafting, scientific figure and flowchart planning, paper review, revision, integrity checks, Overleaf/MCP or Git-based publication upload, and release packaging. Use when the user asks to build, run, scaffold, migrate, or standardize a research workflow, auto-research pipeline, research-to-paper process, paper pipeline, literature-review-to-experiment workflow, Codex research lab workflow, or Chinese requests such as "科研pipeline", "自动科研流程", "选题到论文", "文献综述到实验和论文", "论文审稿修改流程".
---

# Codex Research Pipeline

## Purpose

Operate a portable, file-backed research pipeline where Codex is the main orchestrator and every stage produces auditable artifacts before the next stage starts.

Use this skill to scaffold a research workspace, run one stage at a time, recover from partial progress, or standardize lab workflows for topic-to-paper research.

## First Move

1. Determine whether the user wants to scaffold a new workspace, run a specific stage, inspect status, or package an existing project.
2. If scaffolding is requested, prefer `scripts/init_research_lab.py`.
3. If the workspace already exists, read `pipeline.yaml`, `AGENTS.md`, and the latest stage artifacts before acting.
4. Work one stage at a time unless the user explicitly asks for a full autonomous run.
5. End each stage with a checkpoint summary and wait for approval before advancing through any manual or mandatory gate.

## Scaffold Command

From this skill directory, run:

```bash
python scripts/init_research_lab.py --project-dir ./research_lab --name my_project --field "your field" --venue "TBD" --year-start 2021 --year-end 2026
```

The script creates the standard project tree, `AGENTS.md`, `pipeline.yaml`, initial stage files, and `.gitkeep` placeholders for GitHub migration.

## Pipeline Stages

| Stage | Name | Main job | Required outputs |
|---|---|---|---|
| 00 | Topic and Background | Select broad direction, define scope, generate search plan | `00_topic/topic_brief.md`, `00_topic/search_plan.yaml` |
| 01 | Literature Library | Collect metadata/PDFs, normalize local library | `library/index.jsonl`, `library/bib/references.bib`, paper PDFs or manual TODOs |
| 02 | Topic-wise Review | Build paper cards, topic reviews, evidence bank | `01_literature/paper_cards/*.md`, `01_literature/topics/*.md`, `01_literature/evidence_bank.md` |
| 03 | Idea Generation | Generate, critique, rank, and select research ideas | `02_ideas/Ixxx/idea.md`, `02_ideas/ranking.md` |
| 04 | Experiment | Design, implement, run, audit, and preserve results | `03_experiments/Ixxx/experiment_plan.md`, `results/`, `figures/`, `experiment_manifest.json` |
| 05 | Manuscript and Figures | Draft paper from evidence and results; create scientific diagrams and figure assets | `04_manuscript/outline.md`, `figure_plan.md`, `claim_evidence_table.md`, `main.md` or `main.tex`, `figures/` |
| 06 | Review, Revision, and Release | Simulate peer review, revise, verify integrity, optionally upload to Overleaf | `05_review/reviews/`, `revision_plan.md`, `06_release/final.*`, `integrity_report.md`, optional Overleaf sync report |

For detailed contracts, load `references/stage-contracts.md`.

## Operating Rules

- Keep the project file-backed. Do not rely on chat memory for research state.
- Never create a manuscript claim unless it points to a paper card, citation metadata, experiment result, figure, table, or explicit user-provided fact.
- Treat missing PDF access as a manual acquisition task. Record it in `library/manual_downloads.md`; do not fabricate full-text findings.
- Keep paper cards factual. Separate "reported by paper", "agent interpretation", and "possible use in our work".
- Require a manual gate before idea selection, experiment execution, first manuscript release, and final release.
- Preserve raw results. Never overwrite experiment outputs without versioning under `runs/`.
- Keep generated code inside `03_experiments/<idea_id>/code/`.
- Run available tests, smoke checks, or reproducibility commands before using results in a paper.
- Mark unsupported claims as TODO or remove them.
- Build a figure plan before manuscript drafting. Separate data-backed plots from conceptual diagrams.
- Use available scientific drawing skills for workflow diagrams, architecture figures, mechanism schematics, and publication-style visual summaries. If a requested drawing skill such as `fireworks-tech-graph` is unavailable, use the closest installed figure/diagram skill or create code-native figures with Mermaid, Graphviz, TikZ, matplotlib, or draw.io-compatible assets.
- Use a review loop before finalization: domain reviewer, methods reviewer, writing reviewer, figure reviewer, and adversarial reviewer.
- For Overleaf publication, prefer a configured Overleaf MCP with write support. If no MCP is available, use Overleaf Git integration when the user provides a project Git URL and token-based authentication is configured. If neither is available, prepare a ZIP upload package.

## Tool and Skill Selection

Use Codex itself for orchestration, file editing, experiment coding, and local verification.

Use optional tools only when they materially improve a stage:

- Topic and idea generation: research-topic skills, EvoSkills `research-ideation`, SciPIP-style idea proposer, DARE-style gap discovery.
- Deep research and literature synthesis: GPT Researcher, Open Deep Research, PaperQA2, OpenScholar, local-deep-research.
- Metadata and papers: OpenAlex, Semantic Scholar, arXiv, CrossRef, Unpaywall, PubMed when relevant, Zotero when the lab uses it.
- Scientific figures and diagrams: `fireworks-tech-graph` when installed, PaperBanana-style figure agents, Mermaid/Graphviz/TikZ workflows, matplotlib/seaborn for result plots, and image generation only for non-data illustrative assets.
- Review and polish: EvoSkills `paper-review`, LatteReview, OpenReviewer, ChatReviewer, academic-paper-reviewer.
- Overleaf release: Overleaf MCP when installed and write-capable; otherwise Overleaf Git integration or ZIP upload package.
- Experiment automation: Codex, Aider, AIDE, OpenHands, or AI-Scientist-style tree search only for bounded code work in a sandbox.

For integration notes and when to avoid each tool, load `references/integrations.md`.

## Stage Execution Pattern

For each stage:

1. Read the required inputs and the stage contract.
2. Create or update only that stage's artifacts.
3. Record assumptions, missing materials, and manual TODOs.
4. Validate required outputs exist and are internally consistent.
5. Produce a checkpoint:

```text
Stage: <id/name>
Completed artifacts:
- <path>
Evidence added:
- <short list>
Blocked or missing:
- <short list or None>
Gate decision needed:
- approve / revise / pause
```

## References

- `references/stage-contracts.md`: artifact schemas, gate criteria, and acceptance checks.
- `references/prompt-playbook.md`: reusable prompts for running each stage with Codex.
- `references/integrations.md`: optional external projects, skills, APIs, and safety notes.
- `references/scientific-figures.md`: figure planning and drawing skill dispatch rules.
- `references/overleaf-release.md`: Overleaf MCP, Git integration, and ZIP fallback workflow.
