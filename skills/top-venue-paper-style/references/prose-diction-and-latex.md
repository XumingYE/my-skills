# Micro-Prose, Diction & LaTeX Craftsmanship

Forensic lexical, syntactic, and LaTeX typesetting patterns extracted directly from the author's Systems (`CachePact`), ML (`AbsorbKV`), and AI (`GRAFT`) manuscripts—including before/after diffs between commented-out (`%`) draft lines and final camera-ready prose.

---

## 1. Real Revision Diffs: What Gets Edited Out vs. Kept

Comparing `%` commented drafts against final prose across the author's `.tex` sources reveals six consistent tightening laws:

1. **Replace Abstract Nouns with Execution Causal Chains**
   - *Draft (`%`)*: `"Although this cache-centric approach can raise hit rates, it creates direct contention between prefix retention and active execution over finite GPU memory, blocking ready requests and degrading throughput."`
   - *Final*: `"However, this cache-centric approach can leave insufficient GPU memory for active execution, delaying ready requests and triggering preemptions that negate the benefits of prefix reuse."`
2. **Delete Meta-Defensive Throat-Clearing in Design Overviews**
   - *Draft (`%`)*: `"Based on Section 3, \sys{} co-designs three tightly coupled components around hybrid state validity rather than layering independent policies (Figure 4)."`
   - *Final*: `"Figure~\ref{fig:arch} presents the architecture of \sys{}, which coordinates prefix retention, request admission, and lossless KV compression to reconcile cache reuse with execution demand."`
3. **Replace Vague Adjectives (`negligible`, `fast`) with Multi-Unit Anchors**
   - *Draft (`%`)*: `"...introducing negligible per-round overhead."`
   - *Final*: `"...while adding only $0.15$\,ms of extra tree-build latency per round, accounting for $0.49\%$ of the target model verification latency."`
4. **Compress Multi-Sentence Explanations by Naming the Phenomenon**
   - *Draft (`%`, 115 words)*: `"Because every position contributes a single marginal, a child token's contribution to this score is the same no matter which parent it extends; the ranking therefore reflects how likely each token is on its own..."`
   - *Final (38 words)*: `"The path score reflects only the draft model's confidence in each token in isolation, not how compatible a child is with a specific parent. As a result, a target-compatible token may appear in the tree but be attached to the wrong parent, which we call \textit{parent--child mismatch}."`
5. **Upgrade Conversational Phrasing to Formal Technical Register**
   - `no matter which parent it extends` $\rightarrow$ `regardless of which parent it expands`
   - `pick target-compatible edges` $\rightarrow$ `select target-compatible edges`
   - `And the fixed budget also ignores...` $\rightarrow$ `Moreover, applying the same fixed budget to every round ignores that...`
   - Avoid contractions (`It's noted that...` $\rightarrow$ `Notably,` or state the quantitative fact directly: `\graft{} adds only $0.15$\,ms...`).
6. **Prune Equation Bloat to Fit Column Budgets**
   - Fold verbose multi-line helper normalizations or 16-line trivial greedy loops into 1 clean core equation + 2 crisp prose sentences unless the control flow has non-trivial branching/starvation guards (such as `Algorithm 1: Execution-Aware Request Admission`).

---

## 2. Signature Vocabulary & Transition Lexicon

### High-Frequency Mechanistic Verbs (Use These)
- **Coordination & Tension Resolution**: `reconciles A with B`, `coordinates A with B`, `couples A with B`, `co-designs A and B`, `aligns A with B`, `gates ready requests through...`
- **Memory & Systems Lifecycle**: `reside jointly at the exact same token boundary`, `advances the lease`, `revokes / releases references`, `projects execution memory demand`, `demotes to a lower tier`, `evicts`, `compacts in place`, `packs five pages into four`, `overlaps encoding with DMA transfers`, `hides codec latency behind PCIe bandwidth`, `starves`, `backfills available capacity`, `drains`
- **ML/AI Signal & Representation**: `distills target preference into...`, `instantiates f_\theta as...`, `routes each source to a compatible carrier`, `adapts source content to the retrieval address`, `compromises / contaminates original carrier content`, `exhibits diminishing marginal returns`, `saturates`, `amortizes one-time compression cost over longer generations`, `isolates the contribution/effects of...`, `recovers / restores`
- **Causal & Failure Verbs**: `negates the benefits of`, `undermines the very reuse it seeks to improve`, `triggers self-inflicted thrashing`, `invalidates all matched tokens at once`, `deprives ready requests of`, `inflates queueing delay / JCT`, `outweighs`, `stems from ... respectively`, `prunes`

### Preferred Transitions & Logical Connectors
- **Sharpening a Failure (`However,` + `Moreover,`)**: Use `However,` for Bottleneck 1 or the primary breakdown; follow immediately with `Moreover,` (or `Conversely,`) for the compounding second bottleneck or flip-side dilemma.
- **Intra-Sentence Dichotomy (`whereas` / `while`)**: `"Autoregressive drafters generate each child conditioned on its parent path, whereas DLM drafters predict token distributions for all future positions in one pass."` / `"Once arrival rates exceed GPU memory capacity, both baselines plateau or degrade, whereas \sys{} continues scaling."`
- **Parallel Module Pairing (`First, ... Second, ... Third, ...` or `Meanwhile,`)**: Use `First, ... Second, ... Third, ...` for 3-module system walkthroughs; use `Meanwhile,` when pairing two orthogonal modules or reporting an orthogonal efficiency win alongside throughput/accuracy gains.
- **Zooming into Mechanism (`Specifically,` / `Crucially,` / `In practice,`)**:
  - `Specifically,` introduces the exact operational rule or baseline formula.
  - `Crucially,` highlights the non-obvious structural invariant (`"Crucially, the state size remains constant and does not grow with context length."`).
  - `In practice, we find that...` bridges a theoretical definition (`absorbability`) to a computable runtime proxy (`K/V cosine similarity`).
- **Causal Payoff (`Consequently,` / `As a result,` / `Together, these mechanisms...`)**: Closes an analytical or experimental paragraph by tying internal mechanism behavior (`0 preemptions`, `24.0% smaller KV transfers`) to user-visible metrics (`86.2% lower P90 TTFT`).

### Dispreferred / Banned Words
- Hype adjectives: `novel`, `groundbreaking`, `revolutionary`, `unprecedented`, `seamless`, `massive`, `drastically`, `skyrockets` (prefer `surges by 50.6%`, `inflates by 2.50x`, `substantially reduces`).
- Empty filler openers: `It is worth noting that`, `Needless to say`, `As mentioned earlier in Section X`, `In recent years, with the rapid development of...` (open directly with the technical force: `"To curb the quadratic compute and linear KV cache growth of long-context Transformers..."`).

---

## 3. Paragraph Lead-Ins, Lists, Dashes & Numbers

### Paragraph Lead-In Hierarchy
1. **Intro Challenges & Motivation Takeaways**: `\noindent\textbf{...}` (no extra vertical skip, bold title ending with a period):
   - `\noindent\textbf{1. The hit-rate paradox: chasing higher hit rates triggers self-inflicted thrashing.}`
   - `\noindent\textbf{Takeaway 1. Agent context edits are predominantly confined to the prompt tail.}`
   - `\noindent\textbf{Parent--Child Mismatch.}`
2. **Design / Method / Evaluation / Related Work Sub-Blocks**: `\paragraph{Sentence-cased or Title-cased heading.}` always ending with a period inside the braces (`\paragraph{Projecting memory demand.}`, `\paragraph{Single-point rolling lease vs.\ radix tree.}`, `\paragraph{Testbed.}`). Use `vs.\ ` (with escaped space!) inside headings.
3. **Third-Level Granularity (e.g., Multi-Level Loss Terms)**: `\emph{Distribution level.}`, `\emph{Pairwise level.}`, `\emph{Edge level.}` inline.
4. **Inline Enumerations**: Always attach a non-breaking tie `~` after parenthesized numbers/letters: `(1)~how much GPU memory..., (2)~which idle sessions..., and (3)~in what order...`.
5. **Compact Itemize Lists (Systems Page-Budget Style)**:
   ```latex
   \begin{itemize}\setlength{\itemsep}{2pt}\setlength{\parskip}{0pt}\setlength{\topsep}{3pt}\setlength{\leftmargini}{1.1em}
   \item \textbf{Workload Name}~\cite{key}. Crisp 2-sentence operational profile with mean/max token lengths and pause statistics.
   \end{itemize}
   ```

### Hyphenation, Dashes & Number Formatting Rules
- **Compound Relational Modifiers (`--` en-dash)**: Use double-hyphen en-dash `--` for symmetric pairings: `parent--child compatibility`, `source--carrier pair`, `checkpoint--KV management`, `model--dataset group`.
- **Compound Adjectives (`-` hyphen)**: `cache-centric`, `session-scoped`, `execution-aware`, `carrier-conditioned`, `throughput-optimal`, `state-aware`, `full-block boundary`, `in-place compaction`, `multi-turn`, `long-context`. (Note: no hyphen after `-ly` adverbs: `jointly resident`, `selectively reclaims`).
- **Parenthetical Em-Dash (`---` no spaces)**: `three real-world agent traces---SWE-bench Lite, Weka, and TraceLab Codex---shows that...` (use sparingly; prefer commas or parentheses when cleaner).
- **Units & Thin Spaces (`\,`)**: ALWAYS separate numbers and physical units with a non-breaking thin space `\,`:
  - `$0.15$\,ms`, `1.98\,s`, `32\,GB`, `150\,MB`, `0.6\,sessions/min`, `$7.7$\,tokens/s`, `100\,tokens`.
  - Percentages and `K` token counts attach directly without space: `24.0%`, `86.2%`, `26.2K tokens`, `128K-token prefix`.
  - Thousands separator in math/tables: `$2{,}449.0$\,s` or `1,169.7\,s`.
- **Ranges & Multipliers**:
  - Speedup ranges: `$2.13\times$--$6.36\times$` or `$1.21\text{--}2.17\times$`.
  - Percentage / latency ranges: `93.6\%--98.2\%`, `$208.5\text{--}237.1$\,s`.

---

## 4. Math, Macros & Compact Algorithm Blocks

### Macro Hygiene
- Define one canonical macro for the system/method and invoke consistently:
  - Systems: `\newcommand{\sys}{\textsc{CachePact}\xspace}` $\rightarrow$ `\sys{}`
  - AI/ML: `\newcommand{\graft}{GRAFT}` $\rightarrow$ `\graft{}` (explicit `{}` avoids `\xspace` edge-case glitches)
- Keep notation subscripted with roman upright descriptors (`\mathrm{...}`), never italicized multi-letter words in math mode:
  - Good: $M_{\mathrm{proj}}$, $B_{\mathrm{GPU}}$, $C_{\mathrm{rec}}(o)$, $\mathrm{ETA}(o)$, $T_{\mathrm{age}}$, $\mathcal{L}_{\mathrm{KL}}$, $S_{\mathrm{TDES}}(v)$, $\mathrm{prefix}_t$.
  - Bad: $M_{proj}$, $B_{GPU}$, $score(o)$.

### Narrow-Column Equation Craftsmanship
- Tighten operator delimiter spacing with `\!`: `\max\!\bigl(1, \dots\bigr)`, `\mathrm{softmax}\!\left(\dots\right)`, `\operatorname{concat}\!\left(\dots\right)`.
- Fit wide summations cleanly inside 3.3-inch two-column layouts using local `{\medmuskip=2mu ...}` rather than ugly `\resizebox` on equations:
  ```latex
  \begin{equation}
    {\medmuskip=2mu M_{\mathrm{proj}} = M_{\mathrm{held}} + \sum_{r \in \mathcal{A}' \cup \{c\}} \max\bigl(0, D(r) - H(r)\bigr).}
    \label{eq:proj}
  \end{equation}
  ```
- Group multi-part definitions under a single equation number via `\begin{equation}\begin{gathered} ... \end{gathered}\end{equation}` to avoid burning 3 vertical display blocks.
- Punctuate every displayed equation as part of the surrounding English sentence (trailing `,` before `where ...`, or trailing `.`).

### `booktabs` Algorithm Float (Zero Extra Package Conflicts)
For venues where `algorithm2e` / `algpseudocode` clash with templates, typeset algorithms in a clean single-column `booktabs` tabular float:
```latex
\newcounter{algorithm}
...
\begin{figure}[t]
  \centering
  \refstepcounter{algorithm}\label{alg:admission}
  \footnotesize
  \begin{tabular}{@{}p{\columnwidth}@{}}
    \toprule
    \textbf{Algorithm~\thealgorithm:} Execution-Aware Request Admission \\
    \midrule
    \textbf{Input:} Running requests $\mathcal{A}$, ready requests $\mathcal{W}$, budget $B_{\mathrm{GPU}}$ \\
    \textbf{Output:} Next execution batch $\mathcal{A}' \supseteq \mathcal{A}$ \\
    \hspace{0.4em}1: Sort $\mathcal{W}$ by warm-tier FIFO \\
    \hspace{0.4em}2: \textbf{for each} $c \in \mathcal{W}$ \textbf{do} \\
    \hspace{1.3em}3: Compute $M_{\mathrm{proj}}(\mathcal{A}' \cup \{c\})$ via Eq.~\eqref{eq:proj} \\
    \hspace{0.4em}4: \textbf{return} $\mathcal{A}'$ \\
    \bottomrule
  \end{tabular}
\end{figure}
```

---

## 5. Publication Table & Caption Templates

### Table Design Laws
1. **Pure `booktabs`**: `\toprule`, `\cmidrule(lr){a-b}` (trimmed left/right so adjacent group rules never merge into a continuous line!), `\midrule`, `\bottomrule`. **Never use vertical rules `|`.**
2. **Directional Metric Headers**: Embed `$\downarrow$` or `$\uparrow$` directly in column headers so readers scan optimality direction instantly:
   ```latex
   \newcommand*{\ablationmetric}[2]{\mbox{\bfseries #1\,\ensuremath{#2}}}
   % Usage: \ablationmetric{Mean session JCT}{\downarrow}
   ```
3. **Subtle Semantic Shading (`colortbl`)**:
   - **Systems Full-System Row Highlight**: `\definecolor{oursrow}{HTML}{EAF4F2}` + `\rowcolor{oursrow}` on `\textbf{\sys{} (full)}` at the bottom of ablation tables, separated by `\midrule` above each conceptual tier (`Baselines` | `Single/Partial Modules` | `Full System`).
   - **AI Wide Multi-Benchmark Table**: `\definecolor{tpsshade}{HTML}{EAF6FF}` applied to primary speedup columns via `*{9}{c>{\columncolor{tpsshade}}c}` so paired `(MAT, Sp.)` columns alternate white and whisper-ice-blue across 9 benchmarks.
   - **ML Reference Ceiling Row**: `\rowcolor{blue!7}` (with `\cellcolor{white}` on the rotated `\multirow` model-name column) to visually separate uncompressed `Full KV` upper bound from compressed methods.
4. **Inline Delta Encoding**: In compact single-column ablations, append relative gain or drop directly: `263.5 (+19.4%)` or a dedicated `$\Delta$` column (`0.00`, `-3.95`, `-5.23`).
5. **Caption Placement**: Respect venue convention strictly—**above** tables in AAAI/ICLR (`\caption{...}` before `\resizebox` / `tabular`), **below** (or consistent throughout) in USENIX ATC/OSDI.

### The 3-Part Self-Contained Caption Formula
Write captions so a skim-reader inspecting only figures and tables grasps the setup, visual encoding, and takeaway:
1. **Bold Noun-Phrase Title** (mandatory in ML/AI; crisp noun lead in Systems): `\textbf{Cross-domain generalization of \tdes{}.}` / `\textbf{Motivation and empirical evidence for absorbability.}`
2. **Panel / Visual Encoding Key**: `\textbf{(a)}` ... `\textbf{(b)}` ... or `Bars report parent--child mismatch reduction, while lines report TPS normalized by \ddtree{}.`
3. **Exact Regime & Metric Note**: `Evaluated on Weka at 1.2\,sessions/min. Bold values mark the best score within each model--dataset group.`
