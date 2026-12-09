# Publication Data Plotting & Visual Style Guide (`Matplotlib`)

Distilled from 35+ Matplotlib scripts across `CachePact` (OSDI/ATC), `AbsorbKV` (ICLR), and `GRAFT` (AAAI).

---

## 1. 1:1 Physical Print-Scale Engineering (Zero LaTeX Rescaling Distortion)

Never create `figsize=(10, 6)` plots with `14 pt` fonts and shrink them by `0.33x` in LaTeX—that crushes line weights, distorts marker borders, and creates inconsistent font sizes across panels. Always design canvases at **1:1 physical print width**:

| Target Layout | Exact `figsize=(W, H)` (inches) | Native Font Sizes (`pt`) | Line & Spine Weights (`pt`) |
|---|---|---|---|
| **Systems / AAAI Single-Column (`\columnwidth`)** | `W = 3.33 – 3.55`, `H = 1.90 – 2.58` | Base `6.6 – 7.2`, Axis Label `6.9 – 7.6`, Ticks `6.1 – 7.0`, Legend `5.9 – 6.8` | Spine `0.60 – 0.85`, Baseline `1.15 – 1.35`, **Ours `1.85 – 2.05`** |
| **ICLR Single-Column Full Width (`\textwidth = 5.5"`)** | `W = 5.5` (or `8.2 x 3.3` for wide 1$\times$2 scaled `0.67x`) | Base `7.0 – 9.0`, Axis Label `8.0 – 10.0`, Ticks `7.0 – 9.0`, Legend `6.5 – 8.5` | Spine `0.55 – 0.65`, Baseline `0.90 – 1.35`, **Ours `1.35 – 1.80`** |
| **Systems / AAAI Double-Column (`figure*`, `\textwidth`)** | `W = 7.00 – 7.15`, `H = 2.35 – 3.96` | Base `7.2 – 8.0`, Title `8.0 – 8.1` (bold), Axis Label `7.2 – 7.8`, Ticks `6.4 – 6.8`, Legend `6.1 – 7.2` | Spine `0.65 – 0.75`, Baseline `1.15`, **Ours `2.05`** |

### Mandatory Vector & Font `rcParams`
- Always set `matplotlib.use("Agg")` before importing `pyplot`.
- Always embed TrueType (Type 42) outlines—never Type 3 bitmapped fonts (which fail HotCRP/AAAI/USENIX PDF checks and break Illustrator editing):
  ```python
  "pdf.fonttype": 42,
  "ps.fonttype": 42,
  "svg.fonttype": "none",
  ```
- Font family: `"Arial"` (when local Arial TTFs are registered for OSDI/SOSP crispness) or `"DejaVu Sans"` (portable zero-dependency fallback across Linux servers).
- Always export **both** `.pdf` (vector for LaTeX) and `.png` (`dpi=300` or `600` for quick visual inspection), plus a companion `.csv` or `.json` of the exact plotted data points.

---

## 2. Semantic Color Palettes & Figure-Ground Hierarchy

### Palette A: Systems Restrained OSDI/SOSP Slate + Emerald-Teal + Terracotta (Default for Systems)
Designed for high grayscale separation and sober systems authority:
- **Ours (`CachePact`)**:
  - Line / Primary Accent: **Emerald-Teal** `#0F766E` (or `#136F63`) — solid `ls="-"`, thick `lw=2.05`, filled diamond `marker="D"`, `ms=4.2`, `mfc="#0F766E"`, `mec="white"`, `mew=0.65`, `zorder=7`.
  - Bar Triplet `(Fill, Edge, Text)`: `("#73B2AA", "#276660", "#134741")`.
  - Advantage Ribbon (`fill_between`): `#0F766E` at `alpha=0.11`.
- **Native / System Baseline (`vLLM`)**:
  - Line: **Cool Slate** `#64748B` (or `#5B6E84`) — dashed `ls="--"`, `lw=1.15`, **hollow circle** `marker="o"`, `mfc="white"`, `mec="#64748B"`, `mew=0.95`, `zorder=3`.
  - Bar Triplet `(Fill, Edge, Text)`: `("#D5DDE7", "#7A8EA6", "#33475B")`.
- **Prior Competitor 1 (`Marconi`)**:
  - Line: **Burnt Terracotta** `#C85A17` (or `#BD5B24`) — dash-dot `ls="-."`, `lw=1.15`, **hollow triangle** `marker="^"`, `mfc="white"`, `mec="#C85A17"`, `mew=0.95`, `zorder=4`.
  - Bar Triplet `(Fill, Edge, Text)`: `("#DEB08E", "#9E6035", "#6B3B19")`.
- **Prior Competitor 2 (`HiState`)**:
  - Line: **Muted Amethyst** `#7E57C2` (or `#7B4F8D`) — dotted `ls=":"`, `lw=1.15`, **hollow square** `marker="s"`, `mfc="white"`, `mec="#7E57C2"`, `mew=0.90`, `zorder=5`.
- **Structural Neutrals & Status Cells**:
  - Primary Ink `#0F172A` / `#1F2933` | Spine `#475569` | Ticks `#334155` | Grid `#E2E8F0` / `#E9EEF4` | Legend Border `#C0C8D2`
  - Diagnostic Table Bad Cell: bg `#FAF0EF`, text `#96322B` | Good Cell: bg `#EEF7F5`, text `#1B534D` | Right-Axis Accent Navy: `#23486E` or Latency Brick `#CC3311`.

### Palette B: ML Editorial Burgundy & Desaturated Slate (ICLR Polished Curves & Stage Breakdowns)
- **Ours (`AbsorbKV`)**: **Rose-Burgundy** `#AE526F`, solid `ls="-"`, `lw=1.80`, **filled circle** `mfc="#AE526F"`, `zorder=5` (or Okabe-Ito **Vermilion** `#D55E00` with star `marker="*"` in dense $3\times 3$ grids).
- **Reference Ceiling (`Full KV`)**: Charcoal `#30383F` / `#333333`, dashed `(0, (4, 2))` or `ax.axhline(..., ls="--", lw=1.0)`.
- **Baselines (Hollow `mfc="white"` markers!)**:
  - `AsymKV`: Steel Blue `#477DB3` (`"v"`, `ls="-"`) or Muted Purple `#8D62A4` (`"D"`, `ls=":"`)
  - `D2O`: Teal-Jade `#329386` (`"D"`, `(0, (5, 2))`) or Ochre `#E69F00` (`"s"`, `ls="-."`)
  - `CaM`: Warm Ochre `#CB9534` (`"^"`, `ls="-"`) or Green `#009E73` (`"^"`, `ls="--"`)
  - `CUR` (Eviction anchor): Cool Gray `#8B9298` (`"s"`, `(0, (2, 2))`) or `#0072B2` (`"o"`, `ls="-"`)
- **Stage Breakdown 5-Stop Sequence**: Passive I/O ends in pale cool slate (`Prefill` `#DDE3E8`, `Decode` `#BAC3CD`), active algorithmic stages in saturated jewels (`Selection` `#477DB3`, `Routing` `#AE526F`, `Writing` `#329386`) separated by crisp `edgecolor="white", lw=0.7`.

### Palette C: AI Desaturated Tableau + Black-Edged Contrast (AAAI 2-Column)
- **Ours (`GRAFT`)**: **Coral Red** `#D64F4A` (text `#B13A36`), diamond `"D"`, `lw=1.45`, `mec="black"`, `mew=0.45` (or Ice-Blue hatched bar `#A9CCE3` with `\\`).
- **Component / Stratum Roles**:
  - `+TDES` / Scorer / Draft Stage: **Steel Blue** `#4C78A8`
  - `+SABA` / Easy Stratum / Valid Target Edge: **Sage Green** `#72A24D` / `#238A55`
  - Medium Stratum / Oracle Ceiling $B^\star$: **Ochre Gold** `#E0A526` / `#B58B00`
  - Hard Stratum / Mismatch / SABA Slice: **Brick Red** `#C0392B` / `#E15759`
  - Baseline (`DDTree`) / Verification Cost: **Neutral Gray** `#8E8E8E` / `#D9D9D9` (`//` hatch) or Slate `#46577A` dashed `(0, (4, 2))`.
  - Alternating Category Zebra Bands: `#F6F6F6` (`axvspan(..., zorder=0)` on even category indices).

### Universal Figure-Ground Law
> **Why plots look instantly readable**: Never give baselines and `Ours` equal visual weight. `Ours` gets **filled markers + solid thicker stroke (`1.8–2.05 pt`) + highest `zorder`**. Baselines get **hollow white-centered markers (`mfc="white"`) + thinner (`1.15–1.35 pt`) dashed/dash-dot/dotted strokes + lower `zorder`**.

---

## 3. Spines, Grids, Axes & Legends

1. **Spine Geometry**:
   - *Single/Dual Panel Line or Bar Charts*: Despine top and right (`ax.spines[["top", "right"]].set_visible(False)`), keeping crisp `#475569` or `#91979C` `0.65 pt` left/bottom spines. When sharing Y across `1x2` panels (`sharey=True`), optionally hide `axes[1].spines["left"]` and `left=False` ticks for clean Tufte separation.
   - *Dense Multi-Panel Grids (`4x3` E2E, `3x3` RULER, `1x2` CDFs, AAAI boxed `twinx`)*: Keep full 4-spine subtle `#475569` (`0.65 pt`) or black (`0.85 pt`) box frames so panel boundaries remain unmistakable.
   - *Dual-Axis (`twinx`)*: Color the right spine, right tick marks, right tick labels, and right axis title to **match the right-axis data series color** (`ax2.spines["right"].set_color(C_RIGHT)` + `ax2.tick_params(axis="y", colors=C_RIGHT)`).
2. **Grid Discipline**:
   - Always call `ax.set_axisbelow(True)` (`zorder=0`).
   - On bar charts: horizontal Y-grid **only** (`ax.grid(False, axis="x")`), light slate `#E2E8F0` or `#E6E9EC`, `lw=0.5`.
   - On line sweeps / CDFs: subtle dashed `#E2E8F0` (`ls="--", lw=0.5`).
3. **Explicit Data-Fitted Limits & Directional Labels**:
   - Never accept Matplotlib's default auto-ylim with awkward tick intervals or dead whitespace. Specify tight `(ymin, ymax)` and 3–4 clean round `yticks` explicitly.
   - Append directional optimality arrows directly to Y-axis titles: `"Throughput\n(tokens/s) ↑"`, `"Mean Session\nJCT (s) ↓"`, `"P90 TTFT (s) ↓"`, `"Norm. Mean JCT (↓)"`.
4. **Top-Centered Compact Legends**:
   - Place shared multi-column legends **above** the plot frame (`loc="upper center"` or `"lower center"` with `bbox_to_anchor=(0.52, 0.99–1.02)`, `ncol=3..6`), never covering data curves!
   - Either completely frameless (`frameon=False`) or crisp thin border (`frameon=True, facecolor="none", edgecolor="#C0C8D2", lw=0.7`), with tight spacing (`handlelength=1.0–1.95, handletextpad=0.25–0.35, columnspacing=0.6–0.8`).

---

## 4. Seven Signature Visual Idioms (Use When Applicable)

1. **Whisper-Light Advantage Ribbon (`fill_between` vs. Best Baseline)**
   - In multi-rate end-to-end sweeps, compute the envelope of the *best* baseline at each x-point (`best_base = np.max(base_mat, axis=0)` if higher-is-better else `np.min(...)`) and shade only where `Ours` leads:
     ```python
     ax.fill_between(
         xs, best_base, ours_ys, where=cond, interpolate=True,
         color="#0F766E", alpha=0.11, lw=0, zorder=2,
     )
     ```
2. **Welded Diagnostic Micro-Table Beneath Grouped Bars (`GridSpec hspace=0.0`)**
   - For Page-1 Paradox / Motivation figures (e.g., JCT bars + Hit-Rate diamonds above, `Preempt.` & `P50 TTFT` rows welded directly beneath the x-axis spine): use `GridSpec(2, 1, height_ratios=[1.0, 0.305], hspace=0.0)` with conditional cell fills (`#FAF0EF` pale red for thrashing spikes, `#EEF7F5` pale mint for `0` preemptions / best latency).
3. **Dual-Axis Bar + Line with Zebra Category Bands & Corner Channel Tags**
   - When pairing bars (left Y, e.g., mismatch reduction %) with lines (right Y, e.g., normalized TPS), add even-column `#F6F6F6` `axvspan` zebra stripes and disambiguate channels via subtle top-corner text tags (`"Bars: mismatch"` top-left, `"Lines: TPS"` top-right).
4. **White-Pill Multiplier & Reduction Callouts**
   - Annotate key speedup bars (`3.14×`) in bold hero color directly above the bar, and annotate latency-reduction points (`-37%`) with semi-transparent white pill boxes so gridlines never clash with text:
     ```python
     bbox=dict(boxstyle="round,pad=0.07", fc="white", ec="none", alpha=0.86)
     ```
5. **Broken-Y-Axis + Black-Edged Optimal Star Markers ($B^\star$)**
   - When strata span disjoint Y-regimes (e.g., Easy `365–550` vs. Hard `50–250` tok/s), use a 2-row broken-Y `GridSpec(hspace=0.055)` with spine break slashes `(-d, +d)` and mark each curve's optimum with `marker="*", s=78, edgecolor="black", lw=0.45`.
6. **Log-X Empirical Step CDF with P50 & P90 Reference Guides**
   - Plot exact empirical step CDFs (`x_step = np.concatenate(([vals[0]], vals))`, `y_step = np.concatenate(([0.0], np.arange(1, n+1)/n))`) on `xscale("log")` with `NullLocator()` on minor ticks and subtle horizontal `#CBD5E1` dashed guides at `y = 0.5` and `y = 0.9`.
7. **Stacked Horizontal Stage Breakdown with External Arrow Callouts for Thin Slices**
   - Put bold white labels inside wide bars (`Prefill`, `Decode`) and point rounded white-box arrow callouts (`boxstyle="round,pad=0.22"`) to sub-5% algorithmic overhead slices (`Selection`, `Routing`, `Writing` or `TDES`, `SABA`) so thin slices remain 100% legible.
