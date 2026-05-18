# Codex Research Pipeline Skill

Portable Codex skill for staged academic research workflows from topic discovery to manuscript review and release.

Install by copying `skills/codex-research-pipeline` into a Codex skills directory, or use your team's preferred skill installer from this GitHub repository path.

The skill includes:
- stage contracts,
- reusable prompts,
- integration guidance,
- a research workspace scaffold script.

Example scaffold:

```bash
python skills/codex-research-pipeline/scripts/init_research_lab.py --project-dir ./research_lab --name demo --field "AI research agents" --venue "TBD"
```


## Optional Figure and Overleaf Support

The skill includes Stage 05 figure planning for data-backed plots, workflow diagrams, architecture diagrams, and conceptual scientific figures. It can dispatch to installed drawing skills such as `fireworks-tech-graph`, or fall back to Mermaid, Graphviz, TikZ, matplotlib, or other local tools.

For Overleaf release, configure `release.overleaf` in `pipeline.yaml`. The preferred path is a write-capable Overleaf MCP server. If MCP is unavailable, the skill falls back to Overleaf Git integration or a ZIP upload package.

Prepare a ZIP package:

```bash
python skills/codex-research-pipeline/scripts/prepare_overleaf_package.py --project-dir ./research_lab
```
