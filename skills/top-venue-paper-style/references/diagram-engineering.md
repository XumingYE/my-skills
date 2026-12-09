# Conceptual, Architecture & Mechanism Diagram Engineering

## 1. Strict Anti-"AI-Slop" Vector Manifesto

**Never** use text-to-image raster generators (DALL-E, Midjourney, raw image diffusion) to produce system architecture figures, memory-layout diagrams, or algorithmic token trees for a paper manuscript. Generated raster art introduces blurry text, non-uniform stroke weights, hallucinated arrows, and garish gradients that immediately signal amateurism to OSDI/SOSP/ICLR/AAAI reviewers.

Every conceptual figure must be **100% programmatic, deterministic vector geometry** authored through one of three toolchains:
1. **`python-pptx` $\rightarrow$ Vector PDF/PNG (`scripts/render_pptx_to_pdf.py`)** — Default for **Systems architecture overviews, multi-tier memory pools, lifecycle timelines, and double-buffered pipelines**. Gives both a 100% native editable `.pptx` (for talks/posters/manual tweaks) and an exact 1:1 vector `.pdf` for LaTeX!
2. **Standalone `TikZ` (`.tex` $\rightarrow$ `.pdf`)** — Default for **ML/AI token-tree expansions, parent–child routing comparisons, and crisp mathematical graph structures**.
3. **Pure `matplotlib.patches` (`FancyBboxPatch` + `FancyArrowPatch`)** — Lightweight alternative for **compact half-column scientific schematics** (e.g., `wrapfigure` carrier-conditioned writing diagrams or Figure 1(a) toy state comparisons).

---

## 2. Toolchain 1: Programmatic `python-pptx` Architecture Diagrams (Systems Default)

### Print-Scale Canvas Math
Design PowerPoint canvases at **~2$\times$ physical column dimensions** so coordinates are comfortable in PowerPoint while printing at exact academic font sizes in LaTeX:
- **Single-Column Overview / Lifecycle (`\columnwidth = 3.33"`)**:
  - Canvas: `6.60" x 6.18"` (0.505$\times$ print scale) or `7.20" x 5.55"` (0.462$\times$ print scale).
  - Module Header Font: `13.5 – 14.8 pt` Bold Arial $\rightarrow$ prints at **`6.8 – 7.5 pt`**.
  - Secondary Body / Arrow Label Font: `11.2 – 12.8 pt` Regular Arial $\rightarrow$ prints at **`5.6 – 6.5 pt`**.
- **Double-Column System Architecture (`\textwidth = 7.00"`)**:
  - Canvas: `13.33" x 4.80"` (0.525$\times$ print scale), using the exact same `12–15 pt` Arial hierarchy.

### Structural & Aesthetic Rules in `python-pptx`
1. **Zero Drop Shadows**: Always disable PowerPoint's default shape/connector shadows (`sh.shadow.inherit = False`, `conn.shadow.inherit = False`). Flat, crisp 2D vector cards with `1.0 – 1.35 pt` borders only.
2. **Semantic Container Color Grammar**:
   - **Primary Ink**: Charcoal-Navy `#142433` | Secondary Sub-Ink `#334E68` | Connector Ink `#1E293B`
   - **Our Control / Core System Cards (Nordic Steel Blue or Emerald-Teal)**:
     - Steel-Blue Card: Header `#D6E7F8`, Body `#F6FAFF`, Border `#285882`, Divider `#A3C2E0`, Text `#0F2942`
     - Emerald-Teal Card (for our state/lease highlight): Body `#F2FAF8`, Highlight `#DFF2EE`, Border `#28786E`, Text `#134E46`
   - **External / Baseline Infrastructure (`vLLM`, `DRAM/NVMe` — Cool Neutral Slate)**:
     - Header `#E5EAF0`, Body `#FAFBFC`, Storage Tray `#EAEEF3`, Border `#52606D`, Divider `#CBD5E1`
   - **Data Blocks Inside Memory Pools (Visual Differentiation of Coupled Artifacts)**:
     - *FA KV Pages*: Nordic Blue fill `#C5DDF5` (or `#D6E6F5`), Border `#2E6292`, Text `#194166`
     - *Recurrent State Checkpoints ($S_k$)*: Warm Amber/Terracotta fill `#FCE6C2` (or `#F6DDD0`), Border `#B2681D` / `#B85D38`, Text `#522B05`
     - *Evicted / Invalidated / Conflict Blocks*: Pale Rose fill `#FCEEEC`, Dashed Red-Brick border `#B4382A`, Text `#982B1E`
3. **OpenXML Vector Dashes & Triangle Arrowheads**:
   Use explicit DrawingML tags (`<a:prstDash val="dash"/>` and `<a:tailEnd type="triangle" w="med" len="med"/>`) so `scripts/render_pptx_to_pdf.py` converts every connector and dashed boundary faithfully into vector Matplotlib `FancyArrowPatch` and dashed strokes:
   ```python
   from pptx.oxml import parse_xml

   def set_dash(shape, dash_val="dash"):
       ln = shape.line._get_or_add_ln()
       for child in list(ln):
           if child.tag.endswith("prstDash"):
               ln.remove(child)
       ln.append(parse_xml(
           f'<a:prstDash xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" val="{dash_val}"/>'
       ))

   def set_arrow(conn, tail=True, head=False, size="med"):
       ln = conn.line._get_or_add_ln()
       if head:
           ln.append(parse_xml(
               f'<a:headEnd xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" type="triangle" w="{size}" len="{size}"/>'
           ))
       if tail:
           ln.append(parse_xml(
               f'<a:tailEnd xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" type="triangle" w="{size}" len="{size}"/>'
           ))
   ```
4. **3-Band Spatial Composition**:
   - **Top Band**: Incoming multi-turn requests / session states / control inputs.
   - **Middle Band**: Our co-designed control & codec modules (numbered circled tags `①`, `②`, `③` or clean header bars matching Design subsections `§4.2`, `§4.3`, `§4.4`).
   - **Bottom Band**: Physical execution engine & tiered memory pool (`GPU HBM Pool` $\leftrightarrow$ `CPU DRAM L1` $\leftrightarrow$ `NVMe SSD L2`), visually showing coupled vs. uncoupled pages or `5 -> 4` in-pool compaction.
5. **Render Pipeline**:
   Call `python3 scripts/render_pptx_to_pdf.py path/to/diagram.pptx` to emit `diagram.pdf` (vector, TrueType fonttype 42) and `diagram.png` (260 DPI visual check). Always visually inspect the rendered `.png` to confirm zero text clipping or connector overlap!

---

## 3. Toolchain 2: Standalone `TikZ` Token-Tree & Graph Schematics (ML/AI Default)

For tree-based speculative decoding, routing graphs, and attention state transitions, compile standalone `TikZ` PDFs and `\includegraphics` them (faster main-paper compilation and zero package clashes):

```latex
\documentclass[tikz,border=5pt]{standalone}
\usepackage{times}
\usepackage{amsmath}
\usetikzlibrary{arrows.meta,positioning,fit,calc}

\definecolor{GrayLine}{HTML}{8A94A6}
\definecolor{GrayFill}{HTML}{F7F9FC}
\definecolor{Blue}{HTML}{2B6CB0}
\definecolor{BlueFill}{HTML}{EAF3FF}
\definecolor{Red}{HTML}{C62828}
\definecolor{RedFill}{HTML}{FFF0F0}
\definecolor{Green}{HTML}{16833A}
\definecolor{GreenFill}{HTML}{EAF7EF}

\begin{document}
\begin{tikzpicture}[
  >=Latex,
  font=\sffamily,
  token/.style={draw=GrayLine, fill=GrayFill, rounded corners=2pt,
                minimum width=15mm, minimum height=6mm,
                inner xsep=3pt, inner ysep=2pt, align=center, font=\sffamily\footnotesize},
  accepted/.style={token, draw=Blue, very thick, fill=BlueFill},
  wrong/.style={token, draw=Red, very thick, fill=RedFill, font=\sffamily\footnotesize\bfseries},
  fixed/.style={token, draw=Green, very thick, fill=GreenFill, font=\sffamily\footnotesize\bfseries},
  missing/.style={token, draw=Green, very thick, dashed, fill=GreenFill, font=\sffamily\footnotesize\bfseries},
  card/.style={draw=black!12, fill=white, rounded corners=3pt, inner sep=4pt, font=\sffamily\scriptsize}
]
  % Always typeset literal tokens in \texttt{...} and include exact numerical score/margin deltas in explanation cards!
\end{tikzpicture}
\end{document}
```

### Key Micro-Diagram Rules
- Typeset actual model tokens in monospace `\texttt{fruits}`, `\texttt{is}`, while keeping surrounding mathematical symbols ($U, R_1, R_2, \Delta_{\mathrm{TDES}} = +2.86$) in standard math font.
- Encode state semantics redundantly via **both color and stroke style**:
  - Accepted / Valid Carrier: Solid thick Blue (`#2B6CB0` on `#EAF3FF`)
  - Mismatched / Corrupted Edge: Solid thick Red (`#C62828` on `#FFF0F0`) + explicit $\times$ mark
  - Repaired / Optimal Selection: Solid thick Green (`#16833A` on `#EAF7EF`)
  - Missing / Unselected Oracle Edge in Baseline: **Dashed** thick Green (`dashed`) so grayscale printers still distinguish selected vs. missed edges.
- In 1-column ML layouts (ICLR), use `\begin{wrapfigure}{r}{0.48\linewidth}` for compact mechanism sub-diagrams (e.g., carrier-conditioned writing aggregation) so prose wraps naturally beside the equation block.

---

## 4. Toolchain 3: Pure `matplotlib.patches` Scientific Micro-Diagrams

When building side-by-side "Baseline Failure vs. Our Co-Design" panels in Python without PowerPoint:
- Use `FancyBboxPatch(..., boxstyle="round,pad=0.018,rounding_size=0.08", lw=1.15)` for state/token nodes.
- Use `FancyArrowPatch(..., arrowstyle="-|>", mutation_scale=9, connectionstyle="arc3,rad=...", shrinkA=12, shrinkB=13)` for clean non-overlapping directed transitions.
- Place compact metric/score pills (`badge(ax, x, y, text, fc="#F7FAFC", ec="#D9DDE3")`) directly on edges or beneath sub-panels so the visual tells a self-contained quantitative story.
