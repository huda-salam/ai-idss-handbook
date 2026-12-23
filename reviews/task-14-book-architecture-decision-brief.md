# Task 14 — Executive-First Book Architecture Decision Brief

- **Date:** 2026-12-23
- **Role:** Chief Strategy Officer, Senior Investment Intelligence Advisor & Executive Book Architect
- **Repository:** `huda-salam/ai-idss-handbook` (`main`, audited baseline commit `f25c6958a77a3a67968047354ea22b4229e3fe75`)
- **Governance Status:** **Decision Brief Only — Neither Option A nor Option B Is Approved.** Zero canonical chapters modified or reordered; zero ADR 0004 created; zero Task 10/11 artifacts altered or deleted.
- **Governing References:**
  - [`foundation/ai-idss-strategic-north-star.md`](../foundation/ai-idss-strategic-north-star.md) *(Task 12)*
  - [`reviews/task-12-editorial-alignment-audit.md`](./task-12-editorial-alignment-audit.md) & [`reviews/task-12-executive-summary.md`](./task-12-executive-summary.md)
  - [`references/technical-reference-index.md`](../references/technical-reference-index.md) & [`reviews/task-13-front-door-alignment-review.md`](./task-13-front-door-alignment-review.md) *(Task 13)*

---

## 1. Executive Summary

Tasks 12 and 13 re-anchored the repository around its durable identity—**AI-IDSS Strategy & Intelligence Advisor for the Investment Director**—and separated supporting IT/vendor handover specifications into [`references/technical-reference-index.md`](../references/technical-reference-index.md). One core structural decision now requires explicit author approval before any chapter-level editing begins:

> **Decision Needed:** Should the handbook **(Option A)** reorganize into an **Executive-First 12-Chapter Architecture**—placing Strategic, Investment, and Advisory Intelligence ahead of Technical Enablers and adding a dedicated **W5H1 Solution Translation** chapter—or **(Option B)** **retain the current 11-chapter structure** and embed W5H1 inside existing chapters?

- **Recommendation:** **Adopt Option A (Executive-First 12-Chapter Architecture)**, executed in a disciplined, preservation-first migration that keeps ~85–90% of existing canonical chapter content intact.
- **Why:** Option A resolves the book's two remaining structural defects in one clean step—eliminating the premature technical detour in current Part II (`Ch. 3–4`) and giving **W5H1 Solution Translation** a first-class canonical home where an Investment Director and Strategy Advisor learn to commission tools without designing code. Option B avoids chapter renumbering but leaves technical stack plumbing ahead of core investment intelligence and compresses W5H1 into a secondary subsection.
- **Hard Stop Notice:** No structural migration or `ADR 0004` authoring will occur until the author signs off on the decisions in §9.

---

## 2. Current-State Diagnosis *(Verified Facts vs. Editorial Assessment)*

### Verified Repository Facts (`f25c695`)
1. **Active Structure (Release v2.0):** 11 canonical chapters across 5 parts totaling **1,952 lines** (`chapters/chapter-01..11/index.md`), plus 4 Executive Pocket Playbook cards (`playbook/`), 12 verified evidence logs (`research/evidence/`), and VitePress mirrors (`docs/`).
2. **Current Narrative Sequence:**
   - *Part I:* Ch. 1 (Mandate & Framing) → Ch. 2 (Epistemic & Probabilistic Discipline)
   - *Part II:* Ch. 3 (Anatomy of an AI-IDSS) → Ch. 4 (Data Governance, Signal Quality & Security)
   - *Part III:* Ch. 5 (Country Macro & Sector Micro) → Ch. 6 (Pre-Investment Underwriting) → Ch. 7 (Post-Investment Portfolio, Restructuring & Exit)
   - *Part IV:* Ch. 8 (Decision Memos & EWS) → Ch. 9 (HITL & Accountability)
   - *Part V:* Ch. 10 (Red-Teaming, Failure Modes & Bias) → Ch. 11 (90-Day Roadmap & Evaluation)
3. **W5H1 Absence in Canonical Book:** Zero chapters and zero Playbook cards currently contain the **W5H1 Solution Translation Framework**, a reusable **W5H1 Solution Brief Worksheet**, or the explicit 3-tier requirement separation (*Business/Decision*, *Functional*, *Technical*). W5H1 currently lives only in `foundation/ai-idss-strategic-north-star.md`.
4. **Cross-Reference Footprint:** Automated repository scan at `f25c695` confirms **555 chapter cross-reference occurrences** (`485` across `chapters/`, `playbook/`, `foundation/`, `docs/index.md`, and `docs/.vitepress/config.mts`, plus `70` across `research/evidence/`), mirrored in `docs/`.
5. **Technical Handover Separation Complete (Task 13):** Task 10, Task 11 (Rev 2.0), and the v2.1 design/readiness/acceptance suite are preserved intact in `reviews/` and clearly indexed outside the primary narrative in `references/technical-reference-index.md`.

### Editorial Diagnosis *(Judgment)*
- **Structural Friction:** An Investment Director reading sequentially hits *GraphRAG, BM25, W3C PROV-DM, Vec2Text, CDC/webhooks,* and *typed JSON orchestrators* in Chapters 3–4 before encountering a single page on macro-micro regimes, underwriting, portfolio monitoring, or executive decision memos.
- **High-Value Material Already Exists:** Chapters 1, 2, 5, 6, 7, 8, 9, 10, and 11 are substantively strong (`CORE`). The problem is **sequence, W5H1 omission, and localized technical leakage in Ch. 3–4**—not poor writing.

---

## 3. Option A vs. Option B — Detailed Comparison

### Option A — Executive-First 12-Chapter Architecture *(Recommended)*
Reorganizes the existing 11 chapters into a 5-part executive learning journey, places **Strategic, Investment, Risk, and Advisory Intelligence** before **Technical Enablers**, and introduces **one new dedicated CORE chapter** for **W5H1 Solution Translation** (paired with a reusable worksheet and Pocket Card 5).

- **Advantages:**
  - Matches how an Investment Director actually thinks: *North Star & Truth Discipline → Strategic & Investment Intelligence → Intelligent Advisory & Resilience → Translating Needs into Solutions (W5H1 + Enablers) → Governance & 90-Day Rollout*.
  - Gives **W5H1 Solution Translation** full canonical ownership, a practical worksheet, and clean separation from software implementation.
  - Naturally frames technical architecture and data governance (`Ch. 9–10`) as **ENABLERs** for evaluating IT/vendor proposals *after* the reader understands what intelligence they need.
  - Cleanly isolates `CORE`, `ENABLER`, and `HANDOVER` boundaries across the book's table of contents.
- **Disadvantages:**
  - Requires renumbering 9 existing chapters (`Ch. 3–11`), updating ~555 cross-references (plus `docs/` mirrors and `research/evidence/` mapping), and updating VitePress URLs/sidebar.
  - Requires drafting one new canonical chapter (W5H1) and one new Playbook card, plus light surgical de-jargoning of current Ch. 3–4.

### Option B — Retain 11 Chapters *(Integrate W5H1 In-Place)*
Keeps the exact current 11-chapter numbering and 5-part order (ADR 0002 / ADR 0003), embedding W5H1 Solution Translation as a new section inside existing Chapter 3 (*Anatomy of an AI-IDSS*) or Chapter 11 (*90-Day Roadmap*), plus adding a W5H1 worksheet to `playbook/` or `templates/`.

- **Advantages:**
  - Zero chapter renumbering, zero URL breakage, and minimal cross-reference churn.
  - Lowest short-term editorial effort; preserves ADR 0002/0003 chapter numbers verbatim.
- **Disadvantages:**
  - Leaves **Part II (Technical Architecture & Data — Ch. 3–4)** sitting directly in front of **Part III (Core Business — Ch. 5–7)**, preserving the "technical manual first" reading experience for Investment Directors.
  - Forces W5H1 into a cramped subsection inside either an ENABLER technical chapter (Ch. 3—blurring business needs with software anatomy) or a rollout chapter (Ch. 11—arriving too late in the learning journey).
  - Fails to separate *Knowledge & Institutional Memory* cleanly from Layer 1 vector/ACL engineering, leaving `CORE` and `ENABLER` mixed in the early narrative.

### Evaluation Matrix Across Six Required Criteria

| Evaluation Criterion | Option A — Executive-First 12 Chapters | Option B — Retain 11 Chapters | Assessment |
|---|---|---|---|
| **1. Investment Director Learning Journey** | **High:** Starts immediately with mandate, truth discipline, macro-micro foresight, underwriting, portfolio, memos, and red-teaming before touching technical enablers. | **Moderate-Low:** Forces executives through Layer 1–3 stack, RAG, and vector-DB ACLs in Ch. 3–4 before any investment intelligence chapter. | **Option A wins decisively** |
| **2. Strategy & Intelligence Advisor Responsibilities** | **High:** Mirrors the advisor's real workflow end-to-end: frame → verify → analyze → advise → challenge → commission via W5H1 → govern. | **Moderate:** Covers all topics eventually, but splits advisory commissioning (W5H1) awkwardly between Ch. 3 and Ch. 11. | **Option A wins** |
| **3. Seven AI-IDSS Capability Domains** | **High:** All 7 domains map cleanly and visibly onto Parts I–V with zero awkward bundling; Strategic Intelligence and Institutional Memory gain clear homes. | **Moderate:** Domains 1–7 remain scattered across legacy D1–D8 slots; Technical Enablers (Part II) interrupt Domain 1–4 progression. | **Option A wins** |
| **4. CORE / ENABLER / HANDOVER Boundaries** | **High:** Parts I–III & V are clearly **CORE**, Part IV pairs **W5H1 (CORE)** with **Ch. 9–10 (ENABLER)**, and **HANDOVER** sits cleanly outside in `references/`. | **Moderate:** `ENABLER` chapters (Ch. 3–4) sit embedded between `CORE` Part I and `CORE` Part III, creating structural bleed. | **Option A wins** |
| **5. W5H1 Practical Usability** | **High:** Dedicated Ch. 8 with worked examples, 3-tier requirement separation, vendor evaluation rubric, and reusable worksheet + Pocket Card 5. | **Moderate-Low:** W5H1 becomes a secondary subsection competing for space inside an already dense Ch. 3 (189 lines) or Ch. 11 (184 lines). | **Option A wins decisively** |
| **6. Editorial Complexity & Content Duplication** | **Moderate (One-Time):** Requires systematic renumbering across ~555 references, but *reduces* long-term duplication by giving W5H1 and Enablers clean canonical homes. | **Low (Short-Term):** Zero renumbering, but risks duplicating W5H1 guidance across Ch. 1, Ch. 3, and Ch. 11 to compensate for lack of a single owner. | **Option B lower short-term cost; Option A cleaner long-term** |

---

## 4. Complete Chapter Mapping Matrix *(All 11 Existing Chapters Accounted For)*

Every existing canonical chapter (`Ch. 1–11`) is explicitly preserved and mapped below—**zero chapters are deleted or silently discarded**.

| Current Ch. (Release v2.0) | Current Title & Lines | Option A Destination (12-Chapter Executive-First) | Option B Destination (11-Chapter Retained) | Content Preservation Plan |
|---|---|---|---|---|
| **Ch. 1** | The Advisor Mandate & Investment Decision Architecture *(174 lines)* | **New Ch. 1** *(Part I)*: AI-IDSS Strategic North Star, Intelligent Advisory & Decision Framing | **Ch. 1** *(unchanged position)* | **Preserve ~90%.** Add concise North Star / Intelligent Advisory framing and fix §8 "five-stage" → "six-stage". |
| **Ch. 2** | Epistemic Discipline, Probabilistic Reasoning & Evidence Boundaries *(209 lines)* | **New Ch. 2** *(Part I)*: Epistemic Discipline, Evidence Quality & Practical Uncertainty | **Ch. 2** *(unchanged position)* | **Preserve ~90%.** Keep 8 claim types, ICD 203, VoI, ACH, Admiralty grading; apply v2.1 clarity fix (keep math executive-accessible, no unnecessary formalism). |
| **Ch. 3** | Anatomy of an AI-IDSS *(189 lines)* | **New Ch. 9** *(Part IV — ENABLER)*: Understanding AI-IDSS Capabilities & Architectural Boundaries | **Ch. 3** *(unchanged position + W5H1 subsection)* | **Preserve ~75% as ENABLER.** Keep 3-layer conceptual model, 4-function split, zero-LLM-math rule, security boundaries & 10-Q Audit; link GraphRAG/JSON-orchestrator implementation details to `references/technical-reference-index.md`. |
| **Ch. 4** | Data Governance, Signal Quality & Security *(161 lines)* | **New Ch. 10** *(Part IV — ENABLER)*: Knowledge, Evidence Management & Confidentiality Governance | **Ch. 4** *(unchanged position)* | **Preserve ~75% as ENABLER.** Keep BCBS 239 hygiene, 4 signal traps, 4-tier confidentiality, cross-border privacy & Zone A/B split; add Institutional Memory; link BM25/CDC/Vec2Text/PROV-DM plumbing to Handover Index. |
| **Ch. 5** | Country Macroeconomics, Sector Microeconomics & AI-IDSS Signal Transmission *(234 lines)* | **New Ch. 3** *(Part II — CORE)*: Strategic Intelligence, Macro-Micro Regimes & Foresight | **Ch. 5** *(unchanged position)* | **Preserve ~95%.** Keep KLR, CRP/$\lambda$, Porter Five Forces, PIRs, scenarios, causal loops, rival bargaining; lightly enrich with weak-signal horizon scanning. |
| **Ch. 6** | Investment Economics, Deal Sourcing & Underwriting *(199 lines)* | **New Ch. 4** *(Part II — CORE)*: Pre-Investment Intelligence: Sourcing, Diligence, Underwriting & Structuring | **Ch. 6** *(unchanged position)* | **Preserve ~95%.** Keep deal funnel, DCF/$\text{RR}$, ILPA returns, Merton credit, Reference Class, Real Options, Winner's Curse, Adverse Selection, Non-Financial Scorecard. |
| **Ch. 7** | Portfolio Management, Value Creation, Restructuring & Exit *(173 lines)* | **New Ch. 5** *(Part II — CORE)*: Post-Investment Intelligence: Portfolio Telemetry, Value Creation, Restructuring & Exit | **Ch. 7** *(unchanged position)* | **Preserve ~95%.** Keep value-creation pillars, working-capital telemetry, Altman EMS, bear-market correlation, Prospect Theory, restructuring triage, exit readiness; keep portfolio risk budgeting practical. |
| **Ch. 8** | Decision Memos & Early Warning Systems *(158 lines)* | **New Ch. 6** *(Part III — CORE)*: Decision Intelligence, Executive Memos & Early Warning Systems | **Ch. 8** *(unchanged position)* | **Preserve ~95%.** Keep 6-element Decision Quality memo, Strategy Generation Table, non-false-precision trade-offs, cry-wolf science, 3-tier EWS, Flash Alert. |
| **Ch. 9** | Human-in-the-Loop & Decision Accountability *(162 lines)* | **New Ch. 11** *(Part V — CORE)*: Human Authority, HITL Gates & Decision Accountability | **Ch. 9** *(unchanged position)* | **Preserve ~95%.** Keep 4-stage human-automation split, anti-rubber-stamping, 3-tier gates, RACI, Override Protocol, Decision Record (decouple ICD 203 verbal bands from Brier midpoints). |
| **Ch. 10** | Red-Teaming, Failure Modes & Cognitive Bias *(149 lines)* | **New Ch. 7** *(Part III — CORE)*: Red-Teaming, Cognitive Bias & Regime-Shift Resilience | **Ch. 10** *(unchanged position)* | **Preserve ~95%.** Keep drift vs. regime shift, bias amplification, Bansal explanation over-reliance, Decision Noise hygiene, premortem, 15-Q Red-Team Checklist. |
| **Ch. 11** | The 90-Day Roadmap, Evaluation & Maintenance *(184 lines)* | **New Ch. 12** *(Part V — CORE)*: The 90-Day Capability Rollout, Evaluation & Living Governance | **Ch. 11** *(unchanged position + W5H1 pilot hook)* | **Preserve ~95%.** Keep STARS diagnosis, 90-day sequence, Day-60 scale/kill gate, Goodhart defenses, Balanced Outcome KPIs, Living Playbook; hook Days 1–30 directly to W5H1 Solution Brief. |
| **NEW** | *(Not yet in canonical chapters)* | **New Ch. 8** *(Part IV — CORE)*: Translating Advisory Needs into Solution Briefs *(The W5H1 Framework)* | *(Distributed across Ch. 3 / Ch. 11 + Playbook)* | **New CORE chapter** authored directly from `foundation/ai-idss-strategic-north-star.md` (§4), plus reusable W5H1 Solution Brief Worksheet & Pocket Card 5. |

---

## 5. CORE / ENABLER / HANDOVER Content Disposition

| Disposition Class | Specific Content Identified Across Current Repository | Action Under Recommended Architecture |
|---|---|---|
| **Remain CORE** *(Primary Executive Narrative)* | • Decision Framing Charter, AI-IDSS vs. Chatbot/BI/DSS taxonomy, Human-only authority (Ch. 1)<br>• 8 Claim Types, ICD 203, Evidence Boundary, VoI Decision-Flip, ACH, Admiralty grading, Knightian boundary (Ch. 2)<br>• Macro-Micro regimes, KLR, CRP/$\lambda$, Porter Five Forces, Scenarios, Causal Loops, PIRs (Ch. 5)<br>• Pre-Investment underwriting, DCF/$\text{RR}$, ILPA, Merton, Reference Class, Real Options, Winner's Curse, Adverse Selection (Ch. 6)<br>• Post-Investment telemetry, Value Bridge, Altman EMS, Correlation, Restructuring Triage, Exit Readiness (Ch. 7)<br>• Anti-Advocacy Decision Memos, Strategy Table, 3-Tier EWS, Flash Alerts (Ch. 8)<br>• HITL Gates, RACI, Override Protocol, Decision Records (Ch. 9)<br>• Red-Teaming, Premortems, Drift vs. Regime Shift, Bias & Noise Hygiene (Ch. 10)<br>• 90-Day Rollout, Goodhart Defenses, Outcome KPIs, Living Playbook (Ch. 11)<br>• **W5H1 Solution Translation & 3-Tier Requirements** *(New Ch. 8)* | Retain prominently in primary book chapters and Executive Pocket Playbook. |
| **Move / Frame as ENABLER** *(Conceptual Literacy for Solution Evaluation)* | • Conceptual 3-Layer Stack & 4-Function Separation (Retrieval / Deterministic Math / Synthesis / Action) (Ch. 3)<br>• Why LLMs must not do financial math; Prompt-Injection & Excessive-Agency risk awareness (Ch. 3)<br>• 10-Question Executive Vendor/IT Architecture Audit (Ch. 3)<br>• BCBS 239 data hygiene, 4 Signal-Distortion Traps, 4-Tier Confidentiality, Asia cross-border privacy, Zone A/B split, 8-Point Data Readiness Checklist (Ch. 4) | Position in **Part IV (New Ch. 9–10)** immediately after W5H1 (New Ch. 8), explicitly framed as executive evaluation enablers—not engineering instructions. |
| **Route to HANDOVER References** *(Preserve, Never Delete)* | • Task 10 & Task 11 Rev 2.0 (17 Clean Architecture domain objects, 9 ports, state machines, `CT/ST` tests)<br>• Phase 1 Pilot Operating Pack Rev 1.2 (11-entity Data Dictionary, YAML schema, `FX/NF` fixtures, `OD-01..07`)<br>• Technical Design Readiness Review & Phase 1 Pilot Definition / Acceptance Tests (`AT-01..08`)<br>• Operational Modelling Blueprint (`M1`–`M7`) & MVP Prioritization<br>• Deep software-engineering minutiae currently embedded in Ch. 3–4 (*BM25, semantic-cache ACL predicates, CDC/webhooks, ReBAC, Vec2Text embedding inversion, typed JSON state-machine schemas, W3C PROV-DM implementation primitives*) | Keep all v2.1 docs preserved and indexed in [`references/technical-reference-index.md`](../references/technical-reference-index.md). Replace deep engineering minutiae inside Ch. 3–4 with executive-level summaries linking out to the Handover Index. |
| **Consolidate or Trim From Primary Narrative** | • Repeated verbatim definitions of 3-Tier Gates, Zero-LLM-Arithmetic, and Decision Record blocks across multiple chapters (replace with crisp canonical cross-references)<br>• Unnecessary mathematical formalism detached from executive judgment (e.g., conflating ICD 203 verbal bands with Brier midpoints; full-Kelly / Black-Litterman optimization detail beyond executive risk-budget intuition) | Streamline during targeted P2/P3 editorial pass without losing valid conceptual boundaries or verified citations. |

---

## 6. W5H1 Placement & Reusable Worksheet Requirement

### 6.1 Where W5H1 Fits in the Learning Journey
- **Under Option A (Recommended):** W5H1 sits at **Chapter 8 (Opening Chapter of Part IV: Translating Advisory Needs into Solutions)**. By the end of Part III (Ch. 7), the reader has mastered *what* intelligence, underwriting, portfolio, memo, and red-team capabilities they need. Chapter 8 immediately teaches them *how* to translate any of those needs into a technology-neutral **W5H1 Solution Brief**, followed by Chapters 9–10 (ENABLER) showing how to evaluate the technical and data proposals IT or vendors bring back.
- **Under Option B:** W5H1 would be split between a new subsection in Ch. 3 (before the reader has studied investment/advisory workflows in Ch. 5–8) and a pilot-scoping reference in Ch. 11—weakening its pedagogical flow.

### 6.2 Required Reusable W5H1 Solution Brief Worksheet
Regardless of whether Option A or Option B is chosen, the handbook must include a **practical, copy-paste W5H1 Solution Brief Worksheet** (published both in the W5H1 chapter/section and as **Executive Pocket Playbook Card 5** + `templates/w5h1-solution-brief.md`) structured around:

| Section | Mandatory Prompts for Director / Advisor | Strict Boundary Rule |
|---|---|---|
| **1. WHAT** | What decision or intelligence capability is required? What exact outputs are needed? What is explicitly *out of scope* (and remains human-only)? | State capability & outputs—**no** software architecture, LLMs, or databases. |
| **2. WHY** | What strategic or risk problem is solved? What is the cost of inaction? What measurable *decision-outcome* KPIs define success? | Outcome metrics only—**no** vanity usage counts or vendor ROI hype. |
| **3. WHO** | Who are the primary users, supporting reviewers (Risk/Legal/Analysts), and single named Accountable (`A`) owner? Who is excluded from access? | Role & accountability boundaries—**no** IAM/RBAC infrastructure syntax. |
| **4. WHERE** | Which investment workflow stage(s), geographies, confidentiality tiers (Tier 1–4), and NDA/cross-border boundaries apply? | Business & regulatory scope—**no** cloud regions or VPC topology. |
| **5. WHEN** | What cadence (scheduled pull vs. event-driven push), freshness requirements (normal vs. stress), response windows, and rollout phases (replay → shadow → live) apply? | Decision timeliness—**no** scheduler or latency engineering specs. |
| **6. HOW** | What behavior guardrails must the solution obey (citations, `Fact/Assumption/Unknown` tags, deterministic math, staleness flags, alert-fatigue limits, HITL gates), and what **business acceptance tests** prove it works? | Observable behavior & acceptance criteria—**no** API payloads, schemas, or code. |

**Mandatory Three-Tier Requirement Separation (Built Into the Worksheet Header):**
1. **Business / Decision Requirements** *(Owned by Investment Director & Strategy Advisor)* — *Why* it matters, *which* decision changes, risk appetite, and `A` ownership.
2. **Functional Solution Requirements** *(Co-authored via W5H1 Solution Brief)* — *What* the solution must do, *how* it behaves, guardrails, and acceptance criteria.
3. **Technical Implementation Specifications** *(Owned by IT Department, Vendors & AI Providers)* — *How* software, data stores, APIs, and security controls are engineered (linked to `references/technical-reference-index.md` when applicable).

---

## 7. Migration Effort & Risk Analysis

### Estimated Editorial Effort

| Effort Dimension | Option A (12-Chapter Executive-First) | Option B (Retain 11 Chapters) |
|---|---|---|
| **New Content Authoring** | 1 new CORE chapter (Ch. 8 W5H1, ~170–200 lines) + Pocket Card 5 + `templates/w5h1-solution-brief.md` | 1 W5H1 subsection in Ch. 3 or Ch. 11 (~60–80 lines) + Pocket Card 5 + template |
| **Chapter Rebalancing** | Light surgical framing pass on Ch. 1–2 & de-jargoning pass on Ch. 3–4 (new Ch. 9–10); ~85–90% of existing text preserved verbatim | Light de-jargoning pass on Ch. 3–4; existing Part II order unchanged |
| **Cross-Reference & File Migration** | Re-index 9 chapter directories (`chapters/` + `docs/chapters/`), update **~555 cross-reference occurrences** across chapters, briefs, playbook, foundation, `research/evidence/`, and `docs/.vitepress/config.mts` | Minimal (~15–25 cross-reference updates for W5H1 links) |
| **QA & Build Verification** | Full cross-chapter link audit, canonical ownership check, mirror sync, `npm run docs:build` | Targeted link audit, mirror sync, `npm run docs:build` |
| **Overall Effort Level** | **Medium (Structured, Bounded 2-Task Execution)** | **Low (Single-Task Patch)** |

### Key Migration Risks & Mitigations (Option A)

| Risk | Severity | Likelihood | Mitigation |
|---|---|---|---|
| **R1 — Broken Cross-References & Evidence ID Drift** (`555` occurrences across chapters, playbook, and `research/evidence/`) | **High** | Medium | Keep `research/evidence/` filenames stable or map explicitly in one atomic migration table; run automated regex link verification + `npm run docs:build` (which fails on any dead internal link). |
| **R2 — Broken External Bookmarks / VitePress URLs** (`/chapters/chapter-05/` moving to `/chapters/chapter-03/`) | **Medium** | High | Document the old→new mapping table explicitly in `ADR 0004` and the Release Record; repository is still in active pre-publication refinement where editorial clarity outweighs legacy URL permanence. |
| **R3 — Accidental Loss of Verified Citations or Valuable Text During De-Jargoning** | **High** | Low | Enforce strict "preserve-first" migration: move chapters via Git rename (`git mv`) before making any surgical edits so diffs remain cleanly auditable line-by-line. |
| **R4 — Scope Creep Into Software Engineering or Rewriting Strong Chapters** | **Medium** | Low | Lock explicit per-chapter edit budgets in `ADR 0004` (only Ch. 8 new; light surgical edits to Ch. 1–2, 9–10; zero substantive rewrites to core finance/advisory chapters). |

---

## 8. Recommended Option & Rationale

### Recommendation: **Option A — Executive-First 12-Chapter Architecture**

**Why Option A Is the Superior Strategic Choice:**
1. **Structural Integrity Matches Book Identity:** A book titled *AI-IDSS Strategy & Intelligence Advisor for the Investment Director* should not ask an Investment Director to read two technical-stack chapters (`Ch. 3–4`) before reading how macroeconomics, underwriting, portfolio management, and decision memos work.
2. **W5H1 Deserves a Canonical Home:** Translating executive intelligence needs into technology-neutral Solution Briefs is the central mechanism that keeps this book out of software engineering while remaining immediately actionable with IT and vendors. Burying W5H1 inside an existing chapter weakens the handbook's most distinctive contribution.
3. **One-Time Bounded Migration Cost vs. Permanent Structural Payoff:** Updating ~555 references across a clean Markdown/VitePress repository is a straightforward, verifiable, automated-checkable editorial task—whereas keeping a technical-first chapter order creates permanent reader friction for every future edition.
4. **High Content Preservation:** ~85–90% of Release v2.0's verified chapters, citations, and Playbook cards transfer directly with zero loss of intellectual rigor.

*When Option B Would Be Preferred:* Choose Option B **only** if preserving existing Release v2.0 chapter URLs (`/chapters/chapter-03/` through `/chapters/chapter-11/`) is an absolute hard constraint (e.g., if external training curricula or print materials already lock those exact chapter numbers).

---

## 9. Explicit Author Decision Checklist *(Required Before Any Migration)*

No structural changes will begin until the author confirms the following decisions:

- [ ] **Decision 1 — Target Architecture:** Approve **Option A (Executive-First 12-Chapter Architecture)** *(Recommended)* OR **Option B (Retain 11 Chapters with In-Place W5H1)**?
- [ ] **Decision 2 — Authorize ADR 0004:** Authorize creating `decisions/0004-executive-first-book-architecture.md` to formally record the chosen architecture and chapter ownership map?
- [ ] **Decision 3 — W5H1 Worksheet & Pocket Card 5:** Approve adding a reusable **W5H1 Solution Brief Worksheet** (`templates/w5h1-solution-brief.md`) and **Executive Pocket Playbook Card 5**?
- [ ] **Decision 4 — Evidence File Naming (If Option A Chosen):** Keep `research/evidence/chapter-01..11-evidence.md` filenames stable (with an explicit mapping note) to minimize churn, OR rename evidence files to match the new 12-chapter numbering? *(Recommended: rename cleanly alongside chapters with updated `E-CHxx` mapping so there is zero confusion for future contributors.)*
- [ ] **Decision 5 — De-Jargoning Boundary on Ch. 3–4 (New Ch. 9–10):** Approve trimming low-level engineering minutiae (BM25, CDC/webhooks, Vec2Text, JSON orchestrator details) out of the executive narrative while preserving them via explicit links to `references/technical-reference-index.md`?

---

## 10. Proposed Next Task After Author Approval (Task 15)

**If Author Approves Option A (Recommended):**
- **Task 15 — ADR 0004 & Structural Migration Foundation:**
  1. Author `decisions/0004-executive-first-book-architecture.md` recording Decisions 1–5.
  2. Update `foundation/architecture.md` and `foundation/book-foundation.md` with the approved 12-chapter map and W5H1 canonical ownership.
  3. Execute clean `git mv` chapter re-sequencing (preserving Git history and zero content loss), update all ~555 cross-references and `docs/` mirrors, and verify `npm run docs:build` = 0 errors—*before* drafting the new W5H1 chapter and Pocket Card 5 in Task 16.

**If Author Approves Option B:**
- **Task 15 — ADR 0004 (11-Chapter Retention) & W5H1 Integration:**
  1. Author `decisions/0004-w5h1-integration-11-chapter-retention.md`.
  2. Integrate W5H1 Solution Translation into the agreed chapter(s), add the reusable W5H1 worksheet + Pocket Card 5, execute minor P3 hygiene fixes, and verify `npm run docs:build`.

---

## 11. Validation Results, Baseline SHA & Limitations

- **Audited Baseline Commit SHA:** `f25c6958a77a3a67968047354ea22b4229e3fe75` (`main`).
- **Constraints Verified:**
  - All 11 existing chapters (`chapters/chapter-01..11/`) accounted for in §4 with zero silent deletions.
  - Zero canonical chapters modified or reordered; zero ADR 0004 created; zero Task 10/11 files modified or deleted.
  - Zero software code, vendor/LLM/stack selections, or unapproved release claims introduced.
  - Factual repository metrics (`1,952` chapter lines, `555` chapter cross-references) separated explicitly from editorial judgments.
- **Limitations:** Effort estimates are editorial/structural assessments based on current repository file counts and cross-reference scans; exact time to author the new W5H1 chapter depends on the number of worked examples the author requests during Task 15/16.
