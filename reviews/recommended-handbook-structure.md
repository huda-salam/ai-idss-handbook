# Recommended Handbook Structure — v2.0 Blueprint Proposal (Phase 4)

- **Scope:** Structural recommendation for upgrading the AI-IDSS Handbook from **v1.0/v1.1** to **v2.0** (draft candidate for **ADR 0003**, pending explicit author approval)
- **Date:** 2026-12-23
- **Identity Preserved:** *AI-IDSS Strategy & Intelligence Advisor for the Investment Director* (Asia Regional & International investment context)
- **Hard Stop Notice:** No files in `foundation/`, `chapters/chapter-*/brief.md`, or `chapters/chapter-*/index.md` have been modified. Execution of Phases 5–7 awaits author decision between **Option A (Recommended)** and **Option B (Alternative)**.

---

## Executive Summary

After auditing the intellectual foundations, ten academic disciplines, the 15-step advisory workflow, the 3-layer technical architecture, and all 12 evidence logs, we evaluated two structural paths for v2.0:

- **Option A (Recommended) — Strengthen In-Place Within the Canonical 11-Chapter / 5-Part Architecture (`ADR 0002` Preserved) + Playbook Card 4:** Retains all 11 chapters and 5 parts with **zero URL breakage and zero renumbering churn**, deepening each chapter with targeted, high-leverage academic modules, upgrading the Ch. 1 Decision Lifecycle to a 6-stage loop (adding *Stage 0: Strategic Framing & Objectives*), adding a lightweight **Pocket Card 4 (VoI, Bayesian Update & Decision Framing Card)** in `playbook/`, and updating `foundation/book-foundation.md` and `foundation/architecture.md` cleanly.
- **Option B (Alternative) — Expand to 12 Chapters / 5 Parts:** Inserts a brand-new standalone chapter (*New Ch. 3: Decision Science, Probabilistic Reasoning & Strategic Intelligence Framing*) inside Part I, renumbering current Chapters 3–11 to Chapters 4–12.

**Recommendation:** Adopt **Option A**. The handbook already underwent a major structural expansion in `ADR 0002` (8 → 11 chapters). Adding a 12th chapter creates cross-reference churn across 9 downstream chapters and separates Decision Science from the very chapters where the Investment Director applies it (Ch. 2 Epistemology, Ch. 5–7 Investment Core, Ch. 8 Decision Memos, Ch. 10 Red-Teaming). Deepening the existing 11 chapters keeps the handbook crisp, executive-scannable, and maximally faithful to Book OS's *"one concept, one canonical home"* rule.

---

## 1. Existing Strengths (Why the 5-Part / 11-Chapter Spine Should Stay)

- **Proven Causal Flow (`decisions/0002-core-business-and-macro-micro-expansion.md`):** Part I (*How to Frame & Reason*) → Part II (*How the Stack & Data Work*) → Part III (*What Macro-Micro & Investment Reality the Stack Models*) → Part IV (*How Outputs Are Packaged & Governed*) → Part V (*How the System Is Stress-Tested & Launched*).
- **Stable Canonical Links & Pocket Playbook Integration (`docs/.vitepress/config.mts`, `playbook/index.md`):** All 11 chapter URLs, 11 evidence logs, 11 QA reviews, and 3 Pocket Cards already cross-link cleanly across the VitePress build.

---

## 2. Structural Comparison: Option A vs. Option B

| Criterion | Option A: Strengthened 11-Chapter / 5-Part Architecture *(Recommended)* | Option B: Expanded 12-Chapter / 5-Part Architecture *(Alternative)* |
|---|---|---|
| **URL & Cross-Reference Stability** | **100% preserved** (zero chapter renumbering; zero broken bookmarks/links) | Requires renumbering Ch. 3–11 → Ch. 4–12 across 30+ files and all Playbook cards |
| **Executive Scannability** | High — concepts sit directly where the Investment Director executes them (e.g., VoI next to `Unknown` in Ch. 2; Winner's Curse & Real Options inside Ch. 6 Underwriting) | Risk of creating an abstract "academic theory chapter" detached from deal and portfolio execution |
| **Coverage of All 10 Disciplines & 15 Workflow Steps** | **100% complete** via surgical subsections and canonical ownership updates | **100% complete** (more space for pure Decision Theory, slightly more textbook feel) |
| **Maintenance & Red-Team Complexity** | Low-Medium — clean incremental diff per chapter | High — full repo re-indexing and re-QA across all 12 chapters |

---

## 3. Chapter-by-Chapter v2.0 Upgrade Blueprint (Option A — Recommended)

| Part & Chapter | Current Canonical Ownership (v1.1) | Targeted v2.0 Academic & Workflow Upgrades | Priority |
|---|---|---|---|
| **Part I — Mandate, Framing & Reasoning Discipline** | | | |
| **Ch. 1:** The Advisor Mandate & Investment Decision Architecture | Advisor Mandate, AI-IDSS Taxonomy, 5-Stage Lifecycle | • Upgrade Lifecycle to **6 Stages** by inserting **Stage 0: Strategic Framing, Objective Hierarchy & Hard/Soft Constraints** (Steps 1–2)<br>• Add **1-Page Decision Framing Charter** protocol<br>• Cite Dietvorst et al. (2015) for Algorithm Aversion & fix stale Ch. 5/6/8 pointers (`REF-07`) | **High** |
| **Ch. 2:** Epistemic Discipline, Probabilistic Reasoning & Evidence Boundaries | 8 Claim Types, ICD 203 Likelihood/Confidence, 5-Point Evidence Audit | • Add **Analytical Sub-Layer Cross-Walk** (*Estimate, Hypothesis, Probability, Scenario, Decision*) (`IF-1`)<br>• Add **Value of Information (VoI) 3-Question Decision-Flip Triage** for `Unknown`s (Howard 1966; Raiffa & Schlaifer 1961) (`IF-2`)<br>• Add **Disciplined Bayesian Updating (Prior → Diagnostic Evidence → Posterior)** + **Knightian Risk vs. Deep Uncertainty Boundary** (Knight 1921; Savage 1954; Mellers/Tetlock 2015) (`IF-3`)<br>• Add **Analysis of Competing Hypotheses (ACH)** matrix (Heuer 1999), **2-Axis Source Reliability × Credibility** grading, and **Causal vs. Correlational Check** (Pearl 2009) | **Critical** |
| **Part II — Technical Architecture & Data** | | | |
| **Ch. 3:** Anatomy of an AI-IDSS | 3-Layer Stack, 4-Function Split, Scenario Engine, OWASP LLM01/06 | • Add **3-Layer Stack × 6 Advisory Functions Matrix** (`AR-1..5`)<br>• Upgrade Layer 2 to include **Deterministic Decision-Science Engine** (Tornado/Global Sensitivity per Borgonovo & Plischke 2016, VoI & Bayesian Updater) and **State-Machine Orchestrator + Citation Verifier** (`AR-1`, `AR-3`)<br>• Introduce **Hybrid Vector + Entity Knowledge Graph (GraphRAG)** concept (`AR-2`, Gruber 1993) | **Critical** |
| **Ch. 4:** Data Governance, Signal Quality & Security | 3 Data Gates, BCBS 239, 4-Tier Classification, Pre-Retrieval ACLs, DLP | • Ground lineage in **W3C PROV-DM (2013)** provenance graph (`AR-2`)<br>• Add **Scoped Asian Corporate/SPV/Guarantor Entity Ontology** (solving Signal Trap #4 across holdings/related parties)<br>• Add **Reference-Class Historical Store** governance & purge `pryv.ai` secondary URL (`REF-05`) | **High** |
| **Part III — Core Business: Macro-Micro Economics & Investment Mechanics in Asia** | | | |
| **Ch. 5:** Country Macroeconomics, Sector Microeconomics & AI-IDSS Signal Transmission | KLR (1998) Leading Indicators, Damodaran CRP/$\lambda$, Porter (2008), Transmission Matrix | • Add **Priority Intelligence Requirements (PIRs)** & **Scenario Planning Axes** (Schoemaker 1995)<br>• Add **Systems Dynamics Macro-Micro Causal Loop & Delay Lens** (Sterman 2000; Meadows 2008: FX → Rates → Credit → Demand spirals)<br>• Add **Strategic Rival & Sovereign/Regulatory Bargaining Lens** (Schelling 1960)<br>• Connect KLR noise-to-signal directly to **Bayesian PPV** (`E-CH05-01`) | **High** |
| **Ch. 6:** Investment Economics, Deal Sourcing & Underwriting (Pre-Investment) | Deal Funnel, DCF/$\text{RR}=g/\text{ROIC}$, Multiples, ILPA 3.0, DSCR | • Replace commercial blog (`REF-02`) with **Merton (1974) Structural Credit Asymmetry** + institutional credit diligence standards<br>• Add **Real Options & Staged-Tranche Irreversibility** (Dixit & Pindyck 1994)<br>• Add **Competitive Auctions, Winner's Curse Shading & Adverse Selection Screening** (Milgrom & Weber 1982; Thaler 1988; Akerlof 1970; Jensen & Meckling 1976)<br>• Add **Reference Class Forecasting (Outside View)** (Kahneman & Lovallo 1993; Flyvbjerg 2006), **Tornado Driver Ranking**, and **Structured Non-Financial Impact Scorecard** | **Critical** |
| **Ch. 7:** Portfolio Management, Value Creation, Restructuring & Exit (Post-Investment) | Kaplan & Strömberg (2009), Altman EM Z''-Score, Longin & Solnik (2001), Restructuring & Exit | • Repair `E-CH07-02` to **Altman (2005, *Emerging Markets Review*)** and display explicit **EM Z''-Score equation** (`REF-03`)<br>• Add **Prospect Theory Loss-Aversion Diagnosis** explaining zombie-asset drift & sunk-cost rescue traps (Kahneman & Tversky 1979)<br>• Add **Portfolio Risk Budgeting & Constraint/CVaR Lens** (Markowitz 1952 limits vs. Black & Litterman 1992 view-blending, Rockafellar & Uryasev 2000 CVaR, fractional Kelly 1956 caution)<br>• Add **Creditor/Sponsor Bargaining & Holdout Games** in distressed workouts (Schelling 1960) and **Stock-and-Flow Liquidity Contagion** | **High** |
| **Part IV — Executive Operations & Governance** | | | |
| **Ch. 8:** Decision Memos & Early Warning Systems | Spetzler Decision Quality, 6-Part Memo, Breznitz/Bliss Cry-Wolf, 3-Tier EWS & Flash Alert | • Add **Strategy Generation Table** (systematically constructing $\ge 3$ genuinely distinct options — fixing Workflow Step 6)<br>• Add **Non-False-Precision MCDA Trade-Off & Dominance Protocol** (Keeney & Raiffa 1976 — fixing Workflow Step 11)<br>• Add **Bayesian Base-Rate Fallacy & PPV Formula** directly into EWS calibration (§4.1) and display **VoI Gate Status** in Memo §4 | **Critical** |
| **Ch. 9:** Human-in-the-Loop & Decision Accountability | Parasuraman et al. (2000), Green (2022), SR 11-7 Effective Challenge, RACI, Decision Record | • Repair SR 11-7 URL to official `federalreserve.gov` (`REF-04`)<br>• Add **Probabilistic Forecast & Brier-Score Calibration Fields** (Brier 1950; Mellers et al. 2015) and **W3C PROV-DM Lineage ID** to the Canonical Decision Record<br>• Add **Override Value-Add Tracking** (did overrides outperform AI baselines over 4–8 quarters?) | **High** |
| **Part V — Risk Resilience & Execution** | | | |
| **Ch. 10:** Red-Teaming, Failure Modes & Cognitive Bias | Drift vs. Regime Shift (Gama/Hamilton), Tversky & Kahneman (1974), Klein (2007), 15-Point Checklist | • Repair wrong-paper URLs for Gama (2014) and Hamilton (1989) (`REF-01`)<br>• Add **Decision Noise & Decision Hygiene** alongside cognitive bias (Kahneman, Sibony & Sunstein 2021)<br>• Add **Empirical Human-AI Complementarity Warning** (Bansal et al. 2021: fluent AI explanations worsen over-reliance on wrong outputs) + cite Dietvorst et al. (2015)<br>• Add **Second-Order Feedback & Counterparty-Reaction Checks** to the Red-Team Checklist | **High** |
| **Ch. 11:** The 90-Day Roadmap, Evaluation & Maintenance | Watkins STARS, Goodhart/Thomas & Uminsky, Kaplan & Norton Scorecard, ISO 42001 PDCA | • Add **Forecast Calibration (Brier Score) & Override Value-Add** to the Balanced Outcome KPI Scorecard<br>• Purge secondary summary sites (`stratrix.com`, `heflo.com`, `bookey.app`, `dcsleadership.co.uk`) from `chapter-11-evidence.md` (`REF-05`) | **Medium** |
| **Executive Pocket Playbook (v2.0 Companion)** | Overview + Cards 1–3 | • Keep Cards 1–3 tight (<= 450 words on Card 2), adding 1 line for **VoI Decision-Flip Status** on Card 2<br>• Add **Pocket Card 4: Strategic Framing, VoI & Bayesian Calibration Quick-Card** (2-minute pre-diligence triage + prior-to-posterior checklist) | **High** |

---

## 4. Required Updates to `foundation/` (Pending Approval — Phase 5)

Once approved, `foundation/` requires only minimal, clean canonical updates (formalized in **ADR 0003**):
1. **`foundation/book-foundation.md`:**
   - Update Domain **D2** to *Epistemic Discipline, Bayesian Updating & Value of Information* and Domain **D1** to *Advisory Mandate, Strategic Framing & Decision Science*.
   - Add **Value of Information (VoI)**, **Bayesian Prior–Posterior Calibration**, **Reference Class Forecasting**, **Real Options / Staged Commitment**, **Winner's Curse**, and **Decision Noise** to §8 *Terminology Foundation*.
   - Update Conceptual Model (§5) to show Stage 0 Framing and the Layer 3 Calibration Feedback Loop.
2. **`foundation/architecture.md`:**
   - Add the new v2.0 canonical concepts to the **Canonical Ownership Map** (§2) with strict single-chapter ownership and prohibited-drift rules.
   - Add 4 new **Retrieval Entry Points** (§3) (e.g., *"How do I know which Unknowns are worth delaying a deal to investigate?"* → Ch. 2; *"How do we avoid overpaying in a competitive Asian M&A auction?"* → Ch. 6).
3. **`foundation/book-intake.md`:** Fix stale `Chapter 8 baseline metrics` pointer → `Chapter 11` (`REF-07`).

---

## 5. Evidence from the Current Repository & Weakness Addressed

- **Repository Evidence:** `decisions/0002-core-business-and-macro-micro-expansion.md` demonstrates that the current 5-Part / 11-Chapter spine was already carefully sequenced to prevent *"technically sound, commercially blind"* advisory. `reviews/review-011-chapter-11-and-release.md` and `releases/release-v1.1.md` confirm all 11 chapter URLs and 3 Playbook Cards are published and build-verified.
- **Weaknesses Addressed:** Option A resolves **100% of Critical and High findings** across all five companion audit reports (`intellectual-foundation-audit.md`, `academic-discipline-integration.md`, `advisory-workflow-gap-analysis.md`, `architecture-strengthening-proposal.md`, and `evidence-and-reference-audit.md`) without breaking a single existing handbook URL or inflating the book into an unreadable academic encyclopedia.

---

## 6. Proposed Phases 5–7 Execution Plan (Awaiting Author Approval)

| Execution Phase | Scope of Work (Only After Explicit Author Sign-Off) | Verification Gate |
|---|---|---|
| **Phase 5 — Foundation & Brief Alignment** | Author **ADR 0003**, update `foundation/book-foundation.md`, `foundation/architecture.md`, `foundation/book-intake.md`, and update affected `chapters/chapter-01..11/brief.md` files. | Canonical ownership zero-collision audit |
| **Phase 6 — Evidence Repair & Chapter/Playbook Revisions** | Execute all 8 bibliographic fixes (`REF-01..08`), standardize `E-CH01..11` IDs, integrate approved v2.0 academic modules into `chapters/chapter-01..11/index.md` + `research/evidence/`, and add Playbook Card 4. | Mirror to `docs/`, zero-Vue-error audit, `npm run docs:build` = 0 errors |
| **Phase 7 — Adversarial QA & v2.0 Release Record** | Run full adversarial red-team QA pass across all revised chapters (checking no false precision, no academic name-dropping, strict English-only policy, `[ILLUSTRATIVE ONLY]` tagging) and publish `releases/release-v2.0.md`. | Final QA sign-off & clean VitePress build |

---

## 7. Expected Impact on the Investment Director's Decisions & Priority Summary

- **Expected Impact:** Elevates the AI-IDSS Handbook from an excellent operational AI governance playbook (v1.1) into an **academically authoritative, quantitatively disciplined, boardroom-ready Decision Science & Strategic Intelligence manual (v2.0)**—directly sharpening diligence triage (VoI), probabilistic calibration (Bayes + Brier), competitive deal pricing (Winner's Curse + Real Options + Reference Class Forecasting), systemic portfolio resilience (Causal Loops + Entity GraphRAG + CVaR), and committee consistency (Strategy Tables + MCDA + Decision Noise Hygiene).

| Decision / Workstream | Priority |
|---|---|
| **Approve Option A (11-Chapter In-Place v2.0 Deepening + Playbook Card 4) via ADR 0003** | **Critical** |
| **Execute Critical Bibliographic Fixes (`REF-01..03`) & Critical Intellectual Upgrades (Ch. 2, 3, 6, 8)** | **Critical** |
| **Execute High-Priority Deepening (Ch. 1, 4, 5, 7, 9, 10 + Playbook Card 4)** | **High** |
| **Execute Medium-Priority Calibration KPI & Evidence Cleanup (Ch. 11)** | **Medium** |
