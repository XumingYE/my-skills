# My Personal Agent Skills (`my-skills`)

Personal reusable agent skills for **Antigravity**, **Codex**, and **Claude Code**.

## Included Skills

### [`top-venue-paper-style`](./skills/top-venue-paper-style/SKILL.md)
Personal top-conference paper writing, LaTeX typesetting, and publication figure/diagram engineering style distilled across two primary venue modes:
- **Systems Mode (`OSDI / SOSP / USENIX ATC / EuroSys`)**:
  - Paradox/dilemma-driven Introduction anchored by a Page-1 empirical + diagnostic micro-table figure.
  - 4-beat inductive Motivation subsections (`Metric -> Real-Trace Table/Plot -> Single-Request Micro-Trace -> \noindent\textbf{Takeaway N.}`).
  - 1-to-1 co-designed Design subsections (`booktabs` Algorithm blocks, starvation/deadlock corner cases, LOC & unmodified-kernel implementation footprint) and interaction-aware Ablations.
  - **Restrained OSDI Slate + Emerald-Teal (`#0F766E`) + Terracotta (`#C85A17`)** 1:1 print-scale Matplotlib plots (`3.33"` / `7.00"`), whisper-light `fill_between` advantage ribbons, log-x step CDFs, and programmatic `python-pptx` $\rightarrow$ vector PDF architecture diagrams.
- **ML & AI Mode (`ICLR / NeurIPS / ICML / AAAI`)**:
  - 5-stage contract-first pre-writing pipeline (`STORY_FREEZE.md` $\rightarrow$ `EVIDENCE_MAP.md` $\rightarrow$ `CITATION_VERIFICATION.md` $\rightarrow$ `METHOD_OUTLINE.md`).
  - Counterfactual toy case + empirical proxy in Figure 1, baseline math isolated in `Preliminaries`, inline parameter/latency overhead proofs per Method module, zero-shot cross-domain transfer, and same-prefix counterfactual oracle tracking.
  - **Editorial Rose-Burgundy (`#AE526F`) / Desaturated Tableau (`#D64F4A`, `#4C78A8`, `#72A24D`)** plots, `colortbl` semantic shading (`#EAF6FF`, `#EAF4F2`), and standalone `TikZ` / `matplotlib.patches` vector schematics (strictly zero generative raster AI-slop diagrams).

## Repository Layout

```text
my-skills/
├── README.md
├── scripts/
│   └── install_skills.sh
└── skills/
    └── top-venue-paper-style/
        ├── SKILL.md
        ├── references/
        │   ├── narrative-and-structure.md
        │   ├── prose-diction-and-latex.md
        │   ├── figure-and-plotting-guide.md
        │   └── diagram-engineering.md
        └── scripts/
            ├── mpl_pub_style.py
            ├── render_pptx_to_pdf.py
            └── audit_paper_style.py
```

## Quick Install

Symlink all skills in `skills/` into `$HOME/.agents/skills` (Antigravity), `$HOME/.codex/skills` (Codex), and `$HOME/.claude/skills` (Claude Code):

```bash
bash scripts/install_skills.sh
```
