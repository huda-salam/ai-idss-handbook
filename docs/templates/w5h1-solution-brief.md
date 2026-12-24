# W5H1 Solution Brief — Reusable Executive Commissioning Template

> **Canonical Home:** [Chapter 8: Translating Advisory Needs into Solution Briefs (The W5H1 Framework)](/chapters/chapter-08/)  
> **Quick-Reference Companion:** [Pocket Card 5: W5H1 Solution Brief Field Card](/playbook/w5h1-solution-brief-card)  
> **Usage Rule:** Complete this 1–3 page brief **before** commissioning internal IT, issuing a vendor RFP, or launching an AI pilot. Keep every field **strictly technology-neutral**—define *what decision, behaviors, guardrails, and testable acceptance proof* are required, **never** software code, database engines, or LLM model names. *(Note: The W5H1 Solution Brief is this handbook's practical executive synthesis, not a formal ISO or IIBA standard.)*

---

## Header & Governance Metadata

- **Solution Brief ID:** `SB-[DOMAIN]-[NNN]`
- **Capability Title:** `[e.g., Portfolio Early Warning Intelligence / Pre-Investment VDR Diligence]`
- **Prepared By (`R` — Author & Coordinator):** `[Strategy & Intelligence Advisor]`
- **Commercial Sponsor (`A` — Commercial, Capital & Portfolio-Intervention Gate):** `[Investment Director / IC Chair — single named human]`
- **Legal / Compliance Gate (`A` — Privacy, External-AI Permission & NDA Purge Gate):** `[General Counsel / Chief Compliance Officer — separate named human]`
- **Materiality Gate:** `[Gate Tier 1 (HOTL) / Gate Tier 2 (Advisor HITL) / Gate Tier 3 (Investment Director / IC HITL)]` *(distinct from Data Confidentiality Tiers below)*
- **Lifecycle Stage:** `[Strategic Posture / Pre-Investment / Post-Investment / Governance]`
- **Date & Version:** `[YYYY-MM-DD | v1.0]`

---

## Requirement Level 1 — Business & Decision Requirements *(Accountable `A`: Investment Director — Commercial, Capital & Portfolio-Intervention Decisions; Responsible `R`: Strategy & Intelligence Advisor)*

### 1. WHAT — Capability Required & Explicit Out-of-Scope Boundaries
- **Target Investment Decision Supported:** `[Name the exact IC, deal, or portfolio decision that changes if this capability exists.]`
- **Core Intelligence / Advisory Outputs Required:**
  - `[Output 1 — e.g., 1–2 page anti-advocacy Pre-IC Decision Brief with verified citations]`
  - `[Output 2 — e.g., Composite EWS Tier 2/3 Early Warning Alert with named owner & action window]`
- **Explicitly Out of Scope (Human-Only Authorities):**
  - `[e.g., Autonomous capital approval, bid pricing, lender notices, legal interpretation, or overriding HITL gates]`

### 2. WHY — Strategic Problem & Measurable Decision-Outcome Criteria
- **Current Executive Pain Point & Cost of Inaction:** `[e.g., Lagging quarterly visibility, VDR contradiction misses under 2-week auction deadlines, alert fatigue.]`
- **Decision-Outcome Success Criteria (No Vanity Usage Metrics):**
  - `[Criterion 1 — e.g., Earlier warning lead time before covenant breach]`
  - `[Criterion 2 — e.g., Reduction in pre-IC factual rework cycles]`
  - `[Criterion 3 — e.g., Deterministic brief outputs match audited financial model within sponsor-agreed rounding tolerances (OD-05) on all replay test cases]`

---

## Requirement Level 2 — Functional Solution & Transition Requirements *(Co-Authored Bridge)*

### 3. WHO — Users, Contributors, Gate-Separated RACI & Access Boundaries
- **Primary Decision Consumers:** `[Investment Director, IC Members, Strategy Advisor]`
- **Execution, Verification & Challenge Roles:**
  - **Strategy & Intelligence Advisor (`R`):** `[Drafts W5H1 brief, runs epistemic & ENABLER audits, coordinates Risk/Legal/IT reviews]`
  - **Analysts (`R`):** `[Verify extracted claims against primary sources]`
  - **Independent Risk Challenger (`C`):** `[Validates stress logic, thresholds, and premortems]`
- **Gate-Separated Human Accountability (Strictly One `A` per Specific Decision/Governance Gate — Never AI or a Vendor):**
  - **Commercial, Capital & Portfolio-Intervention Gate (`A`):** `[Named Investment Director / IC Chair — limited to commercial, capital-allocation, and portfolio-intervention decisions]`
  - **Privacy, External-AI Permission & NDA Purge Gate (`A`):** `[Named Legal / Compliance Officer — separate, independent approval authority]`
- **Access & Segregation Boundaries:** `[Which teams may view which deals/portfolios; who is strictly excluded]`

### 4. WHERE — Workflow Context, Confidentiality Tier & Regulatory Scope
- **Exact Workflow Insertion Point:** `[e.g., Pre-IC Underwriting Stage 2–3 / Monthly Portfolio Review]`
- **Geographic & Regulatory Scope:** `[Distinguish applicable (1) binding laws (e.g., Indonesia UU PDP, Singapore PDPA, South Korea AI Basic Act effective 22 Jan 2026 where triggered), (2) binding sectoral regulations (e.g., Indonesia POJK 11/2022 — IT governance for commercial banks, not AI-specific), (3) regulator-issued supervisory guidance (e.g., OJK Apr 2025 AI Governance guidance for Indonesian banks, HKMA GenAI Circular/ART, MAS FEAT, Japan FSA), and (4) voluntary frameworks (e.g., ASEAN AI Guide, Japan METI/MIC) per jurisdiction]`
- **Data Confidentiality Classification (Ch. 10):** `[Data Tier 1 Public / Data Tier 2 Internal / Data Tier 3 Deal-Confidential / Data Tier 4 Restricted & MNPI]`
- **External-AI & NDA Boundary:** `[Default External-AI Egress = DENIED unless explicitly cleared in writing by Legal; specify NDA purge window]`

### 5. WHEN — Cadence, Signal Freshness & Phased Transition Gates
- **Operating Rhythm:** `[Pull-mode on demand / Scheduled monthly or daily / Event-driven push]`
- **Signal Freshness Limits:** `[Normal cadence vs. acute market stress refresh; expiry threshold triggering STALE flag]`
- **Escalation Response Windows:** `[e.g., EWS Tier 2 Amber reviewed within 48h; EWS Tier 3 Red Flash Alert within 2h]`
- **Transition Requirements (Phased Rollout Gates):**
  - **Stage A — Retrospective Replay:** `[Number of legally cleared past deals/stress episodes stripped of hindsight files]`
  - **Stage B — Non-Binding Shadow Mode:** `[Duration running parallel to current workflow with zero binding authority]`
  - **Go / Kill Gate:** `[Named sponsor and date for formal live-adoption or kill vote]`

### 6. HOW — Mandatory Behaviors, Guardrails & Objective Acceptance Criteria
- **Zero-LLM-Arithmetic Rule (Ch. 9):** `[Confirm all valuation, DSCR, IRR, WACC/CRP, and covenant math runs in deterministic models — never generative text.]`
- **Epistemic & Citation Discipline (Ch. 2):** `[Every material Fact traces to exact document, version, and page/timestamp; explicit Fact / Assumption / Unknown separation; contradictions surfaced rather than averaged.]`
- **Staleness & Missing-Data Behavior:** `[Expired or missing feeds must display STALE / UNKNOWN — never a silent Green or fabricated estimate.]`
- **Alert-Fatigue & Actionability Guardrail (Ch. 6):** `[e.g., Composite >=2 corroborating signals for routine alerts; acute shocks bypass via 3-Bullet Flash Alert; zero FYI-only alerts.]`
- **Mandatory Testable Acceptance Criteria (Must Pass Before Live Use):**
  1. `[Calculation Integrity (AT-01): Deterministic outputs match reference underwriting/stress fixtures within sponsor-agreed rounding tolerances (OD-05) across all replay test cases]`
  2. `[Provenance: Every cited Fact verified against exact source document, version, and page/timestamp]`
  3. `[Security & Privacy: Zero unauthorized cross-deal/cross-user visibility on negative access tests + certified NDA purge]`
  4. `[Staleness: Automatic STALE / UNKNOWN flagging verified on expired test inputs]`
  5. `[Executive Usefulness (AT-08): Investment Director confirms outputs are clear, non-redundant, and decision-ready]`

---

## Pre-Handover Sign-Off Gate *(Complete Before Sharing Requirement Level 3 Technical Specs)*

- [ ] **Implementation-Free Check:** Zero software stacks, LLMs, cloud regions, or code schemas prescribed above.
- [ ] **ENABLER Alignment:** Proposal scheduled for [Ch. 9 Architecture Audit](/chapters/chapter-09/) and [Ch. 10 Data Readiness Check](/chapters/chapter-10/).
- [ ] **Open Decisions (`OD-01`–`OD-07`) Status:** Legal, Risk, and Sponsor sign-off tracked per [`references/technical-reference-index.md`](/references/technical-reference-index).
- **Investment Director (`A` — Commercial, Capital & Portfolio-Intervention Gate) Signature & Date:** `_______________________`
- **Legal / Compliance (`A` — Privacy, External-AI Permission & NDA Purge Gate) Signature & Date:** `_______________________`
