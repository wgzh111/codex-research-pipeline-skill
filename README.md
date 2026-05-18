# Codex Research Pipeline Skill

`codex-research-pipeline` is a portable Codex skill for running staged academic research workflows from topic discovery to manuscript review and release.

It is designed for lab use: one shared skill, many research projects, file-backed state, explicit quality gates, and reproducible artifacts that can be committed to GitHub or synced to Overleaf.

## What This Skill Does

This skill turns Codex into a research pipeline operator. It helps you:

- generate and select research topics,
- search recent papers and build a local paper library,
- create topic-wise literature reviews,
- build an evidence bank for claims and ideas,
- generate and rank research ideas,
- design and run experiments,
- generate result plots, workflow diagrams, and architecture figures,
- draft a manuscript from evidence and experimental results,
- run multi-reviewer paper review and revision,
- verify citation, figure, and result provenance,
- package or upload the final manuscript to Overleaf.

The pipeline is intentionally file-backed. Codex should not rely on chat history as the source of truth; every stage writes Markdown, YAML, JSON, BibTeX, code, results, or release files.

## Repository Layout

```text
codex-research-pipeline-skill/
  README.md
  skills/
    codex-research-pipeline/
      SKILL.md
      agents/
        openai.yaml
      references/
        stage-contracts.md
        prompt-playbook.md
        integrations.md
        scientific-figures.md
        overleaf-release.md
      scripts/
        init_research_lab.py
        prepare_overleaf_package.py
      assets/
        research_lab_template/
```

Important files:

- `SKILL.md`: main skill instructions loaded by Codex.
- `references/stage-contracts.md`: required inputs, outputs, and gates for each pipeline stage.
- `references/prompt-playbook.md`: reusable prompts for running each stage.
- `references/integrations.md`: guidance for optional tools such as research-topic skills, GPT Researcher, Open Deep Research, EvoSkills, LatteReview, OpenReviewer, and AI-Scientist-style agents.
- `references/scientific-figures.md`: figure planning and drawing workflow.
- `references/overleaf-release.md`: Overleaf MCP, Git, and ZIP release workflow.
- `scripts/init_research_lab.py`: scaffold a new research workspace.
- `scripts/prepare_overleaf_package.py`: prepare a ZIP package for Overleaf upload.

## Installation

Clone this repository:

```bash
git clone https://github.com/wgzh111/codex-research-pipeline-skill.git
```

Copy the skill into your local Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -r codex-research-pipeline-skill/skills/codex-research-pipeline ~/.codex/skills/
```

Restart Codex so it reloads available skills.

You can then trigger the skill with prompts such as:

```text
Use codex-research-pipeline. Scaffold a new research workspace...
```

or in Chinese:

```text
使用 codex-research-pipeline，帮我搭建一个从选题到论文的科研 pipeline。
```

## Updating the Skill

If you already cloned the repository:

```bash
cd codex-research-pipeline-skill
git pull
rm -rf ~/.codex/skills/codex-research-pipeline
cp -r skills/codex-research-pipeline ~/.codex/skills/
```

Restart Codex after updating.

## Create a New Research Workspace

You can scaffold a workspace through Codex:

```text
Use codex-research-pipeline. Scaffold a new research workspace at ./research_lab for:
- field: AI research agents
- target venue: ICLR
- year range: 2021-2026
Stop after scaffolding.
```

Or run the script directly:

```bash
python ~/.codex/skills/codex-research-pipeline/scripts/init_research_lab.py \
  --project-dir ./research_lab \
  --name my_project \
  --field "AI research agents" \
  --venue "ICLR" \
  --year-start 2021 \
  --year-end 2026
```

The generated workspace looks like this:

```text
research_lab/
  AGENTS.md
  pipeline.yaml
  library/
    papers_raw/
    metadata/
    bib/references.bib
    index.jsonl
    manual_downloads.md
  00_topic/
    topic_brief.md
    search_plan.yaml
  01_literature/
    paper_cards/
    topics/
    evidence_bank.md
  02_ideas/
    ranking.md
  03_experiments/
  04_manuscript/
    figure_plan.md
    claim_evidence_table.md
    figures/
      figure_manifest.json
      src/
  05_review/
    reviews/
  06_release/
```

## Pipeline Stages

| Stage | Name | Purpose | Main outputs |
|---|---|---|---|
| 00 | Topic and Background | Choose direction and define search scope | `topic_brief.md`, `search_plan.yaml` |
| 01 | Literature Library | Collect metadata, PDFs, and BibTeX | `library/index.jsonl`, `references.bib`, `manual_downloads.md` |
| 02 | Topic-wise Review | Review papers by topic and method | `paper_cards/`, `topics/`, `evidence_bank.md` |
| 03 | Idea Generation | Generate, critique, and rank ideas | `02_ideas/Ixxx/idea.md`, `ranking.md`, `selected_idea.md` |
| 04 | Experiment | Plan, implement, run, and audit experiments | `experiment_plan.md`, `runs/`, `results/`, `figures/`, `experiment_manifest.json` |
| 05 | Manuscript and Figures | Draft paper and create figures | `outline.md`, `figure_plan.md`, `claim_evidence_table.md`, `main.tex` or `main.md` |
| 06 | Review and Release | Review, revise, verify, and package | `reviews/`, `revision_plan.md`, `integrity_report.md`, release files |

The pipeline uses manual gates before major transitions. Codex should stop and ask for approval before moving from topic selection to literature acquisition, from idea selection to experiments, from experiment results to manuscript writing, and from final verification to release.

## Common Codex Prompts

Check project status:

```text
Use codex-research-pipeline. Inspect this research workspace and report:
- current stage
- completed artifacts
- missing required outputs
- next safe action
- gates requiring user approval
Do not modify files.
```

Run Stage 00:

```text
Use codex-research-pipeline. Execute Stage 00 only.
Read pipeline.yaml and any seed notes. Generate candidate research directions, rank them, select a recommended broad topic, and write 00_topic/topic_brief.md and 00_topic/search_plan.yaml.
Stop at the topic-selection checkpoint.
```

Run Stage 01:

```text
Use codex-research-pipeline. Execute Stage 01 only.
Read 00_topic/search_plan.yaml. Search metadata sources, deduplicate papers, create library/index.jsonl, update library/bib/references.bib, and record missing PDFs in library/manual_downloads.md.
Do not write a literature review yet.
```

Run Stage 02:

```text
Use codex-research-pipeline. Execute Stage 02 only.
Read library/index.jsonl and available PDFs. Create paper cards, topic-wise review files, and 01_literature/evidence_bank.md.
Separate factual paper claims from interpretation. Stop at checkpoint.
```

Run Stage 03:

```text
Use codex-research-pipeline. Execute Stage 03 only.
Read topic reviews and evidence_bank.md. Generate grounded research ideas, critique each idea, rank them, and produce selected_idea.md.
Each idea must cite paper IDs from the evidence bank.
```

Run Stage 04:

```text
Use codex-research-pipeline. Execute Stage 04 for I001.
First write experiment_plan.md and stop for approval unless already approved.
After approval, implement code under 03_experiments/I001/code, run smoke tests, run experiments, and save results, figures, logs, manifest, and audit.
```

Run Stage 05:

```text
Use codex-research-pipeline. Execute Stage 05 only.
Read selected idea, evidence bank, bibliography, experiment audit, and results.
Build outline.md, figure_plan.md, and claim_evidence_table.md before drafting main.tex.
Use available scientific drawing skills for workflow and architecture diagrams.
Prefer fireworks-tech-graph if installed; otherwise choose Mermaid, Graphviz, TikZ, matplotlib, or another installed drawing tool.
Do not include unsupported claims or figures without provenance.
```

Run Stage 06:

```text
Use codex-research-pipeline. Execute Stage 06 only.
Run domain, methods, writing, figure/readability, and adversarial reviews.
Write revision_plan.md, revise the manuscript and figures, write response_to_reviewers.md, and produce integrity_report.md.
If Overleaf release is configured, sync the release package to the target Overleaf project and write overleaf_sync_report.md.
```

## Scientific Figures

Stage 05 includes a figure pipeline for both experimental and conceptual figures.

Supported figure types:

- result plots from experiment data,
- workflow diagrams,
- architecture diagrams,
- conceptual scientific schematics,
- ablation tables,
- appendix figures.

Codex should first create:

```text
04_manuscript/figure_plan.md
04_manuscript/figures/figure_manifest.json
```

Example figure-only prompt:

```text
Use codex-research-pipeline. Create or update 04_manuscript/figure_plan.md only.
Classify figures as: result plot, workflow diagram, architecture diagram, conceptual schematic, table, or appendix figure.
For each figure, choose the best generator: experiment code, fireworks-tech-graph, another scientific drawing skill, Mermaid, Graphviz, TikZ, matplotlib/seaborn, or manual TODO.
Stop before generating figures.
```

Recommended dispatch rules:

- Use experiment code for data-backed plots.
- Use `fireworks-tech-graph` for technical workflow and architecture diagrams when available.
- Use domain-specific scientific drawing skills if installed.
- Use Mermaid, Graphviz, or TikZ for versionable diagrams.
- Use image generation only for non-evidentiary conceptual illustrations.

## Overleaf Release

The skill supports three Overleaf release modes:

1. MCP: preferred if a write-capable Overleaf MCP server is installed.
2. Git: fallback using Overleaf Git integration.
3. ZIP: fallback for manual upload.

Configure `pipeline.yaml`:

```yaml
release:
  overleaf:
    enabled: true
    mode: "git"        # mcp | git | zip
    project_id: ""
    project_name: "My Overleaf Project"
    git_remote: "https://git.overleaf.com/<project-id>"
    branch: "master"
    main_file: "main.tex"
    upload_dir: "06_release/overleaf_upload"
```

Do not store Overleaf tokens, cookies, or passwords in this repository or in `pipeline.yaml`.

Overleaf release prompt:

```text
Use codex-research-pipeline. Release the current manuscript to Overleaf.
Read pipeline.yaml and references/overleaf-release.md.
Prefer a configured write-capable Overleaf MCP.
If unavailable, use the Overleaf Git remote if configured.
If neither is available, prepare 06_release/overleaf_upload.zip and write exact manual upload instructions.
Do not expose or store Overleaf tokens in repository files.
```

Prepare a ZIP package manually:

```bash
python ~/.codex/skills/codex-research-pipeline/scripts/prepare_overleaf_package.py --project-dir ./research_lab
```

This creates:

```text
06_release/overleaf_upload/
06_release/overleaf_upload.zip
06_release/overleaf_sync_report.md
```

## Evidence and Integrity Rules

The pipeline is strict about claims:

- A manuscript claim must point to a paper card, a bibliography entry, an experiment result, a figure/table, or an explicit user-provided fact.
- Missing PDFs must be recorded in `library/manual_downloads.md`.
- Paper cards must distinguish paper-reported claims from Codex interpretation.
- Raw experiment outputs must be preserved under `runs/`.
- Numeric results in the manuscript must map to saved result files.
- Figures must have editable source files and provenance in `figure_manifest.json`.
- Final release requires an integrity report.

## Recommended Lab Workflow

For a shared lab setup:

1. Keep this repository as the central skill source.
2. Each student installs the skill into `~/.codex/skills/`.
3. Each paper project gets its own `research_lab/` workspace.
4. Commit research artifacts to the project repository.
5. Store large PDFs, datasets, and model outputs according to lab policy.
6. Use manual gates for topic selection, idea selection, experiment approval, and final release.

Suggested project workflow:

```bash
mkdir my-paper-project
cd my-paper-project
python ~/.codex/skills/codex-research-pipeline/scripts/init_research_lab.py \
  --project-dir ./research_lab \
  --name my-paper-project \
  --field "your field" \
  --venue "target venue"
```

Then ask Codex:

```text
Use codex-research-pipeline. Execute Stage 00 only. Stop at checkpoint.
```

## Development

Validate the skill structure:

```bash
python ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  skills/codex-research-pipeline
```

Smoke-test the scaffold script:

```bash
python skills/codex-research-pipeline/scripts/init_research_lab.py \
  --project-dir ./test_workspace \
  --name demo \
  --field "AI research agents" \
  --venue "TBD"
```

Smoke-test Overleaf ZIP packaging:

```bash
python skills/codex-research-pipeline/scripts/prepare_overleaf_package.py \
  --project-dir ./test_workspace
```

Temporary test workspaces are ignored by `.gitignore`.

## Notes

- This skill does not replace researcher judgment.
- It is built for reproducible drafts and submission preparation, not automatic publication.
- Always manually verify citations, experimental claims, and venue formatting before submission.
- Use sandboxed environments for generated experiment code.
