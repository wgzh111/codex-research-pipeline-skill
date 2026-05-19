# Scientific Figures

Use this reference when Stage 05 needs diagrams, workflow figures, method illustrations, architecture graphs, or publication-ready result figures.

## Figure Classes

- Result plot: generated from experiment data only. Use Python/R scripts and save source code plus raw data path.
- Workflow diagram: method pipeline, data flow, research pipeline, or experiment workflow. Prefer `fireworks-tech-graph` when installed; otherwise Mermaid, Graphviz, TikZ, or draw.io-compatible output.
- Architecture diagram: model/system components and connections. Prefer technical graph skills or Graphviz/TikZ.
- Conceptual schematic: high-level scientific mechanism or intuition. Use domain drawing skills or image generation only when it is clearly illustrative, not evidence.
- Table: numeric results, ablations, dataset stats. Must map to result files or paper cards.

## Required `figure_plan.md` Fields

```md
# Figure Plan

| fig_id | type | purpose | evidence/source | generator | output path | status |
|---|---|---|---|---|---|---|
```

## Dispatch Rules

1. If the figure is data-backed, generate it from code under `03_experiments/<idea_id>/code` or a dedicated script under `04_manuscript/figures/src`.
2. If the figure is a technical process or architecture graph and `fireworks-tech-graph` is available, use it.
3. If another installed scientific drawing skill better matches the domain, use that skill and record its name in `figure_manifest.json`.
4. If no drawing skill is available, create a versionable diagram using Mermaid, Graphviz DOT, or TikZ.
5. If a raster illustration is needed, use image generation only for non-evidentiary conceptual visuals and record prompt, model/tool, and date.

## Required `figure_manifest.json`

```json
{
  "figures": [
    {
      "fig_id": "F01",
      "title": "",
      "type": "workflow|architecture|result_plot|conceptual|table",
      "source": "paper_ids/result_files/user_fact",
      "generator": "fireworks-tech-graph|mermaid|graphviz|tikz|matplotlib|other",
      "source_file": "",
      "output_file": "",
      "caption": "",
      "evidence_status": "verified|illustrative|todo"
    }
  ]
}
```

## Review Checklist

- Every figure is referenced in the manuscript or marked appendix/TODO.
- Every data plot can be regenerated from saved inputs.
- Every diagram has editable source, not only PNG/PDF.
- Captions state what the figure shows without overstating evidence.
- Color, labels, and text are readable in single-column and two-column formats.

## Installed Figure Skills

`fireworks-tech-graph` is installed locally at:

```text
~/.codex/skills/fireworks-tech-graph
```

Use it for Stage 05 technical diagrams when the figure is a workflow, architecture, data-flow, sequence, swimlane, state-machine, ER diagram, agent/memory diagram, or concept map. It generates editable SVG and exported PNG. After installing, restart Codex so the skill appears in the active skill list.

For manuscript use, save both files:

```text
04_manuscript/figures/<fig_id>.svg
04_manuscript/figures/<fig_id>.png
```

Then record the generator as `fireworks-tech-graph` in `figure_manifest.json`.

