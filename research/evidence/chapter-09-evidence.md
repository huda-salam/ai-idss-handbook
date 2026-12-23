# Evidence Review — Chapter 9: Human-in-the-Loop & Decision Accountability

> **ADR 0004 Chapter Mapping:** Backs **Chapter 11** (Part V — *CORE*; migrated from Legacy Ch. 9). Preserved filename & `E-CH09-xx` IDs per ADR 0004.

- **Target chapter:** Chapter 9 (Part IV — Executive Operations & Governance)
- **Reviewer:** Book OS Research & Evidence Pass
- **Verification date:** December 22, 2026
- **Scope:** Authoritative human-automation engineering, AI-oversight policy scholarship, and banking model-risk supervisory guidance governing HITL gates, effective challenge, decision rights, and override accountability.

---

## 1. Evidence Registry

### `E-CH09-01` — Four-Stage Human–Automation Interaction Model (Parasuraman, Sheridan & Wickens, 2000)
- **Citation:** Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (May 2000). *A Model for Types and Levels of Human Interaction with Automation*. IEEE Transactions on Systems, Man, and Cybernetics—Part A: Systems and Humans, Vol. 30, No. 3, pp. 286–297. DOI: `10.1109/3468.844354`.
- **Primary URL:** `https://www.semanticscholar.org/paper/A-model-for-types-and-levels-of-human-interaction-Parasuraman-Sheridan/14ae6f2231e09e226b99002aa04b5c70f3c59f2b`
- **Key Verified Findings:**
  - Maps automation across **four cognitive/operational stages**: (1) **Information Acquisition**, (2) **Information Analysis**, (3) **Decision and Action Selection**, and (4) **Action Implementation**, each spanning a continuum from Level 1 (fully manual) to Level 10 (fully autonomous).
  - **Core Engineering Insight:** Automation does not simply replace human work; it reshapes coordination demands. High automation in **Stages 1–2** (acquisition and structured analysis) can improve speed when transparent, whereas **Stages 3–4** (decision selection and consequential action) require stricter human control as decision stakes and irreversibility rise.
- **Evidence Boundary:** Developed across aviation and complex human-machine systems; exact tier cutoffs for capital allocation must be calibrated to institutional risk appetite and materiality thresholds.
- **Used in Chapter 9 for:** Grounding the 3-Tier HITL Gate Model and separating Human-on-the-Loop (HOTL) from Human-in-the-Loop (HITL).

### `E-CH09-02` — Why Nominal Human Oversight Degrades into Rubber-Stamping (Green, 2022)
- **Citation:** Green, B. (University of Michigan) (2022). *The Flaws of Policies Requiring Human Oversight of Government Algorithms*. Computer Law & Security Review, Vol. 45, 105681. DOI: `10.1016/j.clsr.2022.105681`.
- **Primary URL:** `https://www.researchgate.net/publication/354575249_The_Flaws_of_Policies_Requiring_Human_Oversight_of_Government_Algorithms`
- **Key Verified Findings:**
  - Surveys 40 policies mandating human oversight of algorithmic decisions and identifies **two systemic flaws**:
    1. Empirical evidence shows humans routinely struggle to detect algorithmic errors or calibrate trust, turning nominal human review into **rubber-stamping**.
    2. Ceremonial "human-in-the-loop" requirements create a **false sense of security** that legitimizes flawed systems and allows institutions or vendors to **shirk accountability**.
  - **Remedy:** Shift from passive individual sign-off to **institutional oversight**—explicitly evaluating whether an algorithm is appropriate for the task, testing combined human–AI performance before deployment, and empowering reviewers with competence, time, and independent evidence.
- **Evidence Boundary:** Surveyed primarily public-sector algorithmic policies, though the cognitive and organizational rubber-stamping mechanisms apply directly to high-throughput corporate and investment committees.
- **Used in Chapter 9 for:** Distinguishing genuine *Effective Challenge* HITL from ceremonial rubber-stamp approval buttons.

### `E-CH09-03` — Effective Challenge, Non-Transferable Accountability & Override Logging (Federal Reserve SR 11-7 / OCC 2011-12)
- **Citations:**
  - Board of Governors of the Federal Reserve System (April 2011). *SR 11-7: Supervisory Guidance on Model Risk Management* (jointly issued as OCC Bulletin 2011-12). (`https://www.federalreserve.gov/supervisionreg/srletters/sr1107a1.pdf`)
  - Cross-referenced with Asia & International regulatory accountability mandates in `research/evidence/regulatory-and-standards-landscape.md` (Singapore MAS FEAT Accountability, Indonesia OJK *Tata Kelola AI Perbankan* 2025, Hong Kong HKMA GenAI Circular & ART, Japan METI/MIC & FSA, EU AI Act Art. 14).
- **Key Verified Findings:**
  - **Effective Challenge:** The guiding principle of model risk governance—critical evaluation by objective, informed parties possessing competence, authority, and organizational independence from model developers and deal sponsors.
  - **Non-Transferable Accountability:** Senior management and the board remain strictly accountable for decisions supported by models; accountability can **never** be transferred to vendors, data teams, or AI systems.
  - **Override Governance:** Exceptions and overrides of model outputs must follow a documented process—recording **override rationale**, **supporting evidence**, and tracking **override frequency as a Key Risk Indicator (KRI)** to flag either degraded model fit or undisciplined ad-hoc overrides.
- **Evidence Boundary:** SR 11-7 is US banking supervisory guidance widely adopted as an international benchmark; binding legal obligations in Asian offices depend on local sectoral regulators and corporate governance charters.
- **Used in Chapter 9 for:** Designing the AI-IDSS RACI Decision Rights Matrix, Override Protocol, and auditable Decision Record.

### `E-CH09-04` — Calibration Scoring & Provenance Linkage (Reused)
- **Citations:** Brier (1950) & Mellers et al. (2015) (`E-CH02-07` — probabilistic forecast verification via proper scoring rules); W3C PROV-DM (2013) (`E-CH04-05` — structured provenance IDs linking decisions to evidence and model versions).
- **Used in Chapter 9 for:** Upgrading the Canonical Decision Record with forecast probability bands, Brier-score resolution fields, and override value-add tracking.

---

## 2. Explicit Unknowns & Boundaries

1. **Firm-Specific Capital Materiality Thresholds (`Unknown`):** Dollar/currency thresholds separating Tier 1, Tier 2, and Tier 3 approval gates vary by fund AUM, balance-sheet size, and board charter. *How your office can know it:* map your existing Delegated Authority Matrix (DAM) directly onto the 3-Tier HITL Gate Model.
2. **Jurisdiction-Specific Legal Sign-Off & Fiduciary Liability (`Unknown`):** While MAS FEAT, OJK, HKMA, FSA, and EU AI Act all emphasize human accountability (`research/evidence/regulatory-and-standards-landscape.md`), binding fiduciary and statutory sign-off rules differ across Asian corporate laws. *How your office can know it:* have General Counsel review and sign off on your RACI and Decision Record retention policy.
