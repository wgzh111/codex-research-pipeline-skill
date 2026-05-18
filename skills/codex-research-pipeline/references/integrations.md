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
