#!/usr/bin/env python3
"""Audit LaTeX manuscripts, figure scripts, and skill/markdown docs against style & privacy rules.

Checks:
  1. Path Privacy (all files): flags hardcoded machine-local paths (`/home/<user>`, `/Users/<user>`, `C:\\Users\\`).
  2. LaTeX Prose & Typesetting (`.tex`):
     - Unspaced or tilde-spaced physical units (`0.5ms`, `32 GB`, `5~ms` -> use `$0.5$\\,ms`, `32\\,GB`)
     - Conversational contractions (`It's`, `don't`, `can't`, `won't`, `isn't`)
     - Hype / defensive / cliché phrases (`novel`, `revolutionary`, `unprecedented`, `skyrocket`,
       `It is worth noting`, `Needless to say`, `Rethinking` in `\\title`)
     - Unquantified `"negligible overhead"` without nearby `ms`, `s`, or `%`
     - Vertical table bars (`\\begin{tabular}{...|...}`) violating pure `booktabs`
  3. Matplotlib Figure Scripts (`.py`):
     - Missing `pdf.fonttype` = 42 TrueType vector embedding
     - Oversized non-1:1 canvas widths (`figsize=(W, H)` with `W > 8.5` for main-paper plots)
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LOCAL_PATH_RE = re.compile(
    r"(?:/home/[A-Za-z0-9_.-]+|/Users/[A-Za-z0-9_.-]+|[A-Za-z]:\\\\Users\\\\[A-Za-z0-9_.-]+)"
)

TEX_CONTRACTION_RE = re.compile(r"\b(?:It's|it's|don't|can't|won't|isn't|aren't|doesn't)\b")
TEX_HYPE_RE = re.compile(
    r"\b(?:revolutionary|unprecedented|groundbreaking|skyrocket(?:s|ed|ing)?|"
    r"It is worth (?:noting|mentioning) that|Needless to say)\b",
    re.IGNORECASE,
)
TEX_TITLE_CLICHE_RE = re.compile(r"\\title\{[^}]*\b(?:Rethinking|Towards|Unleashing)\b", re.IGNORECASE)
TEX_BAD_UNIT_RE = re.compile(
    r"(?<!\\)\b\d+(?:\.\d+)?(?:\s+|~)(?:ms|GB|GiB|MB|MiB|KB|us)\b"
    r"|(?<!\\)\b\d+(?:\.\d+)?(?:ms|GB|GiB|MB|MiB)\b"
)
TEX_TABULAR_VERT_RE = re.compile(r"\\begin\{tabular\*?\}(?:\[[^\]]*\])?(?:\{[^}]*\})?\{[^}]*\|[^}]*\}")
PY_FIGSIZE_RE = re.compile(r"figsize\s*=\s*\(\s*(\d+(?:\.\d+)?)\s*,")


def strip_tex_comment(line: str) -> str:
    """Remove unescaped `%` comments from a LaTeX line."""
    out = []
    escaped = False
    for ch in line:
        if ch == "%" and not escaped:
            break
        escaped = (ch == "\\") and not escaped
        out.append(ch)
    return "".join(out)


def audit_file(path: Path, check_paths_only: bool = False) -> list[str]:
    issues: list[str] = []
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return issues

    lines = text.splitlines()

    for lineno, raw in enumerate(lines, start=1):
        m_path = LOCAL_PATH_RE.search(raw)
        if m_path:
            issues.append(f"{path}:{lineno}: [PRIVACY] Hardcoded machine path {m_path.group(0)!r}")

    if check_paths_only:
        return issues

    if path.suffix == ".tex":
        for lineno, raw in enumerate(lines, start=1):
            line = strip_tex_comment(raw)
            if not line.strip():
                continue
            if m := TEX_CONTRACTION_RE.search(line):
                issues.append(f"{path}:{lineno}: [DICTION] Avoid contraction {m.group(0)!r} in academic prose")
            if m := TEX_HYPE_RE.search(line):
                issues.append(f"{path}:{lineno}: [DICTION] Avoid hype/filler phrase {m.group(0)!r}")
            if TEX_TITLE_CLICHE_RE.search(line):
                issues.append(f"{path}:{lineno}: [TITLE] Avoid cliché title verb (Rethinking/Towards/Unleashing)")
            if m := TEX_BAD_UNIT_RE.search(line):
                issues.append(
                    f"{path}:{lineno}: [UNITS] Use non-breaking thin space `\\,` before unit ({m.group(0)!r})"
                )
            if TEX_TABULAR_VERT_RE.search(line):
                issues.append(f"{path}:{lineno}: [TABLE] Vertical rule `|` in tabular; use pure booktabs")
            if "negligible" in line.lower() and "overhead" in line.lower():
                window = " ".join(
                    strip_tex_comment(lines[idx])
                    for idx in range(max(0, lineno - 2), min(len(lines), lineno + 1))
                )
                if not re.search(r"(?:\\,ms|\\,s|%|\\times)", window):
                    issues.append(
                        f"{path}:{lineno}: [EVIDENCE] Anchor 'negligible overhead' with exact ms or % measurement"
                    )

    elif path.suffix == ".py" and ("matplotlib" in text or "plt." in text):
        if "pdf.fonttype" not in text:
            issues.append(f"{path}:1: [PLOT] Missing `pdf.fonttype = 42` (Type 42 TrueType vector font embedding)")
        for lineno, raw in enumerate(lines, start=1):
            for m in PY_FIGSIZE_RE.finditer(raw):
                width = float(m.group(1))
                if width > 8.5 and "pptx" not in text.lower():
                    issues.append(
                        f"{path}:{lineno}: [PLOT] figsize width={width}\" exceeds 1:1 print scale "
                        "(expected ~3.33-3.55\" single-col, 5.5\" ICLR, or ~7.0-7.15\" double-col)"
                    )

    return issues


def iter_targets(inputs: list[Path]) -> list[Path]:
    files: list[Path] = []
    for item in inputs:
        if item.is_file():
            files.append(item)
        elif item.is_dir():
            for p in sorted(item.rglob("*")):
                if p.is_file() and ".git" not in p.parts and p.suffix in {".tex", ".py", ".md", ".sh", ".yaml", ".yml"}:
                    files.append(p)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit paper prose, plotting scripts, and path privacy.")
    parser.add_argument("paths", nargs="+", type=Path, help="Files or directories to audit")
    parser.add_argument(
        "--privacy-only",
        action="store_true",
        help="Run only hardcoded machine-path privacy checks across all target files",
    )
    args = parser.parse_args()

    all_issues: list[str] = []
    targets = iter_targets(args.paths)
    for target in targets:
        all_issues.extend(audit_file(target, check_paths_only=args.privacy_only))

    if all_issues:
        for issue in all_issues:
            print(issue)
        print(f"\nAudit found {len(all_issues)} issue(s) across {len(targets)} file(s).")
        return 1

    print(f"OK: 0 issues across {len(targets)} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
