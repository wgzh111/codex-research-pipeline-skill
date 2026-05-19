# Integrations

This pipeline is intentionally tool-agnostic. Use external tools only when they improve evidence quality, coverage, or reproducibility.

## Recommended Roles

Codex:
- Primary orchestrator.
- File-backed stage execution.
- Experiment code implementation.
- Local tests, smoke checks, and reproducibility audits.

Research-topic or ideation skills:
- Use during Stage 00 and Stage 03.
- Require grounding in retrieved literature before accepting ideas.

GPT Researcher / Open Deep Research:
- Use for broad web and report-style research.
- Treat output as leads, not final evidence.
- Convert any useful source into `library/index.jsonl` or a paper card.

PaperQA2 / OpenScholar:
- Use for full-text scientific QA and citation-grounded synthesis.
- Prefer when PDF corpus already exists.

OpenAlex / Semantic Scholar / arXiv / CrossRef / Unpaywall:
- Use for metadata and source discovery.
- Store raw metadata JSON under `library/metadata/`.
- Record API query strings and dates in `library/search_log.md`.

Zotero:
- Use when the lab already maintains a shared library.
- Keep local `index.jsonl` as the pipeline source of truth even when Zotero is used.

Scientific drawing skills:
- Use during Stage 05 after `figure_plan.md` exists.
- Prefer `fireworks-tech-graph` for technical workflow graphs, system diagrams, method pipelines, and architecture figures when installed.
- Use domain-specific scientific drawing skills when available. Use Mermaid/Graphviz/TikZ for versionable diagrams and matplotlib/seaborn for data-backed plots.
- Never use an illustrative image as evidence for experimental results.

LatteReview / OpenReviewer / academic-paper-reviewer:
- Use during Stage 06.
- Keep review outputs as Markdown under `05_review/reviews/`.
- Convert reviews into a revision plan before editing.

Overleaf MCP / Overleaf Git integration:
- Use during Stage 06 release only after final integrity checks pass.
- Prefer MCP only when the MCP server exposes write tools and the user has configured credentials outside the repository.
- Fall back to Overleaf Git integration when the project Git URL is available. Overleaf Git uses a single `master` branch and token-based authentication.
- Never commit Overleaf tokens, cookies, or session secrets.

Aider / AIDE / OpenHands / AI-Scientist-style code agents:
- Use only inside `03_experiments/<idea_id>/code/`.
- Require sandboxing for generated code.
- Preserve all raw outputs and logs.

## Avoid

- Do not use report generators as a substitute for paper cards.
- Do not accept citation lists without DOI/arXiv/S2/OpenAlex verification.
- Do not merge experiment results into the manuscript until `experiment_audit.md` exists.
- Do not run untrusted generated code outside a sandbox or disposable environment.
- Do not call generated writing "publication-ready" before the final integrity gate passes.
- Do not upload to Overleaf until the user identifies the target project and confirms the release target.

## Useful Design References

- AutoResearchClaw: full idea-to-paper autonomous workflow with literature retrieval, experiments, review, and LaTeX output.
- AutoR: human-in-the-loop staged research process with artifact validation.
- EvoSkills: modular skills for research ideation, paper navigation, writing, review, rebuttal, and memory.
- AI-Scientist-v2: agentic tree search for ML experiment exploration.
- Awesome Auto Research Tools: broad map of end-to-end systems, literature synthesis tools, experiment agents, and research skill collections.

## Local Auto-Research Tool Registry

The following external auto-research projects have been cloned locally under `~/auto_research_tools/`. They are not all Codex skills. Treat them as optional external engines that the pipeline can call only when their environment is explicitly configured and their outputs are written back into pipeline artifacts.

| Tool | Local path | Type | Best pipeline stages | Use policy |
|---|---|---|---|---|
| Awesome Auto Research Tools | `~/auto_research_tools/Awesome-Auto-Research-Tools` | Curated index / survey | Stage 00 tool selection, Stage 06 method comparison | Use as a map of tools, not as evidence. Verify any claims from primary repos/papers. |
| AutoResearchClaw | `~/auto_research_tools/AutoResearchClaw` | End-to-end autonomous research system | Stage 00-06 sandboxed pilot runs | Use only in an isolated project copy. Import useful outputs as topic briefs, paper cards, experiment logs, review notes, or LaTeX drafts. |
| AutoR | `~/auto_research_tools/AutoR` | Human-in-the-loop artifact-backed research runner | Stage 03-04 experiment planning and artifact validation | Good fit for keeping human direction while producing inspectable artifacts. Do not let it overwrite canonical pipeline files directly. |
| EvoSkills | `~/auto_research_tools/EvoSkills` | Skill collection | Stage 00, 02, 03, 04, 05, 06 | EvoSkills skill folders are also installed under `~/.codex/skills/` for Codex discovery after restart. |
| AI-Scientist-v2 | `~/auto_research_tools/AI-Scientist-v2` | Agentic tree-search research/experiment system | Stage 04 experiment exploration | Use only inside `03_experiments/<idea_id>/code/` or a disposable copy. Preserve all generated branches, logs, and results. |
| fireworks-tech-graph | `~/.codex/skills/fireworks-tech-graph` | Codex/Claude technical diagram skill | Stage 05 figures | Use for workflow, architecture, data-flow, sequence, and concept-map diagrams. Record SVG source and PNG output in `figure_manifest.json`. |

## EvoSkills Dispatch

Installed EvoSkills directories include:

- `research-ideation`: Stage 00 and Stage 03 idea generation.
- `research-survey`: Stage 02 literature synthesis.
- `paper-navigator`: Stage 02 source navigation and paper understanding.
- `paper-planning`: Stage 05 outline and manuscript plan.
- `paper-writing`: Stage 05 drafting support.
- `paper-review`: Stage 06 review loop.
- `paper-rebuttal`: Stage 06 response-to-reviewers.
- `experiment-craft`: Stage 04 experiment design.
- `experiment-pipeline`: Stage 04 experiment orchestration.
- `experiment-iterative-coder`: Stage 04 code iteration inside experiment sandboxes.
- `evo-memory`: Cross-stage memory summaries, but pipeline files remain the source of truth.
- `nano-banana`: Figure/visual support when relevant; still record provenance.

When using any EvoSkill, write its output into the current stage artifact instead of relying on chat memory.

## Safety Rules For External Auto-Research Engines

- Clone and inspect first; install dependencies only after checking the repository README and environment files.
- Do not run autonomous agents against the main manuscript directory. Use a sandbox copy or `03_experiments/<idea_id>/code/`.
- Never accept generated citations, numbers, or claims until they are linked to local paper cards, metadata, or result files.
- Preserve raw logs and configuration files under `runs/<run_id>/`.
- Record the external tool version, command, input prompt/config, and output paths in `experiment_manifest.json` or `stage_manifest.json`.

## Academic Paper Skill Suite

The local academic-paper stack is installed under `~/.codex/skills/` and should be treated as first-class support for manuscript stages, not as an external black-box auto-research engine.

| Skill | Local path | Best pipeline stages | Use policy |
|---|---|---|---|
| academic-paper | `~/.codex/skills/academic-paper` | Stage 02 literature review support, Stage 05 manuscript/figures, Stage 06 revision/format/citation check | Use for paper planning, outline, drafting, revision, citation-check, format-convert, AI disclosure, bilingual abstract, and quantitative visualization. Keep canonical artifacts in the research workspace. |
| academic-paper-reviewer | `~/.codex/skills/academic-paper-reviewer` | Stage 06 review and re-review | Use for domain/methods/writing/figure/adversarial review loops. Save outputs under `05_review/reviews/`. |
| academic-pipeline | `~/.codex/skills/academic-pipeline` | Full research-to-paper orchestration when the user wants that workflow instead of the file-backed Codex research lab | It orchestrates `deep-research`, `academic-paper`, and `academic-paper-reviewer`; do not confuse it with `codex-research-pipeline`, which is file-backed and lab-workspace oriented. |
| deep-research | `~/.codex/skills/deep-research` | Stage 00 topic/background and Stage 02 literature synthesis | Use for broad research and literature synthesis. Convert outputs into paper cards, metadata, evidence bank, or topic reviews before manuscript use. |

### academic-paper Dispatch

Use `academic-paper` modes as follows:

- `plan`: Stage 05 manuscript architecture, paper structure, contribution framing.
- `outline-only`: Stage 05 outline before drafting.
- `lit-review`: Stage 02 topic-wise review or Stage 05 related-work rewrite, with local evidence checks.
- `full`: Stage 05 draft generation only after `claim_evidence_table.md`, results, and figures are available.
- `revision`: Stage 06 manuscript revision from review findings.
- `revision-coach`: Stage 06 parse unstructured reviewer comments into a revision roadmap.
- `citation-check`: Stage 06 citation/reference audit before release.
- `format-convert`: Stage 06 final formatting, LaTeX/DOCX/PDF conversion support.
- `abstract`: Stage 05 or Stage 06 abstract rewrite.
- `disclosure`: Stage 06 venue-specific AI-use disclosure text.

The `academic-paper` `visualization_agent` may be used for publication-quality result figures when the inputs are quantitative results. Save generated code under the manuscript figure source directory and record the generator in `figure_manifest.json`. Use `fireworks-tech-graph` instead for workflow, system architecture, sequence, and concept-map diagrams.

