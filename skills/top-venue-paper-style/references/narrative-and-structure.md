# Narrative Architecture & Section-by-Section Blueprints

Distilled from three complete top-conference manuscripts:
- **Systems (OSDI / USENIX ATC)**: `CachePact` (*hybrid LLM multi-turn agent serving*)
- **ML (ICLR)**: `AbsorbKV` (*co-designed selection and writing for KV cache merging*)
- **AI (AAAI)**: `GRAFT` (*throughput-oriented DLM draft-tree construction*)

---

## 1. Pre-Writing Governance Pipeline (5-Stage Contract)

Never start drafting `.tex` prose from a loose idea. Lock five lightweight markdown contracts first:

1. **Honest Kill-Switch (`paper_story.md`)**:
   - Evaluate microbenchmark wins against end-to-end wall-clock reality early. If a low-level kernel wins `1.98x` isolated microbenchmarks yet loses end-to-end throughput due to surrounding pipeline costs, kill the weak claim and pivot to orthogonal mechanisms that move end-to-end metrics.
2. **Story Freeze & Negative Guardrails (`STORY_FREEZE.md`)**:
   - Lock 6 items on one page: `Working Title`, `One-Sentence Thesis`, `Core Problem Framing`, `3 Contribution Bullets`, `Abstract Skeleton`, and `Figure 1 Caption`.
   - Include explicit **`Do-Not-Drift Rules`** documenting what must *not* be overclaimed (e.g., *"Do not claim additivity between Component A and Component B; report their interaction honestly"*; *"Do not claim accuracy gains on every task when the objective is throughput-oriented"*).
3. **Claim-to-Artifact Ledger (`EVIDENCE_MAP.md`)**:
   - Map every numbered main-text claim to: (a) exact claim wording, (b) summary table including negative/edge-case rows (e.g., *"Improves throughput on 9/10 datasets; discuss MT-Bench as a negative case"*), (c) exact JSON/CSV artifact paths, and (d) target section/figure/table placement.
   - Embed `% Replay inputs: <relative_artifact_path>` provenance comments above empirical tables and motivation figures in `.tex` files so every number remains auditable.
4. **Zero-Hallucination Citation Ledger (`CITATION_VERIFICATION.md`)**:
   - Verify every BibTeX entry against primary venue proceedings (OSDI/ATC/ICLR/NeurIPS/ACL/PMLR pages or DOI) and record a one-line functional reason why that key is cited. Zero unverified or unused keys.
5. **Lexical Lock & 10-Sentence Reverse Outline (`METHOD_OUTLINE.md`)**:
   - Lock every mathematical symbol before writing Method/Design (e.g., distinguish static budget $B$ in Preliminaries from per-round $B_t$ in Method; forbid stray hats $\hat{x}$ unless defined as unit-norm vectors; lock distinct adjectives like `parent-conditioned` [AR generation] vs. `parent-conditional` [edge scorer]).
   - Forbid misleading sequential transitions (`"first ... then ..."`) when two modules operate in parallel at runtime.
   - Verify that the entire Method/Design section compresses cleanly into 8–12 one-sentence topic statements (one per paragraph).

---

## 2. Title & System Naming Formulas

### Naming Conventions
- **System / Framework Name**: Short, evocative compound noun or metaphor (`CachePact`, `AbsorbKV`, `GRAFT`). Typeset via a dedicated macro: `\newcommand{\sys}{\textsc{CachePact}\xspace}` (Systems) or `\newcommand{\graft}{GRAFT}` invoked with explicit `\graft{}` (AAAI/ICLR). Never force awkward multi-word backronyms onto an already clean metaphor.
- **Component Names**: 2–3 functional noun phrases or crisp 4-letter acronyms that mirror the diagnosed bottlenecks 1-to-1:
  - *Systems*: `Rolling Prefix Leases` + `Execution-Aware Admission` + `Lossless KV Codec`
  - *ICLR*: `Hybrid Selector` + `Adaptive Absorption`
  - *AAAI*: `Target-Distilled Edge Scoring (TDES)` + `State-Aware Budget Allocation (SABA)` (prefer principled *"State-Aware Allocation"* over heuristic *"Dynamic Control"*).

### Title Archetypes
- **Systems Archetype**: `<System>: Coordinating/Reconciling <Tension A> and <Tension B> for <Target Workload/Architecture>`
  - *Example*: `CachePact: Coordinating Prefix Retention and Execution for Hybrid LLM Agent Serving`
- **ML Co-Design Archetype**: `<Method>: Co-designing <Stage 1> and <Stage 2> for <Core Problem>`
  - *Example*: `AbsorbKV: Co-designing Selection and Writing for KV Cache Merging`
- **AI Optimization Archetype**: `<Method>: <Objective>-Oriented <Core Task> for <Model Paradigm>`
  - *Example*: `GRAFT: Throughput-Oriented Draft Tree Construction for DLM-Based Speculative Decoding`
- **Rejected Anti-Patterns**: Never use `Rethinking...`, `Towards...`, `Unleashing...`, or asymmetric titles that name only one of two core modules.

---

## 3. Abstract 6-Move Anatomy (150–195 Words)

Every abstract executes six tight moves with zero filler sentences:

| Move | Function | Systems Realization (`CachePact`) | ML/AI Realization (`AbsorbKV` / `GRAFT`) |
|---|---|---|---|
| **1. Context & Value** | Why the regime matters now (1 sentence) | Hybrid LLMs combine FA with linear recurrent layers to cut long-context cost, yet prefix reuse requires aligned state checkpoints + FA KV in GPU memory. | Tree speculative decoding improves MAT by verifying multiple draft paths in one target pass / KV compression cuts long-context memory, while merging transfers evicted info into retained states. |
| **2. Existing Approach** | How current systems/methods operate (1–2 sentences) | Existing hybrid caches retain multiple checkpoints and FA KV pages to raise prefix reuse. | Existing DLM tree builders pick high-probability per-position tokens under a fixed budget / Existing merging methods select retained states by importance alone. |
| **3. Failure / Bottleneck** | Concrete causal breakdown (`However,` + `Moreover,`) | `However, this cache-centric approach can leave insufficient GPU memory for active execution, delaying ready requests and triggering preemptions that negate the benefits of prefix reuse.` | `However, ... resulting in \textit{parent--child mismatch}. Moreover, ... resulting in \textit{budget misallocation}.` / `However, selection constrains merging... a state may be evicted when no retained state can preserve it.` |
| **4. Thesis / Conceptual Bridge** | Introduce system or unifying concept (1 sentence) | `We present \sys{}, a hybrid LLM serving system that reconciles prefix retention with execution demand.` | `We introduce \emph{absorbability} to characterize... Guided by this insight, we propose \textsc{AbsorbKV}, which co-designs...` |
| **5. 1-to-1 Mechanisms** | Walk through 2–3 mechanisms in execution causal order (2–3 sentences) | `Exploiting tail locality..., \sys{} maintains a single rolling prefix lease... \sys{} then couples these leases with execution-aware admission... To further relieve memory pressure..., \sys{} exploits BF16 exponent locality to losslessly compress idle FA KV pages by 24.0\% on demand.` | `\graft{} distills target model preference into a lightweight edge scorer... Meanwhile, \graft{} selects the throughput-optimal tree budget...` |
| **6. Headline Numbers** | Primary wins + diagnostic/accuracy anchor (1–2 sentences) | `...achieves up to $3.14\times$ higher throughput, 86.2\% lower P90 TTFT, and 89.2\% lower mean session JCT compared to existing solutions.` | `$2.13\times$--$6.36\times$ end-to-end speedup... reduces parent--child mismatch by up to $47\%$ and lowers average tree budget by $55\%$.` / `On Qwen3-8B with a 10\% budget, achieves 42.10 on LongBench and 39.01 on RULER-16K vs. 35.44 and 25.59.` |

> **Acronym Hygiene Rule in Abstracts**: Limit abstracts to **at most 2 acronyms** beyond standard metrics (`KV`, `LLM`, `GPU`, `TTFT`, `JCT`). Do **not** introduce sub-component acronyms (`TDES`, `SABA`) or baseline acronyms (`DFlash`, `DDTree`) inside the abstract if descriptive phrases (`a lightweight edge scorer`, `the state-of-the-art DLM tree-construction baseline`) read cleaner.

---

## 4. Introduction Blueprints

### Mode A: Systems Introduction (6 Paragraphs, Figure 1 on Page 1 Top)
1. **Para 1 — Architectural Shift & Hard Constraint**: Why the modern model/hardware trend is adopted (with 4–5 current citations), ending with the exact physical invariant that makes systems management hard (*"Because recurrent layers update a fixed-size state matrix \emph{in place}... resuming requires \emph{all} state checkpoints and associated FA KV pages to reside jointly at the exact same token boundary"*).
2. **Para 2 — Workload Pressure & Baseline Measurement**: Why real production workloads (`multi-turn LLM agents`) expose this bottleneck, immediately backed by a real trace replay measurement (*"yet replaying SWE-bench agent traces on vLLM yields cache hits on only 36.5% of reusable prefix tokens, with 44.0% missing due to... and 15.3% due to..."*).
3. **Para 3 — Prior Art Gap & Tension Statement**: Group prior systems into 2 crisp camps (e.g., *cache-management* vs. *FA agent schedulers*), state why naive combination fails (forward-referencing the ablation section: `as demonstrated in Section~\ref{sec:eval-ablation}`), and pivot: `This tension between X and Y poses two compounding challenges:`
4. **Paras 4 & 5 — Numbered Paradoxes / Dilemmas (`\noindent\textbf{1. The hit-rate paradox: ...}`)**:
   - Name each challenge as a memorable paradox or dilemma with a colon + active declarative summary:
     - `\noindent\textbf{1. The hit-rate paradox: chasing higher hit rates triggers self-inflicted thrashing.}`
     - `\noindent\textbf{2. The idle-agent retention dilemma: retaining prefixes delays ready requests, while eviction delays returning agents.}`
   - Prove **both** challenges directly using numbers visible in **Figure 1** on Page 1 (`In Figure~\ref{fig:intro}, Marconi raises hit rates from 67.3% to 75.5% yet suffers $5.4\times$ more preemptions and 13.3% higher mean session JCT...`).
5. **Para 6 — System Overview (`First, ... Second, ... Third, ...`)**: Introduce `\sys{}` and walk through its 3 co-designed mechanisms with italicized abstraction names (`\emph{rolling prefix leases}`, `\emph{execution-aware admission controller}`, `\emph{lossless KV codec}`).
6. **Para 7 — Implementation Footprint & Dual-Scenario Headline Numbers**: State the real base stack (`on top of vLLM and LMCache without modifying attention or recurrent kernels`) and report exact peak improvements across each evaluation regime (`In GPU-only serving... Under cache offloading... Meanwhile, lossless compression cuts... with zero accuracy loss`).

### Mode B: ML / AI Introduction (5–7 Paragraphs + 3 Contribution Bullets)
1. **Para 1 — Deployment Bottleneck & Existing Paradigm**: Anchor in real deployment pressure (agentic KV growth or single-token AR GPU underutilization), introduce the paradigm (KV merging or tree speculative decoding), and plant **all governing metrics** in the final sentence (*"...driven by both mean accepted tokens (MAT) and verification overhead"*).
2. **Para 2 — Structural Gap in Prior Work**: Categorize prior art cleanly in 2–3 sentences, define crisp role terminology (`\emph{source}` vs. `\emph{carrier}`, or `\textbf{parent-conditioned}` vs. `\textbf{parent-agnostic}`), and bold the core overlooked dependency:
   - `\textbf{Selecting which KV states to retain determines both the information preserved directly and the carriers available to represent evicted information.}`
3. **Para 3–4 — Figure 1 Walkthrough (Counterfactual Toy Case + Empirical Proxy)**:
   - **Panel (a) Micro-Case**: Walk through a concrete 2-slot state example ($U, R_1, R_2$) or real decoding prompt (`\texttt{of}\rightarrow\texttt{is}` vs. `\texttt{fruits}\rightarrow\texttt{is}` under budget 128 vs. 80) showing *why* existing scoring/selection fails.
   - **Panel (b)/(c) Empirical Law**: Pair the toy case immediately with a real empirical measurement across tasks/layers (e.g., K/V cosine similarity vs. attention-output MSE; cross-task mismatch rate + multi-stratum budget trade-off curves). Formally name the unifying concept (`\textbf{absorbability}`, `\textit{parent--child mismatch}`, `\textit{budget misallocation}`).
4. **Para 5 — Method Synthesis**: Introduce `\textbf{\textsc{Method}}` and show the 1-to-1 resolution (`determines \textbf{which edges enter the tree} and \textbf{how large the tree should be}`). Highlight interface compatibility (`requires no auxiliary KV slots or modifications to the standard attention interface`).
5. **Contribution List (`Our contributions are as follows:` + `\begin{itemize}`)**:
   - **Bullet 1 (Concept / Diagnosis)**: Formalize the new concept or dual bottlenecks and their root cause.
   - **Bullet 2 (Co-Designed Method)**: Summarize the 2-component framework and how they interact.
   - **Bullet 3 (Empirical & Efficiency Proof)**: Models $\times$ benchmarks + headline gains + overhead (`only $0.15$\,ms extra latency/round`).

---

## 5. Motivation, Design/Method, Evaluation & Related Work Arcs

### Systems `\section{Motivation}`: The 4-Beat Inductive Loop
Every Motivation subsection (`3.1`, `3.2`, `3.3`) corresponds 1-to-1 to a Design subsection (`4.2`, `4.3`, `4.4`) and strictly executes four beats:
1. **Operational Metric Definition**: Define the exact measurement (`We define the edit depth as...`).
2. **Real-Trace Evidence**: Present a compact table or timeline/CDF figure across all production workloads.
3. **Pathological Micro-Trace Walkthrough**: Trace a single real request with exact token counts (`Marconi reuses 39,984 of the 40,091 prompt tokens (99.7%)... prefills the remaining 107 tokens... At the next scheduling step, however, the request is preempted... invalidates all 39,984 matched tokens at once`).
4. **Declarative Takeaway + Design Bridge**:
   ```latex
   \noindent\textbf{Takeaway 2. Prefix admission must account for future execution memory demand.} An execution-aware admission controller projects the GPU memory requirements of incoming and running requests, admitting a new request only when sufficient capacity remains for their subsequent execution.
   ```

### Systems `\section{\sys{} Design}` & `\subsection{Implementation}`
- **`\subsection{Overview}`**: 1 concise paragraph + `Figure: System Overview` (`First, ... (Section 4.2) ... Second, ... (Section 4.3) ... Third, ... (Section 4.4)`). Zero defensive comparisons in Overview.
- **Mechanism Subsections**:
  - Open by linking back to the specific Motivation failure (`Retaining warm prefixes without controlling execution concurrency triggers the hit-rate paradox (Section~\ref{sec:mot-admission}).`).
  - Frame multi-part controllers via explicit numbered questions (`Whenever a ready request $c$ is considered..., the controller addresses three questions: (1)~..., (2)~..., and (3)~...`) followed by matching `\paragraph{...}` blocks and a clean `booktabs`-framed `Algorithm 1`.
  - Address **real systems corner cases**: starvation prevention (`aging threshold $T_{\mathrm{age}}$`), deadlock-free oversized request progress ($\mathcal{A}' = \emptyset$), outlier fallback (`stores raw page instead`), and DMA/compute double-buffering overlap.
- **`\subsection{Implementation}`**: State exact **lines of code** (`~1,800 lines of Python and Triton`, `<90 lines of Triton kernels`), exact base versions (`vLLM V1`, `LMCache`, POSIX `O_DIRECT`), and explicitly state what is **unmodified** (`leaves all attention and recurrent computation kernels unmodified and remains compatible with CUDA Graph execution`).

### ML/AI `\section{Preliminaries}` & `\section{Method}`
- Move all baseline definitions into `\section{Preliminaries}` (3–4 `\paragraph{}` blocks) so `\section{Method}` is 100% the author's contribution.
- Inside each Method component:
  1. State *why* a naive formula fails (e.g., *"Simply averaging the original source value into the carrier ignores this change in retrieval address"*; *"Computing medians on a GPU requires sorting and stalls memory-bound kernels"*).
  2. Present the clean equation (1–3 lines max) and explain every term immediately (`where $k_e - k_c$ captures..., while $v_e - v_c$ captures...`).
  3. Close the module with an **inline parameter & runtime overhead proof** (`contains $0.53$M trainable parameters and adds only $0.04$\,ms per decoding round, approximately $0.13\%$ of target verification latency`; `6.46M trainable parameters, corresponding to 0.079% of the backbone`).
  4. When combining multi-term training losses ($\mathcal{L} = \mathcal{L}_1 + \mathcal{L}_2 + \mathcal{L}_3$), introduce each loss term by stating the exact blind spot of the preceding term.

### `\section{Evaluation}` / `\section{Experiments}` Progression
1. **Setup**: `\paragraph{Testbed.}` (exact GPU model, CPU, NVMe, vLLM/PyTorch/CUDA versions, CUDA Graph mode `FULL_AND_PIECEWISE`, fixed default hyperparameters *without per-workload tuning*) $\rightarrow$ `\paragraph{Baselines.}` (numbered `(1)`..`(k)` under identical hardware/budgets) $\rightarrow$ `\paragraph{Workloads / Models & Benchmarks.}` (quantify prompt lengths, decode lengths, pause durations, arrival-rate sweep table from light load past saturation) $\rightarrow$ `\paragraph{Metrics.}` (numbered `(1)`..`(m)` operational definitions).
2. **Headline End-to-End Results**:
   - Anchor big `table*` or `figure*` at the top of the page.
   - Walk from light-load parity (proving zero runtime tax) $\rightarrow$ saturation divergence $\rightarrow$ mechanistic root-cause explanation linking secondary diagnostic plots (hit rate, preemptions, stage breakdown) directly back to primary metrics (throughput, JCT, TTFT, accuracy).
   - In ML/AI multi-model tables, organize commentary into `\textbf{(I)}`, `\textbf{(II)}`, `\textbf{(III)}` mechanistic takeaways (including why metric A and metric B decouple, or why structured math/code gains differ from open-ended tasks).
3. **Distribution & Tail Analysis (Systems) / Out-of-Distribution Generalization (ML/AI)**:
   - Systems: Full empirical TTFT CDF showing left-shift across median *and* P90/P95 (`reduces latency across the entire request distribution rather than only at the tail`).
   - ML/AI: Strict zero-shot cross-domain transfer (train writer/scorer on LongBench or GSM8K *only* $\rightarrow$ test without retraining on RULER-128K, AIME25, MBPP, SWE-bench).
4. **Interaction-Aware Ablation Study**:
   - Never just report single-component drops; explicitly quantify **super-linear synergy / co-design interaction**!
   - *Systems example*: Show `Lease only` (+3.3% hit rate) and `Admission only` (+3.4% hit rate) fail in isolation, whereas `Lease + Admission` jumps super-linearly to `93.7%` hit rate (`confirming that hybrid retention and execution-aware admission fail in isolation and must be co-designed`).
   - *ML example*: Show writer gain under importance-only selection (`+1.28`) vs. under Hybrid Selection (`+2.99`), proving selection creates a better support for writing.
5. **Design-Choice Isolation, Counterfactual Oracle & Sensitivity**:
   - Isolate specific design choices holding everything else fixed (`Single-point rolling lease vs. radix tree` under identical admission & codec; `Same-prefix counterfactual oracle tracking` retaining `94.1%` oracle utility; `Alternative importance estimator plug-in` `AbsorbKV_CUR` vs. `AbsorbKV_KVzip`; hyperparameter sweep including the **over-weighting failure regime** to explain trade-off boundaries honestly).

### `\section{Related Work}` & `\section{Conclusion}`
- **Related Work**: 3 thematic `\paragraph{Topic.}` blocks (6–9 lines each). Every paragraph follows: (1) cluster prior works by mechanism (not author list: *"Prior work reduces X through A [1,2], B [3,4], and C [5]"*), (2) summarize the 2–3 closest competitors in 1 precise mechanistic sentence each, and (3) close with `Unlike these approaches that..., \sys{}...` or `In contrast, \sys{}...` pinpointing the structural assumption gap.
- **Conclusion**: Single compact paragraph (4–5 sentences, ~90–120 words): restate system/method + core tension resolved $\rightarrow$ 1-sentence synthesis of co-designed mechanisms $\rightarrow$ headline quantitative gains. In AI venues (AAAI), optionally include 2 honest sentences on architectural scope/future direction (`Although \graft{} improves..., it still executes... sequentially; concurrent speculative decoding remains an interesting direction`).
