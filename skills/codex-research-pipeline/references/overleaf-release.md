# Overleaf Release

Use this reference when the user wants to upload, sync, or publish the generated manuscript to an Overleaf project.

## Release Modes

1. `mcp`: preferred when a write-capable Overleaf MCP server is installed and exposed to Codex.
2. `git`: fallback using Overleaf's official Git integration.
3. `zip`: fallback package for manual upload.

## Pipeline Config

Add this block to `pipeline.yaml` when Overleaf release is desired:

```yaml
release:
  overleaf:
    enabled: true
    mode: "mcp"        # mcp | git | zip
    project_id: ""     # required for most MCP servers
    project_name: ""   # human-readable safety check
    git_remote: ""     # https://git.overleaf.com/<project-id> when using git
    branch: "master"   # Overleaf Git integration uses master
    main_file: "main.tex"
    upload_dir: "06_release/overleaf_upload"
```

Do not store tokens, cookies, or session secrets in `pipeline.yaml` or Git.

## MCP Workflow

Use MCP only if the environment exposes Overleaf tools with write capability, such as listing projects, reading files, writing files, creating files, or syncing projects.

Required safety checks:
- Confirm `project_id` and `project_name` match the intended target.
- Read the target project's file list before writing.
- Back up or read existing `main.tex`, bibliography, and figure paths before overwriting.
- Upload only files from the prepared release directory.
- Write `06_release/overleaf_sync_report.md` with changed files and timestamp.

If the MCP is read-only, do not pretend upload succeeded. Fall back to Git or ZIP.

## Git Workflow

Use this when the user provides an Overleaf Git URL and has token-based authentication configured outside the repository.

Important constraints:
- Overleaf Git integration is a premium feature on Overleaf Cloud and available on Overleaf Server Pro 4.0+.
- Overleaf projects expose a Git URL that can be used as a remote repository.
- Overleaf Git integration uses one linear history and the branch is hard-coded to `master`.
- Authentication uses Overleaf token-based authentication.

Safe process:

```bash
# from a clean release worktree, not the whole research repo
git init
git checkout -b master
git add .
git commit -m "Update manuscript from Codex research pipeline"
git remote add overleaf <OVERLEAF_GIT_URL>
git push overleaf master
```

Do not put tokens in the remote URL. Let Git prompt or use a credential manager.

## ZIP Workflow

Use ZIP when MCP and Git are unavailable.

Prepare `06_release/overleaf_upload/` with:
- `main.tex`
- `references.bib`
- figures needed by the manuscript
- style/class files needed by the venue
- any `.bst`, `.cls`, `.sty`, or supplementary files

Then create `06_release/overleaf_upload.zip` and write manual upload instructions in `06_release/overleaf_sync_report.md`.
