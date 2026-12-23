# Release Record — v2.0 (Academic & Decision-Science Deepening)

## Release

- **Book OS / book version:** AI-IDSS Handbook **v2.0** (built on Book OS, governed by [ADR 0003](/decisions/0003-v2-academic-and-decision-science-deepening))
- **Date:** 2026-12-23
- **Status:** Complete, QA-Passed ([Review 012](/reviews/review-012-v2-academic-deepening)), & VitePress Build-Verified

---

## Summary of Changes (All Approved `Critical` & `High` Upgrades)

### 1. Governance & Foundation (`decisions/`, `foundation/`)
- Created **[ADR 0003](/decisions/0003-v2-academic-and-decision-science-deepening)** locking **Option A** (preserving the 11-chapter / 5-part architecture and all existing URLs while deepening chapters in place).
- Updated `foundation/book-foundation.md`, `foundation/architecture.md`, and `foundation/book-intake.md` with new canonical ownership entries, terminology definitions (Decision Framing Charter, VoI, Bayesian Updating, Brier Calibration, Knightian Deep Uncertainty, Reference Class Forecasting, Real Options, Winner's Curse, Strategy Generation Table, Decision Noise), and repaired stale pre-ADR-0002 chapter pointers.

### 2. Evidence & Reference Integrity Repairs (`research/evidence/` & `docs/research/`)
- Repaired all 7 critical/high bibliographic defects (`REF-01..07`): canonical DOIs for Gama et al. (2014) and Hamilton (1989); Merton (1974) structural credit anchor replacing commercial blog; Altman (2005, *Emerging Markets Review*) with reconciled `+3.25` EMS vs. unshifted $Z''$ thresholds; official `federalreserve.gov` SR 11-7 URL; purged secondary commercial/summary sites from Ch. 4 and Ch. 11; standardized evidence IDs to `E-CH01-01`..`E-CH11-04`; fixed PAL cross-references (`E-CH03-02`); and added verified peer-reviewed citations across Chapters 1–10.

### 3. Chapter-by-Chapter v2.0 Deepening (`chapters/chapter-01..10/` & `docs/chapters/`)
- **Ch. 1:** Upgraded to a **6-Stage Decision Lifecycle** by adding **Stage 0 (Strategic Framing, Objectives & Constraints)** + the **1-Page Decision Framing Charter**, and cited Dietvorst et al. (2015) on Algorithm Aversion.
- **Ch. 2:** Added the **Analytical Sub-Layer** (*Estimate, Hypothesis, Probability, Scenario, Decision*), **3-Question VoI Decision-Flip Triage** (Howard 1966; Raiffa & Schlaifer 1961), **Banded Bayesian Updating, Brier Calibration & Knightian Boundary** (Knight 1921; Savage 1954; Brier 1950; Mellers et al. 2015), **Analysis of Competing Hypotheses (ACH)** (Heuer 1999), **NATO Admiralty Source Grading**, and **Causal vs. Correlational Checks** (Pearl 2009).
- **Ch. 3:** Validated the **3-Layer Stack × 6 Advisory Functions Matrix**, added the **Deterministic Decision-Science Engine** (Tornado/global sensitivity per Borgonovo & Plischke 2016, VoI & Bayesian updater), **Hybrid Entity Knowledge Graph (GraphRAG)** (Gruber 1993; Edge et al. 2024), and **State-Machine Orchestrator + Citation Verifier**.
- **Ch. 4:** Added **W3C PROV-DM (2013)** provenance graph, **Scoped Asian Corporate/SPV/Guarantor Entity Ontology**, and **Governed Reference-Class Store**.
- **Ch. 5:** Added **Priority Intelligence Requirements (PIRs)**, **Scenario Planning Axes** (Schoemaker 1995), **Systems Dynamics Feedback Loops & Delays** (Sterman 2000; Meadows 2008), **Strategic Rival & Sovereign Bargaining** (Schelling 1960), and Bayesian PPV bridge for KLR EWS.
- **Ch. 6:** Added **Merton (1974)** structural credit asymmetry, **Reference Class Forecasting** (Kahneman & Lovallo 1993; Flyvbjerg 2006), **Real Options & Contractual Staged Commitment** (Dixit & Pindyck 1994), **Competitive Auctions & Winner's Curse** (Milgrom & Weber 1982; Thaler 1988), **Adverse Selection & Agency Screening** (Akerlof 1970; Jensen & Meckling 1976), **Tornado Driver Ranking**, and the **5-Dimension Non-Financial Impact Scorecard**.
- **Ch. 7:** Added explicit **Altman EMS equation & scale reconciliation** (Altman 2005), **Prospect Theory zombie-asset diagnosis** (Kahneman & Tversky 1979), **Portfolio Risk Budgeting** (Markowitz limits vs. Black-Litterman 1992, CVaR per Rockafellar & Uryasev 2000, fractional Kelly 1956, stock-and-flow liquidity), and **Creditor/Sponsor Restructuring Bargaining** (Schelling 1960).
- **Ch. 8:** Added **Strategy Generation Table** (Howard 1988), **Dominance & Non-False-Precision MCDA Trade-Off Protocol** (Keeney & Raiffa 1976), **Bayesian Base-Rate Fallacy / PPV** in EWS, and **VoI Gate Status** in the Decision Memo.
- **Ch. 9:** Upgraded the Canonical Decision Record with **W3C PROV-DM Lineage ID**, **Reference Class & Probabilistic Forecast Band (for Brier Scoring)**, **VoI Status**, and **Override Value-Add Tracking**.
- **Ch. 10:** Added **Decision Noise & Decision Hygiene** (Kahneman, Sibony & Sunstein 2021), **Explanation-Induced Over-Reliance** (Bansal et al. 2021, ACM CHI), Dietvorst et al. (2015) citation, and second-order feedback + strategic counterparty checks in the Red-Team Checklist.

### 4. Executive Pocket Playbook v2.0 (`playbook/` & `docs/playbook/`)
- Added **[Pocket Card 4: Strategic Framing, VoI & Bayesian Calibration Quick-Card](/playbook/framing-voi-bayesian-card)** and added the **VoI Verdict** line to Pocket Card 2 (`one-page-executive-brief.md`).
- Updated `docs/.vitepress/config.mts` navigation for Release v2.0, ADR 0003, Pocket Card 4, and Review 012.

---

## Quality Gates Completed
- [x] Structural
- [x] Conceptual & Anti-False-Precision
- [x] Evidence & Bibliographic Integrity (0 prohibited URLs / 0 legacy IDs)
- [x] Terminology & Canonical Ownership
- [x] Cross-Chapter & Mirror Synchronization (`docs/` synced)
- [x] Red-Team & Vue Syntax Audit (`0` Vue hazards)
- [x] VitePress Production Build (`npm run docs:build` = exit code 0)
