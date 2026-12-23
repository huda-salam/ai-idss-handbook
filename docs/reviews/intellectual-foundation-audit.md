# Intellectual Foundation Audit — AI-IDSS Handbook (Phase 1)

- **Audit Scope:** `foundation/`, `decisions/`, `core/`, `chapters/chapter-01..11/index.md`, `research/evidence/`, and `playbook/` (Baseline v1.0 / v1.1)
- **Date:** 2026-12-23
- **Identity Anchor:** *AI-IDSS Strategy & Intelligence Advisor for the Investment Director* (Asia Regional & International investment context)
- **Gate Status:** Phases 1–4 Audit & Proposal ONLY (no canonical chapter or foundation edits executed prior to author approval)

---

## Executive Summary

The AI-IDSS Handbook (v1.0/v1.1) already possesses an unusually coherent operational spine: a clear non-negotiable executive identity, a well-bounded 3-layer technical stack, deterministic Layer 2 financial mechanics, Asia-specific regulatory synthesis, and a high-utility Executive Pocket Playbook. However, auditing the corpus from the standpoint of **Decision Science, Epistemology, Quantitative Reasoning under Uncertainty, and Institutional Investment Theory** reveals five structural intellectual gaps that limit the handbook's ceiling as a flagship reference for an Investment Director:

1. **Epistemic Granularity Stops Short of Quantitative Reasoning Objects (`Critical`):** The Book OS 8-type model (`Fact`, `Assumption`, `Evidence`, `Inference`, `Interpretation`, `Judgment`, `Recommendation`, `Unknown`) is well enforced, yet the handbook lacks explicit separation and operational mechanics for **Estimates**, **Hypotheses**, **Probabilities**, **Scenarios**, and **Decisions**—leaving probabilistic reasoning largely verbal (ICD 203 bands) rather than mathematically disciplined.
2. **Complete Absence of Value of Information (VoI) and Bayesian Updating (`Critical`):** Across all 11 chapters, 12 evidence files, and 4 playbook cards, **Bayesian updating** and **Value of Information (VoI / EVPI / EVSI)** register **zero occurrences**. As a result, the AI-IDSS flags `Unknown` items and tells the advisor *"how it could be known,"* but never helps the Investment Director decide **whether paying time, deal-speed, or diligence cost to resolve an unknown is actually worth it**.
3. **Static Point-Shock Sensitivity Instead of Structured Global Sensitivity & Causal Modeling (`High`):** Chapters 5–7 run deterministic two-variable shocks (e.g., FX + rate), but lack structured **Tornado / One-at-a-Time vs. Global Sensitivity Analysis**, **causal vs. correlational distinction** (directed causal mechanisms vs. statistical proxies), and **Knightian risk vs. deep uncertainty** boundaries.
4. **Thin Decision-Theoretic & Portfolio-Level Foundations (`High`):** While Chapter 8 adopts Howard/Spetzler's *Decision Quality* and Chapter 7 cites Longin & Solnik (2001) on bear-market correlation, the handbook omits foundational decision-science mechanics (**multi-attribute trade-offs / MCDA**, **expected value vs. tail-risk utility**, **real options / staged irreversibility**, and **reference class forecasting / base-rate discipline**).
5. **Residual Structural & Cross-Reference Drift Post-ADR 0002 (`Medium`):** Several pre-ADR-0002 chapter references and mismatched evidence IDs remain across Chapters 1, 2, 5, 6, and `foundation/book-intake.md`, alongside secondary/commercial URLs in evidence logs (detailed in `reviews/evidence-and-reference-audit.md`).

---

## 1. Existing Strengths (Verified in Current Repository)

Before proposing any strengthening, every core strength of the current v1.0/v1.1 handbook must be explicitly preserved:

| Strength Area | Exact Repository Evidence | Why It Must Be Preserved |
|---|---|---|
| **Non-Negotiable Executive Mandate** | `foundation/book-intake.md` (§1–5), `foundation/book-foundation.md` (§1–2), `chapters/chapter-01/index.md` (§1, §4, §6) | Explicitly scopes AI-IDSS to medium-to-long-horizon, semi-structured regional capital decisions—rejecting generic chatbot framing, HFT overreach, and enterprise IT drift. |
| **Epistemic Hygiene & Fluency Defense** | `core/epistemic-model.md`, `chapters/chapter-02/index.md` (§1–5), `playbook/anti-hallucination-prompt-cheatsheet.md` | Anchors *Mechanism Before Judgment*, separates ICD 203 Likelihood from Analytic Confidence, bans uncalibrated LLM confidence scores, and institutionalizes `Unknown` as a valid decision state. |
| **Clean 3-Layer Stack & Zero-LLM-Arithmetic Rule** | `chapters/chapter-03/index.md` (§1–4), `chapters/chapter-04/index.md` (§1–5), `playbook/index.md` | Enforces separation of Layer 1 (Data/ACLs), Layer 2 (Deterministic Math + Grounded RAG), and Layer 3 (Advisory/HITL), grounded in Gao et al. (2023), Barnett et al. (2024), BCBS 239, and OWASP LLM Top 10 v2025. |
| **Evergreen Macro-Micro & Core Investment Spine** | `decisions/0002-core-business-and-macro-micro-expansion.md`, `chapters/chapter-05/index.md` to `chapter-07/index.md` | Integrates KLR (1998) signals approach, Damodaran CRP / company-specific $\lambda$ and $\text{RR} = g / \text{ROIC}$, Porter (2008) Five Forces, ILPA 3.0 return triangulation, Kaplan & Strömberg (2009), Altman EM Z''-Score, and Longin & Solnik (2001). |
| **Executive Operations, HITL & Resilience Architecture** | `chapters/chapter-08/index.md` to `chapter-11/index.md`, `playbook/ic-question-bank.md`, `playbook/one-page-executive-brief.md` | Combines Spetzler Decision Quality, Breznitz/Bliss cry-wolf alarm reliability, Parasuraman et al. (2000) 4-stage automation, Green (2022) rubber-stamp critique, SR 11-7 Effective Challenge, Klein (2007) premortem, Gama et al. (2014) / Hamilton (1989), Goodhart/Thomas & Uminsky (2020), and Watkins (2003). |
| **Asia-Grounded Regulatory Convergence** | `research/evidence/regulatory-and-standards-landscape.md`, `chapters/chapter-01/index.md` (§5), `chapters/chapter-04/index.md` (§4) | Synthesizes ISO/IEC 42001, NIST AI RMF 1.0/600-1, EU AI Act, ASEAN, Indonesia OJK/UU PDP, Singapore MAS FEAT, Hong Kong HKMA ART, Japan METI/FSA, South Korea AI Basic Act, and China CAC into one interoperable governance core. |

---

## 2. Weaknesses and Omissions

### 2.1 Epistemic Granularity Audit (8 Canonical Types vs. 10 Decision-Grade Knowledge States)

The prompt asks whether the handbook cleanly separates ten epistemic objects: *Facts, Evidence, Assumptions, Estimates, Hypotheses, Probabilities, Scenarios, Interpretations, Recommendations,* and *Decisions*. Auditing `core/epistemic-model.md`, `chapters/chapter-02/index.md` (§2), `chapters/chapter-08/index.md` (§3), and `chapters/chapter-09/index.md` (§5) yields the following exact gap map:

| Epistemic Object | Current Status in Handbook | Exact Repo Coverage | Identified Intellectual Weakness / Omission |
|---|---|---|---|
| **1. Facts** | **Strong** | `core/epistemic-model.md`; `chapters/chapter-02/index.md` (§2) | Well defined as primary-source verified claims. |
| **2. Evidence** | **Strong** | `core/evidence.md`; `chapters/chapter-02/index.md` (§4) | Clear 5-point Evidence Boundary Audit, though lacks explicit *diagnosticity* weighting (likelihood ratio of evidence across competing hypotheses). |
| **3. Assumptions** | **Strong** | `chapters/chapter-02/index.md` (§2, §7); `chapters/chapter-08/index.md` (§3.1) | Named clearly via ICD 203 linchpin rule, but lacks formal sensitivity ranking to prove *which* assumptions actually move the decision. |
| **4. Estimates** | **Implicit / Conflated** | `chapters/chapter-02/index.md` (§3, "banded ranges"); `chapters/chapter-06/index.md` (§4) | **Not separated from Assumptions or Inferences.** No formal distinction between a *point estimate*, an *interval/confidence bound*, and a *base-rate reference-class estimate* (Kahneman & Lovallo, 1993). |
| **5. Hypotheses** | **Weak / Surface** | `chapters/chapter-02/index.md` (§7, 1 bullet: "Force One Competing Hypothesis") | Mentioned once in Ch. 2 Action Protocol, with **no structured methodology** (e.g., Heuer's 1999 *Analysis of Competing Hypotheses [ACH]* matrix testing disconfirming evidence). |
| **6. Probabilities** | **Partial (Verbal Only)** | `chapters/chapter-02/index.md` (§3, ICD 203 7-step ladder) | Separates Likelihood from Analytic Confidence well, but **omits Bayesian updating**, **prior vs. posterior discipline**, **base-rate anchoring**, and **proper scoring rules** (Brier, 1950) to audit calibration in Decision Records. |
| **7. Scenarios** | **Partial (Deterministic Shocks)** | `chapters/chapter-03/index.md` (§3); `chapters/chapter-05/index.md` (§7); `chapters/chapter-06/index.md` (§4.4) | Uses discrete stress cases (*Base / Downside / Macro Shock*) well, but lacks **scenario construction discipline** (Schoemaker, 1995), **probability-weighted expected value vs. scenario coherence**, and **second-order feedback loops** (Sterman, 2000). |
| **8. Interpretations** | **Strong** | `core/epistemic-model.md`; `chapters/chapter-02/index.md` (§2) | Cleanly distinguished from Evidence and Facts. |
| **9. Recommendations** | **Strong** | `core/epistemic-model.md`; `chapters/chapter-08/index.md` (§3.1) | Clearly separated from Facts and bound to options, trade-offs, and kill triggers. |
| **10. Decisions** | **Strong (Governance) / Weak (Formal Choice Theory)** | `chapters/chapter-09/index.md` (§4–5) | Governance authority (`A` owner, HITL gate, Decision Record) is strong, yet lacks explicit treatment of **reversible vs. irreversible real-option value** (Dixit & Pindyck, 1994) and **multi-attribute utility trade-offs** (Keeney & Raiffa, 1976). |

### 2.2 Six-Question Executive Epistemic Stress-Test

Testing whether the handbook's AI-IDSS clearly answers the six core questions an Investment Director needs before committing capital:

1. **What is known?** — **Covered** (Ch. 2 *What We Know*, Ch. 4 lineage & timestamps, Playbook Card 2).
2. **What is unknown?** — **Covered** (Ch. 2 `Unknown` state + *"how it could be known"*).
3. **What is assumed?** — **Covered** (Ch. 2 linchpin assumption, Ch. 8 Memo §4).
4. **What would invalidate the thesis?** — **Covered** (Ch. 7 thesis drift, Ch. 8 *"What Would Change Our Mind"* kill triggers, Playbook Card 2).
5. **What are the confidence bounds?** — **Partially Covered** (Ch. 2 qualitative ICD 203 High/Moderate/Low confidence + banded likelihood; **missing** quantitative epistemic vs. aleatory uncertainty split, Knightian radical uncertainty boundary, and calibration tracking via Brier scores over time).
6. **What is the Value of Information (VoI) — which additional data would materially change the recommendation?** — **Completely Missing (`0 hits` across the entire repository).** This is a major practical omission: in live Asian auctions and credit committees, diligence time and cost are strictly scarce. Without VoI (`EVPI` / `EVSI` logic from Howard, 1966; Raiffa & Schlaifer, 1961), an AI-IDSS generates long lists of `Unknown` items without distinguishing **decision-relevant unknowns** (which could flip *Invest* to *Pass/Re-Price*) from **decision-irrelevant unknowns** (which consume 3 weeks of diligence without changing the optimal choice).

### 2.3 Missing Quantitative Reasoning Bridges (Without False Precision)

- **Bayesian Updating (`0 hits`):** Chapters 5–8 and 10 describe monitoring signals and revising views, yet never formalize how an advisor updates a prior investment thesis when new corroborating or disconfirming evidence arrives. Without lightweight Bayesian discipline (prior base rate → likelihood ratio of diagnostic evidence → posterior belief), teams either under-react (conservatism / status-quo bias) or over-react (availability bias / base-rate neglect) to noisy regional headlines.
- **Structured Sensitivity Analysis (`Weak`):** Chapters 5–6 use ad-hoc two-factor stress grids (e.g., `+15% FX / +200 bps rate`), but never introduce **Tornado Sensitivity Ranking** (identifying which 2–3 input assumptions drive 80% of NPV/DSCR variance) or **Global Sensitivity / Interaction Effects** (Borgonovo & Plischke, 2016) to avoid missing non-linear joint failure modes.
- **Causal vs. Correlational Clarity (`Surface`):** Chapter 2 (§4, point 4) asks *"Does the source establish a causal mechanism, or merely a historical correlation?"*—an excellent prompt—but the handbook provides no causal reasoning tool (such as simple causal loop / directed acyclic graphs per Pearl, 2009) to test confounding variables, reverse causality, or transmission lags in Asian macro-micro theses.
- **Noise vs. Bias (`Omitted`):** Chapter 10 treats cognitive bias (systematic directional error per Tversky & Kahneman, 1974), but omits **decision noise**—unwanted variability across Investment Committee reviewers or across time on identical deals (Kahneman, Sibony & Sunstein, 2021)—which is equally destructive to institutional capital allocation.

---

## 3. Evidence from the Current Repository

Exact factual evidence verified across the workspace:

- **Zero-Occurrence Keyword Audit (`chapters/chapter-01..11/index.md`, `research/evidence/*.md`, `playbook/*.md`, `foundation/*.md`):**
  - `Bayes` / `Bayesian`: **0 hits**
  - `Value of Information` / `EVPI` / `EVSI`: **0 hits**
  - `Prospect Theory`: **0 hits**
  - `Brier` / `Superforecasting` / `Tetlock`: **0 hits**
  - `System Dynamics` / `Sterman` / `Meadows` / `Forrester`: **0 hits**
  - `Game Theory` / `Nash` / `winner's curse`: **0 hits**
  - `Operations Research` / `Markowitz` / `Black-Litterman` / `Kelly`: **0 hits**
  - `Real Options` / `Monte Carlo`: **0 hits**
  - `Pearl` / `DAG` / `ontology` / `knowledge graph`: **0 hits**
- **Epistemic Model Scope (`core/epistemic-model.md`, lines 1–24; `chapters/chapter-02/index.md`, lines 37–57):** Explicitly defines 8 types (`Fact`, `Assumption`, `Evidence`, `Inference`, `Interpretation`, `Judgment`, `Recommendation`, `Unknown`), compressing them into 3 boardroom lines (*What We Know / What We Infer / What Remains Unknown*), without defining *Estimate*, *Hypothesis*, *Probability*, or *Scenario* as distinct analytical objects or linking `Unknown` to a VoI triage test.
- **Unresolved Pre-ADR-0002 Structural Drift:**
  - `chapters/chapter-01/index.md` (lines 68 & 70) still points Option Framing to `Chapters 2 & 5` (should be `Chapters 2 & 8`) and Decision Records to `Chapters 6 & 8` (should be `Chapters 9 & 11`).
  - `foundation/book-intake.md` (line 102) still references `Chapter 8 baseline metrics` (now Chapter 11).
  - `research/evidence/chapter-02-evidence.md` (line 25) still references `(Chapter 8)` instead of `(Chapter 11)`.
  - `research/evidence/regulatory-and-standards-landscape.md` (line 38) still points to `Chapters 4 and 6` instead of `Chapters 4 and 9`.
  - `chapters/chapter-06/index.md` (line 70) and `research/evidence/chapter-05-evidence.md` (line 56) mis-cite Gao et al. (2023) PAL as `E-CH03-03` instead of `E-CH3-02`.

---

## 4. Proposed Improvements

All improvements preserve the 8 canonical Book OS epistemic types as the **Executive Core** while adding a disciplined **Analytical Reasoning Layer** underneath—avoiding academic bloat or false precision:

| # | Proposed Improvement | Target Location(s) | Guardrail Against False Precision | Priority |
|---|---|---|---|---|
| **IF-1** | **Extend Epistemic Taxonomy with an Analytical Sub-Layer:** Keep the 8 core claim types for boardroom prose, and add a structured cross-walk defining *Estimate* (range + reference class), *Hypothesis* (falsifiable competing claim), *Probability* (prior/posterior band), *Scenario* (internally consistent state-of-the-world), and *Decision* (irreversible/staged commitment). | Ch. 2 (§2–3), `foundation/architecture.md` | Preserve the 3-line Executive Block (*Know / Infer / Unknown*) in Ch. 8 & Pocket Card 2 so memos remain <= 450 words. | **Critical** |
| **IF-2** | **Introduce Value of Information (VoI) Triage for `Unknown`s:** Operationalize Howard (1966) / Raiffa & Schlaifer (1961) into a practical 3-step *Decision-Relevance Test* (1. Could resolving this unknown flip the chosen option? 2. Is expected loss avoided > diligence cost + auction-delay cost? 3. Can we buy a partial signal or stage capital via a real option instead?). | Ch. 2 (§2 & §7), Ch. 6 (§3 & §8), Ch. 8 (§3.1) | Use qualitative/order-of-magnitude *Decision-Flip VoI* first; compute formal EVPI/EVSI in Layer 2 only for Tier 3 structured choices with quantified payoffs. | **Critical** |
| **IF-3** | **Add Disciplined Bayesian Updating & Reference-Class Priors:** Require advisors to anchor initial deal/macro estimates in an external base rate (*Outside View*, Kahneman & Lovallo, 1993; Flyvbjerg, 2006) and update explicitly via likelihood-ratio diagnosticity (Heuer, 1999 ACH + Tetlock/Mellers, 2015) whenever new evidence arrives—logging Brier-score calibration checks in Ch. 9/11 Decision Records. | Ch. 2 (§3), Ch. 5 (§3), Ch. 9 (§5), Ch. 11 (§3) | Enforce **banded probabilities** (ICD 203 ranges) and explicitly distinguish *Knightian Risk* (quantifiable odds) from *Knightian Uncertainty* (non-quantifiable structural shocks, Knight 1921). | **Critical** |
| **IF-4** | **Upgrade Deterministic Stress Testing to Tornado + Interaction Sensitivity & Causal Checks:** Add a mandatory *Tornado Value-Driver Ranking* before multi-factor scenario grids (Borgonovo & Plischke, 2016) and a lightweight *Causal Mechanism Check* (distinguishing confounders vs. mediators per Pearl, 2009) in Macro-Micro and Underwriting analysis. | Ch. 3 (§3), Ch. 5 (§6), Ch. 6 (§4) | Keep all computations deterministic in Layer 2; ban black-box Monte Carlo outputs whose joint correlation assumptions are unverified. | **High** |
| **IF-5** | **Add Decision Noise Hygiene Alongside Cognitive Bias:** Pair Tversky & Kahneman's (1974) bias defenses with Kahneman, Sibony & Sunstein's (2021) *Decision Hygiene* (independent scoring before group discussion, structured evaluation criteria, separating signal aggregation from final judgment). | Ch. 9 (§3), Ch. 10 (§4 & §8) | Keep protocols lightweight (10–15 minutes pre-IC) so committee speed is preserved. | **High** |
| **IF-6** | **Remediate Post-ADR-0002 Cross-Reference & Evidence ID Drift:** Standardize evidence IDs (`E-CH01-01`..`E-CH11-04`), repair stale chapter references in Ch. 1, Ch. 2 evidence, `book-intake.md`, and `regulatory-and-standards-landscape.md`, and fix misattributed citations. | Ch. 1, Ch. 6, `foundation/`, `research/evidence/` | Execute systematically during Phase 5–6 execution after author sign-off. | **Medium** |

---

## 5. Expected Impact on the Investment Director's Decisions

- **Faster, Sharper Diligence Allocation (via VoI):** Instead of drowning the Investment Director in 20 undifferentiated `Unknown` caveats or stalling competitive Asian deals to investigate minor footnotes, the advisor ranks unknowns by *decision-flip impact*—spending diligence budget strictly where information can change pricing, structure, or the Invest/Pass vote.
- **Elimination of Story-Driven Overconfidence (via Bayesian Priors & Base Rates):** Anchoring every regional thesis in an external reference class before adjusting for company-specific evidence cuts "inside-view" optimism on capex timelines, exit multiples, and regulatory approvals.
- **Cleaner Uncertainty Communication Without False Precision:** Separating *Knightian risk* (banded probabilities + Brier calibration) from *Knightian deep uncertainty* (survivability stress tests + real-option staging) equips the Investment Director to size tranches and covenants rationally rather than trusting brittle point forecasts.
- **Higher Consistency Across Deals & Committees (via Noise Hygiene):** Structured multi-attribute evaluation and blind pre-IC scoring ensure two comparable deals in Jakarta and Ho Chi Minh City are judged by the same institutional risk yardstick rather than meeting-room mood or anchor bias.

---

## 6. Priority Summary

| Finding ID | Theme | Priority |
|---|---|---|
| **IF-1** | Analytical Epistemic Sub-Layer (Estimate, Hypothesis, Probability, Scenario, Decision) | **Critical** |
| **IF-2** | Value of Information (VoI / Decision-Flip Triage) for `Unknown`s | **Critical** |
| **IF-3** | Bayesian Updating, Base-Rate Priors & Calibration Scoring (Knightian Boundary) | **Critical** |
| **IF-4** | Tornado / Global Sensitivity Analysis & Causal Mechanism Checks | **High** |
| **IF-5** | Decision Noise Hygiene (complementing Cognitive Bias) | **High** |
| **IF-6** | Post-ADR-0002 Cross-Reference & Evidence ID Standardization | **Medium** |
