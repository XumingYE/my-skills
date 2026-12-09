---
name: top-venue-paper-style
description: >-
  Author's personal top-conference academic writing, LaTeX typesetting, and publication
  figure/diagram engineering style distilled from Systems (OSDI/SOSP/USENIX ATC) and
  ML/AI (ICLR/NeurIPS/ICML/AAAI) manuscripts. Use whenever drafting, outlining,
  rewriting, or polishing paper sections (title, abstract, introduction, motivation,
  method/design, evaluation/experiments, related work, captions, tables) or generating
  publication-grade Matplotlib plots, python-pptx architecture diagrams, and TikZ
  schematics in the user's personal style (我的论文写作风格, 顶会写作与画图规范, 润色论文, 画实验图/架构图).
---

# Top-Venue Paper Writing & Visual Engineering Style

## Core Identity & Non-Negotiable Laws

Apply a **mechanistic, evidence-locked, zero-fluff** engineering style across prose, tables, and figures. Every paragraph, curve, and visual callout must earn its column inches through causal precision and verifiable numbers.

1. **Contract Before Prose**: Lock the claim spine, 1-to-1 bottleneck-to-component mapping, notation table, and claim-to-artifact evidence ledger (`STORY_FREEZE.md`, `EVIDENCE_MAP.md`, `METHOD_OUTLINE.md`) before drafting `.tex` prose. Never let claims drift across Title, Abstract, Intro, Figure 1, and Conclusion.
2. **Concrete Causal Chains Over Abstract Nouns**: Replace vague abstractions (*"creates contention"*, *"improves efficiency"*, *"negligible overhead"*) with explicit execution mechanics and hard numbers (*"leaves insufficient GPU memory for active execution, delaying ready requests and triggering preemptions"*; *"adds $0.15$\,ms per round, accounting for $0.49\%$ of target verification latency"*).
3. **Strict Structural Isomorphism**: Every diagnosed bottleneck or empirical takeaway in Introduction/Motivation maps **1-to-1** to a named design/method component and a dedicated ablation row/question in Evaluation.
4. **Zero Defensive or Meta-Rhetorical Filler**: Strip throat-clearing transitions (*"Based on Section 3, we co-design..."*, *"rather than layering independent policies"*, *"It is worth mentioning that..."*), hype adjectives (*"novel"*, *"revolutionary"*, *"seamless"*), and cliché title verbs (*"Rethinking..."*, *"Towards..."*).
5. **1:1 Print-Scale Vector Visuals (Zero AI-Image Slop)**:
   - Size all Matplotlib figures to **exact physical column widths** (`3.33`–`3.55 in` single-column, `5.5 in` ICLR full-width, `7.0`–`7.15 in` two-column `\textwidth`) with native `6.3`–`8.0 pt` fonts and `pdf.fonttype = 42` / `ps.fonttype = 42`.
   - Never use generative raster image tools for scientific schematics or system architecture diagrams. Build conceptual diagrams exclusively as **programmatic vector graphics** (`python-pptx` $\rightarrow$ vector PDF, standalone `TikZ`, or `matplotlib.patches`).
   - Export the reproducible triad whenever plotting data: **`.pdf` (vector) + `.png` (300–600 DPI preview) + companion `.csv`/`.json`**.

---

## Venue Mode Router

Select the structural and visual sub-mode matching the target venue before writing or plotting:

| Dimension | Mode A: Systems (`OSDI / SOSP / ATC / EuroSys / NSDI`) | Mode B: ML & AI (`ICLR / NeurIPS / ICML / AAAI`) |
|---|---|---|
| **Reference Exemplar** | `CachePact` (hybrid LLM agent serving) | `AbsorbKV` (ICLR 1-col) & `GRAFT` (AAAI 2-col) |
| **Title Formula** | `\sys{}: <Coordinating/Reconciling Action> for <System Setting>` | `<NAME>: <Objective>-Oriented / Co-designing <Mechanism> for <Task>` |
| **Pre-Method Arc** | `Intro` (2 named paradoxes/dilemmas + Fig. 1) $\rightarrow$ `Background` $\rightarrow$ `Motivation` (real-trace micro-walkthroughs + `\noindent\textbf{Takeaway N.}`) | `Intro` (toy counterfactual + empirical proxy in Fig. 1) $\rightarrow$ `Related Work` or `Preliminaries` (absorbs all baseline math) |
| **Core Technical Section** | `\section{\sys{} Design}` (`Overview` + 3 co-designed mechanisms + `Algorithm` + `\subsection{Implementation}` w/ LOC & kernel/hook details) | `\section{Method}` or `\section{<Name>}` (`Problem Formulation & Overview` + 2–3 math modules w/ inline parameter & ms-latency overhead proofs) |
| **Abstract Acronym Budget** | `\sys{}` + standard domain terms (`FA`, `KV`, `TTFT`, `JCT`) only | Framework name + at most 1 domain acronym; purge sub-module acronyms (`TDES`/`SABA`) and baseline names if $>2$ |
| **Contribution Closing** | Woven prose paragraphs (`To address these challenges...` + `We implement \sys{} on top of...`) or 3 tight bullets | Explicit `Our contributions are as follows:` + 3 `\begin{itemize}` bullets (Diagnosis $\rightarrow$ Mechanism $\rightarrow$ Multi-metric results + overhead) |
| **Primary Figure Palette** | **OSDI Slate + Emerald-Teal + Terracotta** (`#0F766E` Ours, `#64748B` Native, `#C85A17` Competitor 1, `#7E57C2` Competitor 2) | **Editorial / Desaturated Tableau** (`#AE526F` Burgundy or `#D64F4A` Coral / `#D55E00` Vermilion Ours; `#4C78A8` Steel Blue; `#72A24D` Sage; `#8E8E8E` Gray) |
| **Architecture Diagrams** | Programmatic `python-pptx` (2$\times$ canvas $\rightarrow$ 0.5$\times$ print scale) rendered to vector PDF via `scripts/render_pptx_to_pdf.py` | Standalone `TikZ` (`\texttt{}` token trees, semantic node styles) or `matplotlib.patches` + `\begin{wrapfigure}` |

---

## Operational Workflow

### 1. Pre-Writing & Story Freezing (New Paper or Major Revision)
Read [references/narrative-and-structure.md](./references/narrative-and-structure.md).
1. Draft or update `STORY_FREEZE.md` (1-sentence thesis, exact bottleneck names, 1-to-1 module mapping, and explicit `Do-Not-Drift Rules` recording negative/non-additive findings honestly).
2. Lock `EVIDENCE_MAP.md` (mapping every main-text claim to exact JSON/CSV result paths and table/figure placements) and `METHOD_OUTLINE.md` (locking math symbols, banning notation drift such as stray hats or overloaded adjectives, and writing a 1-sentence-per-paragraph reverse outline).

### 2. Drafting & Polishing LaTeX Prose, Equations, Tables & Captions
Read [references/prose-diction-and-latex.md](./references/prose-diction-and-latex.md) (and [references/narrative-and-structure.md](./references/narrative-and-structure.md) for section-specific moves).
1. **Paragraph Geometry**: Open every paragraph with a falsifiable topic sentence. Use `\noindent\textbf{...}` for Intro challenges/Takeaways and `\paragraph{Title.}` (ending with a period) inside Design/Method/Evaluation/Related Work.
2. **Lexical & Math Precision**: Use mechanistic verbs (`reconciles`, `projects`, `demotes`, `compacts`, `distills`, `routes`, `amortizes`, `outweighs`). Keep equations compact (`\!` before `\left(`, `\begin{gathered}` for multi-part definitions, immediate `where $x$ captures...` clause, zero orphan symbols). Format all units with non-breaking thin spaces (`$0.15$\,ms`, `32\,GB`, `1.2\,sessions/min`) and ranges with `--` (`$2.13\times$--$6.36\times$`).
3. **Tables & Captions**: Use `booktabs` (`\toprule`, `\cmidrule(lr)`, `\midrule`, `\bottomrule`), tight `\tabcolsep` (`1.8pt`–`4.5pt`), directional metric arrows (`\downarrow`, `\uparrow`), subtle row/column tinting (`#EAF4F2` for `\sys{}` full row or `#EAF6FF` for primary speedup columns, `#EDF2FC` / `blue!7` for `Full KV` reference row), and 3-part self-contained captions (`\textbf{Bold Title.}` + visual/protocol key + metric/bolding note).

### 3. Plotting Data Figures (`Matplotlib`)
Read [references/figure-and-plotting-guide.md](./references/figure-and-plotting-guide.md) and import or adapt [scripts/mpl_pub_style.py](./scripts/mpl_pub_style.py).
1. Initialize 1:1 physical `figsize` and venue `rcParams` (`pdf.fonttype = 42`, `ps.fonttype = 42`).
2. Establish strict figure-ground hierarchy: **Ours** uses saturated hero color, solid thicker line (`lw=1.8`–`2.05`), filled diamond/circle/star marker (`zorder=5`–`7`); **Baselines** use muted slate/ochre/terracotta/purple, dashed/dash-dot/dotted lines (`lw=1.15`–`1.35`), and **hollow white-filled markers** (`mfc="white"`, `zorder=3`–`5`).
3. Use explicit data-fitted `ylim` and 3–4 clean round `yticks`, directional axis labels (`Throughput (tokens/s) ↑`, `P90 TTFT (s) ↓`), top-centered compact legends, and signature visual idioms (whisper-light `fill_between` advantage ribbon, welded diagnostic micro-table under grouped bars, zebra bands on dual-axis `twinx` charts, or log-x empirical step CDFs with P50/P90 guides).

### 4. Engineering System & Conceptual Diagrams (`python-pptx` / `TikZ`)
Read [references/diagram-engineering.md](./references/diagram-engineering.md).
- For **Systems overview & memory/lifecycle diagrams**: author native editable shapes in Python via `python-pptx` (`sh.shadow.inherit = False`, crisp slate/steel-blue/teal/terracotta fills and 1.0–1.35 pt borders) and render directly to vector `.pdf` + `.png` with [scripts/render_pptx_to_pdf.py](./scripts/render_pptx_to_pdf.py).
- For **Token trees, routing graphs, and mathematical micro-mechanisms**: author standalone `TikZ` with semantic node classes (`accepted`, `wrong`, `fixed`, `missing`) and monospace `\texttt{}` token literals, or pure `matplotlib.patches` vector geometry.

### 5. Automated Style & Privacy Audit
Before finalizing any `.tex` file, figure script, or commit, run:
```bash
python3 scripts/audit_paper_style.py <target_tex_or_script_paths...>
```
Fix all flagged unit spacing, defensive/vague phrasing, missing `pdf.fonttype = 42`, or machine-specific local path leaks before delivery.
