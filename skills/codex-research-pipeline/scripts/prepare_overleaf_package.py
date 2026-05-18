#!/usr/bin/env python3
"""Prepare a minimal Overleaf upload directory and ZIP package."""

from __future__ import annotations

import argparse
import shutil
import zipfile
from pathlib import Path


def copy_if_exists(src: Path, dst: Path) -> bool:
    if not src.exists():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-dir", required=True)
    parser.add_argument("--main", default="04_manuscript/main.tex")
    parser.add_argument("--bib", default="library/bib/references.bib")
    parser.add_argument("--figures", default="04_manuscript/figures")
    parser.add_argument("--out-dir", default="06_release/overleaf_upload")
    args = parser.parse_args()

    project = Path(args.project_dir).expanduser().resolve()
    out_dir = project / args.out_dir
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    copied = []
    main_src = project / args.main
    if copy_if_exists(main_src, out_dir / "main.tex"):
        copied.append("main.tex")

    bib_src = project / args.bib
    if copy_if_exists(bib_src, out_dir / "references.bib"):
        copied.append("references.bib")

    fig_src = project / args.figures
    if fig_src.exists():
        for path in fig_src.rglob("*"):
            if path.is_file() and path.name != ".gitkeep":
                rel = path.relative_to(fig_src)
                copy_if_exists(path, out_dir / "figures" / rel)
                copied.append(str(Path("figures") / rel))

    zip_path = project / "06_release/overleaf_upload.zip"
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in out_dir.rglob("*"):
            if path.is_file():
                zf.write(path, path.relative_to(out_dir))

    report = project / "06_release/overleaf_sync_report.md"
    report.write_text(
        "# Overleaf Package Report\n\n"
        f"Package: `{zip_path}`\n\n"
        "Copied files:\n" + "".join(f"- `{item}`\n" for item in copied),
        encoding="utf-8",
    )
    print(f"Prepared {zip_path}")


if __name__ == "__main__":
    main()
