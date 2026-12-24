# Controlled Pilot Guide & Field-Test Design

> **Operational Companion to:** [Chapter 8 (W5H1 Solution Briefs)](/chapters/chapter-08/), [Chapter 11 (HITL & Accountability)](/chapters/chapter-11/), [Chapter 12 (90-Day Roadmap & Evaluation)](/chapters/chapter-12/), and the [Executive Pocket Playbook](/playbook/)  
> **Primary Audience:** Investment Director (`A` — Commercial, Capital & Pilot Go/Kill Gate) & AI-IDSS Strategy & Intelligence Advisor (`R` — Pilot Design & Coordination)  
> **Scope:** One bounded **Gate Tier 2** (medium-materiality, Advisor HITL) controlled pilot executing **Days 1–60 of Chapter 12's 90-Day Roadmap** (Days 1–30 preparation & baseline + Days 31–60 field test & Day-60 Gate 2 verdict) — zero autonomous investment decisions, zero assumed access to real confidential deal data.

---

## How This Guide Connects to Chapter 12's Canonical 90-Day Timeline

This guide does **not** introduce a competing roadmap or new governance framework. It operationalizes the handbook's existing architecture—**ADR-0004** (12 chapters / 5 parts), the **3-Layer Stack** (*Data → Analytics → Advisory*), the **W5H1 Solution Brief** (Ch. 8), **Gate-Separated RACI** (Ch. 8 & Ch. 11), **Epistemic Tagging** (Ch. 2), **Pocket Playbook Cards 1–5**, and **Chapter 12's Canonical 90-Day Roadmap**—into a testable 60-day controlled pilot plan:

- **Days 1–30 (Chapter 12 Phase 1 — Preparation, 30-Day Baseline & Gate 1):** Complete STARS diagnosis, lock the mandatory **30-day pre-deployment baseline**, obtain explicit Legal/Compliance (`A`, Gate 1) clearance and `OD-01`–`OD-07` closure, and sign the W5H1 Solution Brief (`A`, Gate 2).
- **Days 31–60 (Chapter 12 Phase 2 — Controlled Pilot Field Test & Day-60 Gate 2 Decision):** Execute **Stage A (Retrospective / Synthetic Replay & Red-Team Premortem)**, **Stage B (Non-Binding Shadow Mode)**, **Independent Risk Audit**, **AT-08 Executive Review**, and the **Day-60 Gate 2 Go / Scale / Revise / Kill decision**.
- **Days 61–90 (Chapter 12 Phase 3 Operationalization — *Post-Go/Scale Only* — vs. Bounded `REVISE` Calibration):** Only a Day-60 **Go** or **Scale** verdict (`A`, Gate 2) advances the workflow into **Chapter 12 Phase 3 operationalization** (standing IC/EWS cadence and living governance). If Day 60 yields **`REVISE`**, Days 61–90 are used strictly for Chapter 12's **single bounded non-binding calibration iteration** (not Phase 3 operationalization), ending in a hard Day-90 binary **Go or Kill** vote.

---

## 1. Pilot Objectives & Scope

### 1.1 Primary Objectives
1. **Prove Decision Utility Over the Days 1–30 Baseline:** Verify whether an AI-assisted workflow measurably improves decision-preparation quality (fewer factual rework cycles, faster time-to-verified-brief, stronger risk visibility) relative to the office's locked **Days 1–30 pre-deployment baseline**—not vanity metrics such as prompt counts or active logins (Ch. 12).
2. **Validate Epistemic & Deterministic Guardrails Under Realistic Conditions:** Confirm that **zero LLM arithmetic** holds in practice (all financial math runs in audited spreadsheets or Layer 2 deterministic models), every material `Fact` traces to a primary source, and expired/missing inputs surface as `STALE / UNKNOWN`.
3. **Stress-Test Human Governance (HITL & RACI):** Confirm that **Effective Challenge** works without rubber-stamping, that **strictly one human `A`** owns each governance gate, and that overrides are logged cleanly in a **Decision Record** (Ch. 11).
4. **Produce a Clean Day-60 Gate 2 Verdict:** Give the Investment Director an objective, evidence-backed **Go / Scale / Revise / Kill** decision at Day 60 so the office never drifts into *pilot purgatory*.

### 1.2 Explicit Scope Boundaries

| Dimension | **In Scope (Controlled Pilot — Days 1–60)** | **Strictly Out of Scope (Hard Prohibition)** |
|---|---|---|
| **Decision Materiality** | **Gate Tier 2** (medium-materiality analytical & monitoring outputs reviewed by Advisor HITL before leadership evaluation). | **Gate Tier 3** live capital disbursement, binding bid pricing, covenant waivers, or autonomous exits. |
| **Authority Mode** | **Stage A (Retrospective / Synthetic Replay)** followed by **Stage B (Non-Binding Shadow Mode)** alongside existing human workflows. | Any **Live Binding** decision authority, live Gate 5 capital execution, or **autonomous investment decisions** by an AI system or vendor tool. |
| **Quantitative Logic** | Deterministic calculations in audited spreadsheets or Layer 2 engines; AI restricted to extraction, contradiction hunting, and structured drafting. | LLM-computed WACC, CRP, DSCR, IRR, MOIC, or covenant headroom via token prediction. |
| **Data Exposure** | **Data Tier 1 (Public)** and **synthetic or legally cleared anonymized datasets** by default (still requiring explicit Gate 1 Legal/Compliance sign-off); **Data Tier 2/3** permitted *only* after written Legal/Compliance (`A`, Gate 1) clearance. | Unapproved upload of **Data Tier 3 (Deal-Confidential)** or **Data Tier 4 (Restricted/MNPI)** files into external AI tools. |
| **Deliverables** | 1-Page Executive Briefs ([Card 2](/playbook/one-page-executive-brief)), composite EWS/monitoring alerts, contradiction logs, and pilot Decision Records (Ch. 11). | Enterprise-wide data-lake rebuilds, multi-year vendor license commitments, or bespoke software engineering before Day-60 validation. |

---

## 2. Selecting One Suitable Gate Tier 2 Use Case

Resist the temptation to pilot an ambitious *"AI deal-approval copilot."* Select **exactly one** narrow, recurring **Gate Tier 2** workflow using the six selection criteria below.

### 2.1 Mandatory vs. Optional Selection Criteria

| Criterion | **Mandatory Requirement (Must Pass)** | **Optional Enhancement (Bonus Signal)** |
|---|---|---|
| **1. Materiality & Reversibility** | Sits squarely in **Gate Tier 2** (medium materiality; reversible; informs leadership without binding capital execution). | Has a clear, natural path to support future Gate Tier 3 IC packs once proven. |
| **2. Cadence & Cycle Realism** | Workflow frequency must realistically support **3–5 full testing cycles** across Stage A Replay and Stage B Shadow Mode inside **Days 31–60** (ideal for weekly or event-driven workflows). *For bi-weekly or monthly workflows that naturally yield fewer live cycles by Day 60, do **not** postpone the mandatory Day-60 Gate 2 decision: either supplement live shadow cycles with **legally cleared replay evidence** where appropriate, or issue **`REVISE`** on Day 60 and use Chapter 12's single bounded Days 61–90 calibration iteration rather than compromising review quality.* | Already has a standing meeting slot on the Investment Director's or portfolio team's calendar. |
| **3. Safe Data Availability** | Can run on **Data Tier 1 (Public)** filings, macro feeds, or **synthetic / legally cleared anonymized packs** once explicitly cleared by Legal/Compliance (`A`, Gate 1), without requiring confidential VDR/NDA uploads. | Existing structured baseline data (30 days of historical memo rework and turnaround logs) is already tracked. |
| **4. Deterministic Verification Anchor** | All financial figures can be checked against an existing audited spreadsheet or deterministic formula within sponsor-agreed rounding tolerances (`OD-05`). | Existing reference-class benchmarks or historical stress episodes exist for replay testing. |
| **5. Pain-Point Clarity** | Addresses a concrete bottleneck recognized by the Investment Director (e.g., slow citation verification, missed macro/FX shifts, or high memo rework). | Measurable analyst hours can be tracked before and during the pilot. |
| **6. Clean Killability** | Can be retired cleanly at Day 60 with zero operational disruption to live portfolio or deal operations. | Uses modular templates ([W5H1](/templates/w5h1-solution-brief), [Card 2](/playbook/one-page-executive-brief)) reusable even if the software tool is killed. |

### 2.2 Two Handbook-Aligned Candidate Archetypes
Pick **one** of these two candidate Gate Tier 2 archetypes (detailed in [Chapter 8](/chapters/chapter-08/) and [Chapter 12](/chapters/chapter-12/)):
- **Candidate A — Weekly/Monthly Portfolio & Macro Early Warning Brief (aligned to `SB-EWI-001`):** Combines public macro/FX/regulatory feeds (`Data Tier 1`) with standardized operating-pack or synthetic portfolio telemetry to produce corroborated **EWS Tier 2 Amber** review briefs and deterministic DSCR/liquidity headroom checks. *(Weekly macro-FX reviews naturally fit 3 shadow cycles inside Days 31–60; monthly covenant packs either pair live shadow cycles with legally cleared replay packs or use Day-60 `REVISE` → Days 61–90 bounded calibration.)*
- **Candidate B — Pre-IC Public-Filing & Contradiction-Hunting Triage Brief (aligned to `SB-DD-002`):** Uses public filings or legally cleared anonymized deal packs to extract verifiable claims with page citations, flag internal document contradictions, and populate a **1-Page Executive Brief** ([Pocket Card 2](/playbook/one-page-executive-brief)) for Advisor challenge across 3–5 event-driven or replay deal packs.

> **Synthetic Pilot Selection Example (`[ILLUSTRATIVE ONLY]` — Zero Confidential Data Required):**  
> An ASEAN regional office selects **Candidate A (Weekly Public Macro-FX & Listed-Peer Early Warning Brief)** covering 6 publicly listed regional infrastructure comparables (`Data Tier 1` public quarterly filings + central-bank FX/rate releases). Even though all inputs are public, Legal/Compliance (`A`, Gate 1) explicitly reviews and issues written clearance confirming data classification, vendor terms, jurisdictional 4-tier regulatory boundaries, and external-AI permission (`OD-03`) during Days 1–30 before launch. Deterministic DSCR and FX-stress checks run in the team's existing audited Excel template, while AI-assisted extraction drafts a 1-page brief with `[Fact]/[Assumption]/[Unknown]` tags across 2 Stage A replay episodes and 3 weekly Stage B shadow cycles inside Days 31–60 (5 total cycles).

---

## 3. Roles & Responsibilities (Gate-Separated RACI)

This pilot strictly preserves the **Chapter 8 & Chapter 11 Gate-Separated RACI**:
- **Strictly one named human holds Accountable (`A`) per governance gate.**
- **The AI-IDSS system is strictly a tool/telemetry component — never `R` or `A`.**
- **Internal IT and external vendors may hold `R` strictly for technical delivery and technical security controls (`Requirement Level 3` / Gate 1 controls), but are never `A` for any governance, legal, risk, or investment decision.**

| Pilot Role | Primary Pilot Responsibilities | Gate Accountability (`A` / `R` / `C` / `I`) | Hard Boundary |
|---|---|---|---|
| **Investment Director / IC Chair** | Sponsors the pilot; approves the **W5H1 Solution Brief**; conducts **non-binding shadow usefulness evaluation (`AT-08`)**; issues the mandatory **Day-60 Go / Scale / Revise / Kill** verdict. | **`A`** — **Gate 2** (W5H1 & Pilot Go/Scale/Revise/Kill Commercial Gate); **`I`** / Non-Binding Evaluator during Shadow Mode *(Live **Gate 5** capital/intervention authority is **not** exercised inside the non-binding pilot)* | Authority limited to commercial, capital & portfolio-intervention gates; cannot override Gate 1 Legal/Compliance data/privacy decisions. |
| **Strategy & Intelligence Advisor** | Authors the W5H1 Brief; coordinates the Days 1–30 pre-deployment baseline; executes **Gate Tier 2 HITL** epistemic & citation audits; facilitates the Red-Team Premortem (Ch. 7); logs Pilot Decision Records & KPI dashboard. | **`R`** — Coordinator across Gates 2 & 4 (and Decision Memo/Record logging); **`C`** — Gates 1 & 3 | Strictly **`R` / `C` — never `A`** on capital, pilot go/kill, or legal sign-offs. |
| **Deal / Portfolio Lead** *(with Analysts `R`)* | Provides realistic workflow inputs (or legally cleared public/synthetic packs); verifies extracted facts against primary documents; executes deterministic financial models; logs baseline vs. pilot effort. | **`A`** — **Gate 3** (Analytical Work-Product Delivery; Analysts `R`); **`C`** — Gates 2 & 4 | Never validates their own risk model or self-audits rework rates. |
| **Independent Risk / Model Validation** | Independently checks deterministic calculation tolerances (`OD-05`), citation accuracy (random 10–20% blind spot-check), red-team stress results, and override-KRI patterns. | **`A`** — **Gate 4** (Independent Risk, Validation & Override-KRI Audit); **`C`** — Gates 1 & 2 | Must remain reporting-line independent from the deal/portfolio sponsor (SR 11-7 Effective Challenge). |
| **Legal & Compliance** | Classifies data (`Data Tier 1–4`); issues explicit written **External-AI Permission** (`OD-03`, default `DENIED`) and public/synthetic dataset clearance (`OD-06`); verifies jurisdictional 4-tier regulatory boundaries; certifies post-pilot data/NDA purge (`OD-07`). | **`A`** — **Gate 1** (Privacy, External-AI Permission, NDA Purge & ACL Policy); **`C`** — Gate 2 | Sole authority to clear data usage, vendor terms, or external-AI egress—even for public-data pilots. |
| **IT / External Vendor** | Configures bounded pilot access, pre-retrieval ACLs (where applicable), freshness timestamps, and audit logging per **Requirement Level 3**; provides model/version change notices and clean export/purge execution. | **`R`** — Technical Implementation & Security Controls (Gate 1 & Requirement Level 3); **`C`** — Feasibility (Gate 2) & Telemetry (Gate 4) | May be **`R` for technical delivery**, **never `A`** for governance or investment decisions; cannot alter investment thresholds, HITL gates, or refuse replay testing. |
| **AI-IDSS System** | Performs bounded Stage 1–2 extraction, contradiction flagging, and structured drafting around deterministic outputs. | **Never `R` or `A`** *(Tool / Telemetry Only)* | Zero autonomous decision or execution authority. |

---

## 4. Data, Evidence, Access & Confidentiality Prerequisites

Complete all **Mandatory Prerequisites** during **Days 1–30 (Chapter 12 Phase 1)** before starting Day-31 field testing. **Optional Enhancements** may be deferred to Wave 2 without blocking launch.

### 4.1 Mandatory Prerequisites (Hard Go/No-Go Blockers — Chapter 12 Gate 1)
1. **Signed 1–3 Page W5H1 Solution Brief ([Template](/templates/w5h1-solution-brief)):** Approved by Investment Director (`A`, Gate 2) and reviewed by Legal (`A`, Gate 1) and Risk (`A`, Gate 4) with zero software/LLM prescriptions in Requirement Levels 1–2.
2. **Closed Firm Open Decisions (`OD-01`–`OD-07`):**
   - `OD-01`: Gate Tier 2 boundary mapped to the office's Delegated Authority Matrix.
   - `OD-02`: Relevant Investment Policy hard rules (e.g., entry mandate floor vs. operational kill trigger) documented.
   - `OD-03`: Written **External-AI Permission Policy** signed by Legal/Compliance (`A`, Gate 1) — default is **`DENIED`** for Data Tier 3/4, and explicit written clearance is required even for Data Tier 1 / synthetic tools.
   - `OD-04`: Explicit **signal freshness limits** (max data age triggering automatic `STALE / UNKNOWN` flag).
   - `OD-05`: Agreed **numeric rounding tolerances** for deterministic verification (e.g., `±0.01x` on DSCR, `±1 bps` on rates).
   - `OD-06`: **Legally cleared replay dataset** — defaulting to **Data Tier 1 (Public)** or **synthetic anonymized packs** explicitly approved in writing by Legal/Compliance (`A`, Gate 1).
   - `OD-07`: **Data retention & NDA purge verification standard** confirmed by Legal/Compliance (`A`, Gate 1).
3. **4-Tier Regulatory Check Completed (Ch. 8 & [Regulatory Landscape](/research/regulatory-and-standards-landscape)):** Legal/Compliance (`A`, Gate 1) confirms applicable **binding laws**, **binding sectoral regulations**, **regulator-issued supervisory guidance**, and **voluntary frameworks** for the pilot's jurisdiction.
4. **Deterministic Calculation Anchor Ready:** Audited spreadsheet or Layer 2 calculator designated as the sole arithmetic authority (zero LLM arithmetic).
5. **Days 1–30 Pre-Deployment Baseline Locked (Ch. 12 §2):** 30 days of current pre-pilot operations measured and recorded *before* AI-assisted outputs begin (Section 6).
6. **Least-Privilege Access Confirmed:** Named pilot user list locked; zero shared admin logins; any Data Tier 2/3 files isolated behind pre-retrieval access controls (Ch. 10).

### 4.2 Optional Enhancements (Deferrable to Wave 2)
- Automated live API feeds or webhook/CDC permission sync (manual timestamped CSV/PDF drops suffice for Days 31–60).
- Automated W3C PROV-DM lineage database or Hybrid GraphRAG entity store (structured Markdown Decision Records + source-page links suffice for Wave 1).
- Dedicated enterprise UI or automated Slack/email push notifications (structured 1-page Markdown/PDF briefs distributed on schedule suffice).
- Multi-market or multi-currency portfolio integration (start with 1 market/currency pair or 1 standardized reporting currency).

---

## 5. Practical 60-Day Pilot Plan *(Canonical Chapter 12 Timeline: Days 1–60, Leading to Days 61–90)*

```mermaid
flowchart LR
    P1["Days 1–30 (Ch. 12 Phase 1)<br/>Baseline, Readiness, W5H1,<br/>Legal Gate 1 & OD-01–07"] --> G1{"Day-30 Gate 1:<br/>All Mandatory<br/>Prereqs Closed?"}
    G1 -- "No" --> H1["Hold Day-31 Launch &<br/>Remediate Blockers"]
    G1 -- "Yes" --> P2A["Days 31–38 (Ch. 12 Phase 2)<br/>Stage A: Replay, Negative<br/>Tests & Premortem"]
    P2A --> P2B["Days 39–55 (Ch. 12 Phase 2)<br/>Stage B: Non-Binding<br/>Shadow Mode (3–5 Cycles*)"]
    P2B --> P2C["Days 56–60 (Ch. 12 Phase 2)<br/>Independent Risk Audit &<br/>AT-08 Executive Review"]
    P2C --> D60{"Day-60 Gate 2 Verdict<br/>(Investment Director A)"}
    D60 -- "Go / Scale" --> P3["Days 61–90 (Ch. 12 Phase 3)<br/>Operationalization &<br/>Living Governance"]
    D60 -- "Revise (Max 1x)" --> R30["Days 61–90: Bounded Calibration<br/>(Not Phase 3) → Day-90 Go/Kill"]
    D60 -- "Kill" --> K1["Clean Retirement,<br/>Purge & Post-Mortem"]
```

### Phase 1: Days 1–30 (Chapter 12 Phase 1) — Baseline, Readiness, W5H1 & Gate 1
- **Days 1–10 (STARS Diagnosis, Use-Case Lock & W5H1 Draft):** Advisor classifies office maturity (Ch. 12), confirms the single Gate Tier 2 use case and realistic cycle cadence (§2.1), and drafts the **W5H1 Solution Brief** ([Pocket Card 5](/playbook/w5h1-solution-brief-card)).
- **Days 1–30 (Mandatory 30-Day Pre-Deployment Baseline — Ch. 12 §2):** Measure 30 days of current comparable workflows (IC/review rework rate, time-to-verified-brief, provenance completeness, and EWS false-alarm rate where applicable) *before* introducing AI.
- **Days 15–30 (Explicit Gate 1 & Pre-Pilot Sign-Off):** Legal/Compliance (`A`, Gate 1) issues explicit written clearance of data classification, external-AI policy (`OD-03`), replay dataset (`OD-06`), and purge standard (`OD-07`). Risk (`A`, Gate 4) approves `OD-05` tolerances. Investment Director (`A`, Gate 2) signs the W5H1 Brief. **Hard Gate 1 Rule:** Do not begin Day-31 field testing while any mandatory prerequisite in §4.1 remains open.

### Phase 2: Days 31–60 (Chapter 12 Phase 2) — Controlled Pilot Field Test, Audit & Day-60 Gate 2 Decision
- **Days 31–38 (Stage A — Retrospective / Synthetic Replay, Negative Tests & Red-Team):**
  - Run the pilot workflow on **2–3 legally cleared historical stress episodes or synthetic deal packs** (stripped of hindsight outcomes) using [Pocket Card 3](/playbook/anti-hallucination-prompt-cheatsheet) and strict deterministic spreadsheet/Layer 2 math.
  - Independent Risk (`A`, Gate 4) verifies: (a) `AT-01` deterministic accuracy within `OD-05` tolerances, (b) `STALE / UNKNOWN` flagging on expired test files, (c) contradiction surfacing, and (d) negative access tests confirming zero unauthorized visibility.
  - Advisor and Risk run one **20-minute Red-Team Premortem** (Ch. 7) and patch prompt or template weaknesses before entering shadow mode.
- **Days 39–55 (Stage B — Non-Binding Shadow Mode):**
  - Run the workflow in parallel alongside existing human analysis with **zero binding decision authority** (no live Gate 5 execution).
  - **Cycle Realism Rule (Mandatory Day-60 Gate 2 Preserved):** Weekly or event-driven workflows execute **3–5 full cycles** across Stage A + Stage B cleanly inside Days 31–60. If the selected workflow runs on a **bi-weekly or monthly** cadence that naturally yields insufficient live cycles by Day 55, do **not** postpone the Day-60 Gate 2 decision—either (a) supplement live shadow cycles with **legally cleared replay evidence** where appropriate, or (b) issue a formal Day-60 **`REVISE`** verdict (`A`, Gate 2) and use Chapter 12's **single bounded Days 61–90 calibration iteration** rather than rushing reviews or compromising review quality.
  - **Anti-Bias & Artifact Discipline:** Analysts and Risk record their independent human view *before* reading the AI draft (Ch. 7). Every cycle produces a **1-Page Executive Brief** ([Pocket Card 2](/playbook/one-page-executive-brief)) and a logged **Pilot Decision Record** (Ch. 11). Run a 30-minute mid-shadow health check around Day 47.
- **Days 56–60 (Independent Risk Audit, AT-08 Review & Day-60 Gate 2 Decision):**
  - **Days 56–58:** Independent Risk (`A`, Gate 4) completes a random **10–20% blind citation audit**, compiles Balanced Scorecard KPIs against the **Days 1–30 baseline**, and checks override-KRI patterns. Investment Director completes the non-binding **AT-08 Executive Usefulness Review**.
  - **Days 59–60:** Investment Director (`A`, **Gate 2**) issues the formal **Day-60 Go / Scale / Revise / Kill** verdict (§8); Legal/Compliance (`A`, Gate 1) verifies any required retention/purge actions; Advisor logs lessons learned (§9).

### Phase 3 vs. Bounded `REVISE` Calibration: Days 61–90
- **Path A — Chapter 12 Phase 3 Operationalization *(Post-`GO` / `SCALE` Only)*:** Following a Day-60 **Go** or **Scale** verdict, embed the validated workflow into the standing IC/EWS calendar, assign permanent Business Owner, Technical Maintainer, and Independent Challenger roles, and activate Chapter 12's Monthly / Quarterly / Event-Driven Living Playbook Maintenance Cycle.
- **Path B — Single Bounded `REVISE` Calibration *(Not Phase 3 Operationalization)*:** Following a Day-60 **`REVISE`** verdict, keep the workflow strictly in **non-binding shadow mode** with frozen scope during Days 61–90 to resolve the specific missed operational gates or complete required live cycles, ending in a hard **Day-90 binary Go or Kill** Gate 2 vote. Operationalization begins only if Day 90 passes.

---

## 6. Baseline Metrics & Measurable Acceptance Criteria

Following Chapter 12's **Balanced Scorecard** and **Anti-Goodhart** discipline, every operational metric is anchored to the **Days 1–30 pre-deployment baseline** and judged on **decision quality and governance integrity**—never prompt counts or login frequency.

### 6.1 Mandatory Acceptance Gates (All Must Pass for "Go")

| Metric / Test ID | Operational Definition (Aligned to Ch. 12 §3) | Days 1–30 Baseline Anchor | Mandatory Pass Threshold (Day 60) | Anti-Gaming / Audit Control |
|---|---|---|---|---|
| **1. Deterministic Calculation Integrity (`AT-01`)** | Exact numerical agreement between pilot brief figures and audited deterministic model/spreadsheet outputs. | Audited reference model / spreadsheet outputs | **100% of deterministic metrics** match audited model within agreed rounding tolerances (`OD-05`); **zero LLM arithmetic**. | Verified by Independent Risk (`A`, Gate 4) on all replay & shadow cycles. |
| **2. Verified Provenance Coverage** | % of material factual claims in Advisor-cleared pilot briefs linked to primary, timestamped, non-hallucinated sources (exact doc, version, page/date). | Days 1–30 % of material claims traced to primary sources | **≥ 95% verified primary-source citations**; **0 fabricated citations** in final Advisor-cleared briefs. | Independent Risk (`A`, Gate 4) random 10–20% blind citation spot-check. |
| **3. Security, Privacy & Staleness Integrity** | Compliance with Gate 1 ACL, external-AI egress, NDA purge, and `OD-04` freshness rules. | Pre-pilot ACL & freshness policy (`OD-03`, `OD-04`, `OD-07`) | **Zero unauthorized data exposure** or unapproved external-AI egress; **100% of expired test inputs** flagged `STALE / UNKNOWN`. | Legal/Compliance (`A`, Gate 1) & Risk negative test sign-off. |
| **4. Decision Record Completeness** | % of pilot cycles with a completed Decision Record (named owner, epistemic tags, counterevidence, overrides, and Brier fields where applicable). | Days 1–30 governance documentation completeness | **100% of pilot cycles** carry a complete Pilot Decision Record. | Audited by Advisor (`R`) & Independent Risk (`A`, Gate 4). |
| **5. Net Decision-Prep Value (Rework & Time)** | **IC/Review Rework Rate** (% of briefs returned for missing evidence, unverified claims, or unmodeled downside) paired with **Time-to-Verified-Brief** (hours from intake to *citation-verified* brief, not raw draft). | Days 1–30 Rework Rate & Time-to-Verified-Brief | **No increase in rework rate** (target: measurable reduction vs. Days 1–30 baseline) **and** net positive or neutral *verified* preparation time (no hidden verification bloat). | Rework scored by IC Secretary / independent reviewer—never self-reported by sponsor. |
| **6. Meaningful Override & Challenge Health** | % of AI-assisted recommendations or flags modified/rejected by human reviewers *with documented analytical justification*. | Pre-pilot challenge/override baseline (if tracked) | Override rate sits inside a healthy band (**not ~0%** rubber-stamping and **not >80%** broken utility); every override has written rationale. | Day-60 Override-KRI audit by Independent Risk (`A`, Gate 4). |
| **7. Executive Usefulness (`AT-08`)** | Formal executive assessment of whether shadow briefs are clear, non-redundant, and actionable for committee preparation. | Baseline executive assessment of legacy briefs | Investment Director confirms pilot briefs are **clear, non-redundant, and actionable** in written `AT-08` review. | Written non-binding evaluation by Investment Director on Days 56–60. |

### 6.2 Optional Stretch Metrics (Informative Only — Not Hard Pass/Fail Blockers)
- **Early-Warning Lead Time (for EWS pilots):** Median days between first verified EWS Tier 2/3 alert and formal covenant breach, downgrade, or liquidity event, **always paired with False-Alarm Ratio** (Ch. 6 & Ch. 12) to prevent cry-wolf noise.
- **Contradiction Detection Yield (for Diligence pilots):** Count of genuine cross-document discrepancies caught earlier than legacy review, paired with analyst false-positive review time (`AT-04`).

> **Calibration Note:** Do **not** adopt generic vendor ROI claims (e.g., *"70% faster underwriting"*) as Day-60 targets. Anchor every numeric target strictly to your own **Days 1–30 pre-deployment baseline** (Ch. 12).

---

## 7. Human Review, Escalation, Override & Audit Procedures

### 7.1 Mandatory 4-Step Human Review (Defeating Rubber-Stamping)
Every shadow-mode brief follows Chapter 11's staging boundary while strictly separating **non-binding pilot evaluation** from **live Gate 5 investment authority**:
1. **Independent Human First-Pass (Ch. 7):** Before viewing AI-assisted synthesis, the analyst or reviewer writes down their own top 2–3 risks or hypotheses.
2. **Advisor Epistemic & Citation Audit (Gate Tier 2 HITL):** The Strategy Advisor (`R`) verifies that `[Fact]` items link to final signed/primary sources, deterministic numbers match Layer 2 spreadsheets, and high-VoI `Unknown`s are surfaced rather than smoothed over.
3. **Independent Risk Challenge (Gate 4):** For any material flag, red-team premortem, or threshold breach, Independent Risk (`A`, Gate 4) reviews downside assumptions without sponsor interference.
4. **Non-Binding Executive Evaluation (Pilot Shadow Review — *Not* Live Gate 5):** The Investment Director reviews the 1-page brief for usefulness (`AT-08`) and records simulated *Align / Modify / Override* feedback. **No live Gate 5 capital, credit, or portfolio-intervention authority is exercised inside the pilot.**

### 7.2 Escalation Rules During the Pilot
- **Data / Privacy Incident (Immediate Freeze):** Any suspected unauthorized data upload, cross-desk leakage, or unapproved external-AI call triggers an **immediate pilot pause** and escalation to Legal/Compliance (`A`, Gate 1) within **2 hours**.
- **Hallucination / Math Breach:** Any LLM arithmetic attempt or fabricated citation that escapes draft review is logged as a **Severity-1 Pilot Defect**, halts shadow distribution until root-caused, and triggers a template/guardrail fix.
- **Acute Real-World Stress Signal (Out-of-Band Gate 5 Escalation):** If a shadow-mode brief incidentally uncovers a genuine live portfolio or macro risk (e.g., sudden regulatory shock or liquidity drop), the Advisor escalates **outside the pilot** through the office's standard human IC / EWS channel (3-Bullet Flash Alert within 2 hours for EWS Tier 3 Red) after independent primary-source verification. Only through that live human channel may the Investment Director exercise actual **Gate 5** authority.

### 7.3 Override, Brier Forecast Applicability & Audit Trail Procedure (Ch. 11)
Whenever a human reviewer modifies or rejects a pilot recommendation or warning flag:
1. **Declare Explicitly:** Mark status as `Aligned`, `Modified`, or `Overridden` in the Pilot Decision Record.
2. **Log Rationale & Counterevidence at Decision Time:** Document the exact off-model fact or judgment justifying the override (no silent overrides).
3. **Apply the Brier-Scorable Forecast Rule Appropriately (Ch. 11 & Ch. 12 §8):**
   - **When Applicable (Forward-Looking Cycles Only):** Whenever a pilot brief makes a forward-looking risk or credit judgment, log all 4 required fields—avoiding vague labels like *"investment success"*:
     - *Falsifiable Binary Event* (e.g., *"Borrower trailing TTM DSCR stays ≥ 1.15x in the upcoming quarterly compliance filing"* — distinct from an initial `≥ 1.25x` entry mandate floor),
     - *Resolution Criteria & Source* (e.g., audited/reconciled quarterly lender compliance certificate or published financial statement),
     - *Fixed Calendar Evaluation Date* (`YYYY-MM-DD`, locked at decision time—never leave as an unanchored `"T + 6 months"`),
     - *Stated Probability* (ICD-203 Likelihood band + midpoint `p`, resolved as binary `o = 1` or `0`).
   - **When `N/A` (Pure Extraction / Contradiction Cycles):** If a pilot cycle performs strictly historical extraction or document contradiction hunting with no forward-looking probability claim, record `Brier Forecast: N/A — Descriptive/Extraction Cycle Only` rather than inventing artificial probabilities.
   - **Day-60 Scoring Boundary:** Only short-horizon binary events whose fixed calendar evaluation date falls within Days 31–60 are **Brier-scored at Day 60**. Multi-quarter or multi-year investment forecasts are **logged during the pilot for long-horizon calibration** and are **not** required to resolve by Day 60 (consistent with Ch. 12 §8's long-horizon attribution boundary).
4. **Post-Pilot Retention & Purge:** At Day 60 (or Day 90 if `REVISE` calibration is invoked), archive Pilot Decision Records and audit logs per firm retention rules; if any confidential/NDA test files were cleared under Gate 1, Legal/Compliance (`A`, Gate 1) certifies complete purge across all active and derived stores (`OD-07`).

---

## 8. Day-60 Go / Scale / Revise / Kill Decision *(Gate 2 — Commercial & Pilot Adoption)*

At **Day 60 (mandatory — never postponed by cadence extensions)**, the **Investment Director (`A`, Gate 2)**—informed by Independent Risk's audit (`A`, Gate 4), Legal/Compliance's compliance sign-off (`A`, Gate 1), and the Advisor's summary (`R`)—issues **exactly one** binding **Gate 2** verdict *(distinct from live Gate 5 capital deployment)*:

| Verdict | Criteria to Select | Mandatory Next Action |
|---|---|---|
| **1. GO (Operationalize Wave 1)** | **All 7 Mandatory Acceptance Gates (§6.1) PASS** with zero unresolved security/compliance defects and confirmed executive usefulness (`AT-08`). | Advance into **Days 61–90 Chapter 12 Phase 3 Operationalization**: embed this single Gate Tier 2 workflow into standing cadence and assign permanent Business Owner, Technical Maintainer, and Independent Challenger. |
| **2. SCALE (Controlled Wave 2 Scoping)** | **All 7 Mandatory Gates PASS** *and* the workflow ran cleanly across ≥ 4 cycles with strong repeatability and clear spare team capacity. | Advance Wave 1 into **Days 61–90 Chapter 12 Phase 3 Operationalization** **and** authorize drafting a *new* W5H1 Solution Brief for **one** adjacent workflow or desk (subject to its own Days 1–30 baseline → replay → shadow discipline; never big-bang). |
| **3. REVISE (Single Bounded Calibration — *Not* Phase 3)** | **Zero security/privacy breaches** and deterministic math passes, **but** 1–2 operational gates miss narrowly (e.g., brief format too dense, alert threshold noisy, verification overhead slightly high) **or** a slower-cadence workflow had insufficient live cycles by Day 60 even after replay pairing. | **Do not operationalize.** Freeze scope, fix root causes, and run **at most one** bounded 30-day non-binding shadow calibration iteration (**Days 61–90**) ending in a hard **Day-90 binary Go or Kill** Gate 2 vote. *(No second `REVISE` allowed—prevents pilot purgatory.)* |
| **4. KILL (Clean Retirement)** | **Any unresolved security/privacy breach**, persistent hallucination/math failure, net negative decision utility after calibration, or Investment Director judges output non-actionable. | Retire the workflow/tool cleanly; execute Legal/Compliance (`A`, Gate 1) data/NDA purge (`OD-07`); publish a 1-page blameless Post-Mortem capturing what failed. **Killing a weak pilot at Day 60 is a governance success.** |

---

## 9. Lessons-Learned & Feedback Capture

Regardless of whether the Day-60 Gate 2 verdict is **Go, Scale, Revise, or Kill**, the Strategy Advisor (`R`) completes a **1-Page Pilot Lessons-Learned Log** within 5 business days of the Gate 2 verdict and feeds verified findings into Chapter 12's **Living Playbook Maintenance Cycle**:

```markdown
# Pilot Lessons-Learned Log — [Pilot ID: PLT-YYYY-NN]
- **Pilot Use Case & Gate Tier:** [Title | Gate Tier 2] | **Data Class Used:** [Data Tier 1 / Synthetic / Cleared Tier 2–3]
- **Day-60 Gate 2 Verdict (`A` — Investment Director):** [GO / SCALE / REVISE / KILL] | **Date:** [YYYY-MM-DD]
- **1. Days 1–30 Baseline vs. Days 31–60 Pilot Summary:** [Rework rate, verified provenance %, time-to-verified-brief, override rate, AT-08 rating]
- **2. What Worked (Keep):** [Workflow steps, prompts, or Pocket Cards that delivered immediate executive clarity]
- **3. Friction & Failure Modes Observed:** [Stale data gaps, VDR formatting issues, verification bottlenecks, or bias near-misses]
- **4. Governance & RACI Reflections:** [Did Effective Challenge hold? Were Gate 1–4 handoffs and non-binding boundaries clear?]
- **5. Required Handbook / Playbook Updates (Ch. 12 Maintenance):** [Specific prompt, checklist, threshold, or template refinements]
- **6. Wave 2 Recommendation (If Any):** [Next candidate workflow—only after Wave 1 stabilizes]
```

---

## Quick Cross-References
- **Commissioning & Requirements:** [Chapter 8: W5H1 Solution Briefs](/chapters/chapter-08/) · [W5H1 Solution Brief Template](/templates/w5h1-solution-brief) · [Pocket Card 5](/playbook/w5h1-solution-brief-card)
- **Governance & Accountability:** [Chapter 11: HITL & Decision Accountability](/chapters/chapter-11/) · [Chapter 12: 90-Day Roadmap & Evaluation](/chapters/chapter-12/)
- **Boardroom Field Tools:** [Executive Pocket Playbook](/playbook/) · [Card 1: Question Bank](/playbook/ic-question-bank) · [Card 2: 1-Page Executive Brief](/playbook/one-page-executive-brief) · [Card 3: Anti-Hallucination Prompts](/playbook/anti-hallucination-prompt-cheatsheet) · [Card 4: Framing, VoI & Bayesian Card](/playbook/framing-voi-bayesian-card)
- **Technical Handover & Regulatory Context:** [Technical Reference & IT-Vendor Handover Index](/references/technical-reference-index) · [International & Asia AI Governance Landscape](/research/regulatory-and-standards-landscape)
