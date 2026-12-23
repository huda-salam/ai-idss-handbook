# W5H1 Solution Brief — Reusable Executive Commissioning Template

> **Canonical Home:** [Chapter 8: Translating Advisory Needs into Solution Briefs (The W5H1 Framework)](/chapters/chapter-08/)  
> **Quick-Reference Companion:** [Pocket Card 5: W5H1 Solution Brief Field Card](/playbook/w5h1-solution-brief-card)  
> **Usage Rule:** Complete this 1–3 page brief **before** commissioning internal IT, issuing a vendor RFP, or launching an AI pilot. Keep every field **strictly technology-neutral**—define *what decision, behaviors, guardrails, and acceptance proof* are required, **never** software code, database engines, or LLM model names.

---

## Header & Governance Metadata

- **Solution Brief ID:** `SB-[DOMAIN]-[NNN]`
- **Capability Title:** `[e.g., Portfolio Early Warning Intelligence / Pre-Investment VDR Diligence]`
- **Prepared By:** `[Strategy & Intelligence Advisor]`
- **Accountable Executive Sponsor (`A`):** `[Investment Director / IC Chair — single named human]`
- **Materiality Tier:** `[Tier 1 (HOTL) / Tier 2 (Advisor HITL) / Tier 3 (Regional Director / IC HITL)]`
- **Lifecycle Stage:** `[Strategic Posture / Pre-Investment / Post-Investment / Governance]`
- **Date & Version:** `[YYYY-MM-DD | v1.0]`

---

## Tier 1 — Business & Decision Requirements *(Owned by Investment Director & Advisor)*

### 1. WHAT — Capability Required & Explicit Out-of-Scope Boundaries
- **Target Investment Decision Supported:** `[Name the exact IC, deal, or portfolio decision that changes if this capability exists.]`
- **Core Intelligence / Advisory Outputs Required:**
  - `[Output 1 — e.g., 1–2 page anti-advocacy Pre-IC Decision Brief with verified citations]`
  - `[Output 2 — e.g., Composite Tier 2/3 Early Warning Alert with named owner & action window]`
- **Explicitly Out of Scope (Human-Only Authorities):**
  - `[e.g., Autonomous capital approval, bid pricing, lender notices, legal interpretation, or overriding HITL gates]`

### 2. WHY — Strategic Problem & Measurable Decision-Outcome Criteria
- **Current Executive Pain Point & Cost of Inaction:** `[e.g., Lagging quarterly visibility, VDR contradiction misses under 2-week auction deadlines, alert fatigue.]`
- **Decision-Outcome Success Criteria (No Vanity Usage Metrics):**
  - `[Criterion 1 — e.g., Earlier warning lead time before covenant breach]`
  - `[Criterion 2 — e.g., Reduction in pre-IC factual rework cycles]`
  - `[Criterion 3 — e.g., 100% numeric reproducibility against audited financial models]`

---

## Tier 2 — Functional Solution & Transition Requirements *(Co-Authored Bridge)*

### 3. WHO — Users, Contributors, Accountability & Access Boundaries
- **Primary Decision Consumers:** `[Investment Director, IC Members, Strategy Advisor]`
- **Input, Verification & Challenge Roles:**
  - **Analysts (`R`):** `[Verify extracted claims against primary sources]`
  - **Independent Risk Challenger (`C`):** `[Validate stress logic, thresholds, and premortems]`
  - **Legal & Compliance (`A` for Legal/Privacy Gates):** `[Approve external-AI permission, NDA rules, and purge certification]`
- **Single Accountable Decision Owner (`A`):** `[Named human executive — never AI or a vendor]`
- **Access & Segregation Boundaries:** `[Which teams may view which deals/portfolios; who is strictly excluded]`

### 4. WHERE — Workflow Context, Confidentiality Tier & Regulatory Scope
- **Exact Workflow Insertion Point:** `[e.g., Pre-IC Underwriting Stage 2–3 / Monthly Portfolio Review]`
- **Geographic & Regulatory Jurisdictions:** `[e.g., ASEAN / Indonesia (OJK, UU PDP) / Singapore (MAS, PDPA) / Hong Kong (HKMA)]`
- **Data Classification Tier (Ch. 10):** `[Tier 1 Public / Tier 2 Internal / Tier 3 Deal-Confidential / Tier 4 Restricted & MNPI]`
- **External-AI & NDA Boundary:** `[Default External-AI Egress = DENIED unless explicitly cleared in writing by Legal; specify NDA purge window]`

### 5. WHEN — Cadence, Signal Freshness & Phased Transition Gates
- **Operating Rhythm:** `[Pull-mode on demand / Scheduled monthly or daily / Event-driven push]`
- **Signal Freshness Limits:** `[Normal cadence vs. acute market stress refresh; expiry threshold triggering STALE flag]`
- **Escalation Response Windows:** `[e.g., Tier 2 Amber reviewed within 48h; Tier 3 Red Flash Alert within 2h]`
- **Transition Requirements (Phased Rollout Gates):**
  - **Stage A — Retrospective Replay:** `[Number of legally cleared past deals/stress episodes stripped of hindsight files]`
  - **Stage B — Non-Binding Shadow Mode:** `[Duration running parallel to current workflow with zero binding authority]`
  - **Go / Kill Gate:** `[Named sponsor and date for formal live-adoption or kill vote]`

### 6. HOW — Mandatory Behaviors, Guardrails & Objective Acceptance Criteria
- **Zero-LLM-Arithmetic Rule (Ch. 9):** `[Confirm all valuation, DSCR, IRR, WACC/CRP, and covenant math runs in deterministic models — never generative text.]`
- **Epistemic & Citation Discipline (Ch. 2):** `[Every material Fact traces to exact document, version, and page/timestamp; explicit Fact / Assumption / Unknown separation; contradictions surfaced rather than averaged.]`
- **Staleness & Missing-Data Behavior:** `[Expired or missing feeds must display STALE / UNKNOWN — never a silent Green or fabricated estimate.]`
- **Alert-Fatigue & Actionability Guardrail (Ch. 6):** `[e.g., Composite >=2 corroborating signals for routine alerts; acute shocks bypass via 3-Bullet Flash Alert; zero FYI-only alerts.]`
- **Mandatory Acceptance Tests (Must Pass Before Live Use):**
  1. `[Reproducibility: 100% deterministic math match within agreed rounding tolerance]`
  2. `[Provenance: Every cited Fact verified against exact source document/version]`
  3. `[Security & Privacy: Zero unauthorized cross-deal/cross-user visibility + verified NDA purge]`
  4. `[Staleness: Automatic STALE / UNKNOWN flagging verified on outdated test inputs]`
  5. `[Executive Usefulness: Investment Director confirms outputs are clear, non-redundant, and decision-ready]`

---

## Pre-Handover Sign-Off Gate *(Complete Before Sharing Tier 3 Technical Specs)*

- [ ] **Implementation-Free Check:** Zero software stacks, LLMs, cloud regions, or code schemas prescribed above.
- [ ] **ENABLER Alignment:** Proposal scheduled for [Ch. 9 Architecture Audit](/chapters/chapter-09/) and [Ch. 10 Data Readiness Check](/chapters/chapter-10/).
- [ ] **Open Decisions (`OD-01`–`OD-07`) Status:** Legal, Risk, and Sponsor sign-off tracked per [`references/technical-reference-index.md`](/references/technical-reference-index).
- **Sponsor (`A`) Signature & Date:** `_______________________`
- **Legal / Compliance Gate Sign-Off & Date:** `_______________________`
