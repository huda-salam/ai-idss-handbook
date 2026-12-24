# Controlled Pilot Guide & Field-Test Design

> **Operational Companion to:** [Chapter 8 (W5H1 Solution Briefs)](/chapters/chapter-08/), [Chapter 11 (HITL & Accountability)](/chapters/chapter-11/), [Chapter 12 (90-Day Roadmap & Evaluation)](/chapters/chapter-12/), and the [Executive Pocket Playbook](/playbook/)  
> **Primary Audience:** Investment Director (`A` — Commercial, Capital & Pilot Go/Kill Gate) & AI-IDSS Strategy & Intelligence Advisor (`R` — Pilot Design & Coordination)  
> **Scope:** One bounded **Gate Tier 2** (medium-materiality, Advisor HITL) field test over **60 calendar days** — zero autonomous investment decisions, zero assumed access to real confidential deal data.

---

## How This Guide Connects to the Handbook

This guide does **not** introduce a new methodology or competing governance model. It operationalizes the handbook's existing architecture—**ADR-0004** (12 chapters / 5 parts), the **3-Layer Stack** (*Data → Analytics → Advisory*), the **W5H1 Solution Brief** (Ch. 8), **Gate-Separated RACI** (Ch. 8 & Ch. 11), **Epistemic Tagging** (Ch. 2), **Pocket Playbook Cards 1–5**, and **Outcome-Based Evaluation** (Ch. 12)—into a single, testable **60-day controlled pilot**.

Within Chapter 12's broader 90-day rollout, this 60-day pilot serves as the **disciplined field-test engine**: proving real decision utility on one narrow workflow before committing capital, software licenses, or standing Investment Committee (IC) adoption in Days 61–90.

---

## 1. Pilot Objectives & Scope

### 1.1 Primary Objectives
1. **Prove Decision Utility Over Baseline:** Verify whether an AI-assisted workflow measurably improves decision-preparation quality (fewer factual rework cycles, faster time-to-verified-brief, stronger risk visibility) relative to the office's pre-pilot baseline—not vanity metrics such as prompt counts or active logins (Ch. 12).
2. **Validate Epistemic & Deterministic Guardrails Under Realistic Conditions:** Confirm that **zero LLM arithmetic** holds in practice (all financial math runs in audited spreadsheets or Layer 2 deterministic models), every material `Fact` traces to a primary source, and expired/missing inputs surface as `STALE / UNKNOWN`.
3. **Stress-Test Human Governance (HITL & RACI):** Confirm that **Effective Challenge** works without rubber-stamping, that **strictly one human `A`** owns each governance gate, and that overrides are logged cleanly in a **Decision Record** (Ch. 11).
4. **Produce a Clean Day-60 Verdict:** Give the Investment Director an objective, evidence-backed **Go / Scale / Revise / Kill** decision at Day 60 so the office never drifts into *pilot purgatory*.

### 1.2 Explicit Scope Boundaries

| Dimension | **In Scope (Controlled Pilot)** | **Strictly Out of Scope (Hard Prohibition)** |
|---|---|---|
| **Decision Materiality** | **Gate Tier 2** (medium-materiality analytical & monitoring outputs reviewed by Advisor HITL before leadership use). | **Gate Tier 3** live capital disbursement, binding bid pricing, covenant waivers, or autonomous exits. |
| **Authority Mode** | **Stage A (Retrospective / Synthetic Replay)** followed by **Stage B (Non-Binding Shadow Mode)** alongside existing human workflows. | Any **Live Binding** decision authority or **autonomous investment decisions** by an AI model or vendor tool. |
| **Quantitative Logic** | Deterministic calculations in audited spreadsheets or Layer 2 engines; AI restricted to extraction, contradiction hunting, and structured drafting. | LLM-computed WACC, CRP, DSCR, IRR, MOIC, or covenant headroom via token prediction. |
| **Data Exposure** | **Data Tier 1 (Public)** and **synthetic or legally cleared anonymized datasets** by default; **Data Tier 2/3** permitted *only* after written Legal/Compliance (`A`, Gate 1) clearance. | Unapproved upload of **Data Tier 3 (Deal-Confidential)** or **Data Tier 4 (Restricted/MNPI)** files into external AI tools. |
| **Deliverables** | 1-Page Executive Briefs ([Card 2](/playbook/one-page-executive-brief)), composite EWS/monitoring alerts, contradiction logs, and pilot Decision Records (Ch. 11). | Enterprise-wide data-lake rebuilds, multi-year vendor license commitments, or bespoke software engineering before Day-60 validation. |

---

## 2. Selecting One Suitable Gate Tier 2 Use Case

Resist the temptation to pilot an ambitious *"AI deal-approval copilot."* Select **exactly one** narrow, recurring **Gate Tier 2** workflow using the six selection criteria below.

### 2.1 Mandatory vs. Optional Selection Criteria

| Criterion | **Mandatory Requirement (Must Pass)** | **Optional Enhancement (Bonus Signal)** |
|---|---|---|
| **1. Materiality & Reversibility** | Sits squarely in **Gate Tier 2** (medium materiality; reversible; informs leadership without binding capital execution). | Has a clear, natural path to support future Gate Tier 3 IC packs once proven. |
| **2. Cadence & Testability** | Recurs frequently enough to run **3–5 full decision/review cycles** inside the 60-day window (e.g., weekly or bi-weekly cycles, or 3–5 historical/synthetic deal packs). | Already has a standing meeting slot on the Investment Director's or portfolio team's calendar. |
| **3. Safe Data Availability** | Can run immediately on **Data Tier 1 (Public)** filings, macro feeds, or **synthetic / legally cleared anonymized packs** without waiting months for VDR/NDA clearances. | Existing structured baseline data (e.g., past 30 days of memo rework logs) is already tracked. |
| **4. Deterministic Verification Anchor** | All financial figures can be checked against an existing audited spreadsheet or deterministic formula within sponsor-agreed rounding tolerances (`OD-05`). | Existing reference-class benchmarks or historical stress episodes exist for replay testing. |
| **5. Pain-Point Clarity** | Addresses a concrete bottleneck recognized by the Investment Director (e.g., slow citation verification, missed macro/FX shifts, or high memo rework). | Measurable analyst hours can be tracked before and during the pilot. |
| **6. Clean Killability** | Can be retired cleanly at Day 60 with zero operational disruption to live portfolio or deal operations. | Uses modular templates ([W5H1](/templates/w5h1-solution-brief), [Card 2](/playbook/one-page-executive-brief)) reusable even if the software tool is killed. |

### 2.2 Two Handbook-Aligned Candidate Archetypes
Pick **one** of these two proven Gate Tier 2 patterns (detailed in [Chapter 8](/chapters/chapter-08/) and [Chapter 12](/chapters/chapter-12/)):
- **Candidate A — Monthly/Bi-Weekly Portfolio & Macro Early Warning Brief (aligned to `SB-EWI-001`):** Combines public macro/FX/regulatory feeds (`Data Tier 1`) with standardized operating-pack or synthetic portfolio telemetry to produce corroborated **EWS Tier 2 Amber** review briefs and deterministic DSCR/liquidity headroom checks.
- **Candidate B — Pre-IC Public-Filing & Contradiction-Hunting Triage Brief (aligned to `SB-DD-002`):** Uses public filings or legally cleared anonymized deal packs to extract verifiable claims with page citations, flag internal document contradictions, and populate a **1-Page Executive Brief** ([Pocket Card 2](/playbook/one-page-executive-brief)) for Advisor challenge.

> **Synthetic Pilot Selection Example (`[ILLUSTRATIVE ONLY]` — Zero Confidential Data Required):**  
> An ASEAN regional office selects **Candidate A (Public Macro-FX & Listed-Peer Early Warning Brief)** covering 6 publicly listed regional infrastructure comparables (`Data Tier 1` public quarterly filings + central-bank FX/rate releases). Because all inputs are public, Legal/Compliance clears the pilot in 3 days with zero NDA exposure; deterministic DSCR and FX-stress checks run in the team's existing audited Excel template, while AI-assisted extraction drafts a 1-page brief with `[Fact]/[Assumption]/[Unknown]` tags across 4 bi-weekly review cycles.

---

## 3. Roles & Responsibilities (Gate-Separated RACI)

This pilot strictly preserves the **Chapter 8 & Chapter 11 Gate-Separated RACI**: **exactly one named human holds Accountable (`A`) per governance gate**. An AI system or external vendor is **never `R` or `A`**.

| Pilot Role | Primary Pilot Responsibilities | Gate Accountability (`A` / `R` / `C` / `I`) | Hard Boundary |
|---|---|---|---|
| **Investment Director / IC Chair** | Sponsors the pilot; approves the **W5H1 Solution Brief**; evaluates executive usefulness (`AT-08`); makes the **Day-60 Go / Scale / Revise / Kill** verdict. | **`A`** — Gate 2 (W5H1 & Pilot Go/Kill) & Gate 5 (Commercial / Intervention Decisions) | Authority limited to commercial, capital & portfolio-intervention gates; cannot override Legal/Compliance data/privacy gates. |
| **Strategy & Intelligence Advisor** | Authors the W5H1 Brief; runs the 15-day baseline audit; executes daily **Gate Tier 2 HITL** epistemic & citation checks; facilitates the Red-Team Premortem (Ch. 7); logs Decision Records & KPI dashboard. | **`R`** — Coordinator across Gates 2, 4, 5; **`C`** — Gates 1 & 3 | Strictly **`R` / `C` — never `A`** on capital or legal sign-offs. |
| **Deal / Portfolio Lead** *(with Analysts `R`)* | Provides realistic workflow inputs (or synthetic/cleared packs); verifies extracted facts against primary documents; runs deterministic financial models; logs baseline vs. pilot effort. | **`A`** — Gate 3 (Analytical Work-Product Delivery; Analysts `R`); **`C`** — Gates 2 & 4 | Never validates their own risk model or self-audits rework rates. |
| **Independent Risk / Model Validation** | Independently checks deterministic calculation tolerances (`OD-05`), citation accuracy (random 10% spot-check), red-team stress results, and override-KRI patterns. | **`A`** — Gate 4 (Independent Risk, Validation & Override-KRI Audit); **`C`** — Gates 1, 2, 5 | Must remain reporting-line independent from the deal/portfolio sponsor (SR 11-7 Effective Challenge). |
| **Legal & Compliance** | Classifies data (`Data Tier 1–4`); issues written **External-AI Permission** (`OD-03`, default `DENIED`); verifies jurisdictional 4-tier regulatory boundaries; certifies post-pilot data/NDA purge (`OD-07`). | **`A`** — Gate 1 (Privacy, External-AI Permission, NDA Purge & ACL Policy); **`C`** — Gates 2 & 5 | Sole authority to clear Data Tier 2–4 usage or external-AI egress. |
| **IT / External Vendor** | Configures bounded pilot access, pre-retrieval ACLs (if applicable), freshness timestamps, and logging per **Requirement Tier 3**; provides version-change notices and clean data-export/purge mechanisms. | **`R`** — Technical Controls (Gate 1); **`C`** — Feasibility (Gate 2) & Telemetry (Gate 4) | **Never `A`**; cannot alter investment thresholds, HITL gates, or claim "proprietary black box" exemption from replay testing. |

---

## 4. Data, Evidence, Access & Confidentiality Prerequisites

Do **not** launch Day 16 execution until every **Mandatory Prerequisite** below is formally checked off. **Optional Enhancements** may be deferred to Wave 2 without blocking the pilot.

### 4.1 Mandatory Prerequisites (Hard Go/No-Go Blockers)
1. **Signed 1–3 Page W5H1 Solution Brief ([Template](/templates/w5h1-solution-brief)):** Approved by Investment Director (`A`, Gate 2) and reviewed by Legal (`A`, Gate 1) and Risk (`A`, Gate 4) with zero software/LLM prescriptions in Tiers 1–2.
2. **Closed Firm Open Decisions (`OD-01`–`OD-07`):**
   - `OD-01`: Gate Tier 2 boundary mapped to the office's Delegated Authority Matrix.
   - `OD-02`: Relevant Investment Policy hard rules (e.g., entry mandate floor vs. operational kill trigger) documented.
   - `OD-03`: Written **External-AI Permission Policy** signed by Legal/Compliance (`A`) — default is **`DENIED`** for Data Tier 3/4.
   - `OD-04`: Explicit **signal freshness limits** (e.g., max age before automatic `STALE / UNKNOWN` flag).
   - `OD-05`: Agreed **numeric rounding tolerances** for deterministic verification (e.g., `±0.01x` on DSCR, `±1 bps` on rates).
   - `OD-06`: **Legally cleared replay dataset** — defaulting to **Data Tier 1 (Public)** or **synthetic anonymized packs** if confidential files are not cleared.
   - `OD-07`: **Data retention & NDA purge verification standard** (even if starting on synthetic/public data, confirm zero unlogged retention).
3. **4-Tier Regulatory Check Completed (Ch. 8 & [Regulatory Landscape](/research/regulatory-and-standards-landscape)):** Legal/Compliance confirms applicable **binding laws**, **binding sectoral regulations**, **regulator-issued supervisory guidance**, and **voluntary frameworks** for the pilot's jurisdiction.
4. **Deterministic Calculation Anchor Ready:** Audited spreadsheet or Layer 2 calculator designated as the sole arithmetic authority (zero LLM arithmetic).
5. **Pre-Pilot Baseline Locked:** 15–30 days of historical or current baseline metrics recorded *before* AI-assisted outputs begin (Section 6).
6. **Least-Privilege Access Confirmed:** Named pilot user list locked; zero shared admin logins; any Data Tier 2/3 files isolated behind pre-retrieval access controls (Ch. 10).

### 4.2 Optional Enhancements (Deferrable to Wave 2)
- Automated live API feeds or webhook/CDC permission sync (manual timestamped CSV/PDF drops suffice for a 60-day controlled pilot).
- Automated W3C PROV-DM lineage database or Hybrid GraphRAG entity store (structured Markdown Decision Records + source-page links suffice for Pilot Wave 1).
- Dedicated enterprise UI or automated Slack/email push notifications (structured 1-page Markdown/PDF briefs emailed on schedule suffice).
- Multi-market or multi-currency portfolio integration (start with 1 market/currency pair or 1 standardized reporting currency).

---

## 5. Practical 60-Day Pilot Execution Plan

```mermaid
flowchart LR
    W1["Phase 1: Days 1–15<br/>Scope, Baseline, W5H1 &<br/>OD-01–07 Sign-Off"] --> G0{"Pre-Pilot Gate:<br/>Mandatory Prereqs<br/>Closed?"}
    G0 -- "Yes" --> W2["Phase 2: Days 16–30<br/>Stage A Replay &<br/>Red-Team Premortem"]
    G0 -- "No" --> H1["Hold Launch &<br/>Resolve Blockers"]
    W2 --> W3["Phase 3: Days 31–50<br/>Stage B Non-Binding<br/>Shadow Mode (3–5 Cycles)"]
    W3 --> W4["Phase 4: Days 51–60<br/>Independent Audit &<br/>Day-60 Decision"]
    W4 --> D60{"Day-60 Verdict<br/>(Investment Director A)"}
    D60 --> OUT["Go / Scale /<br/>Revise / Kill"]
```

### Phase 1: Days 1–15 — Preparation, Baseline & Prerequisite Sign-Off
- **Days 1–5 (Use-Case Lock & STARS Check):** Advisor classifies office maturity (Ch. 12 STARS lens), confirms the single Gate Tier 2 use case, and drafts the **W5H1 Solution Brief** ([Pocket Card 5](/playbook/w5h1-solution-brief-card)).
- **Days 6–10 (Baseline Measurement & Legal Gate):** Capture baseline metrics from the last 3–5 comparable briefs/reviews (rework rate, time-to-verified-brief, EWS false-alarm rate if applicable). Legal/Compliance (`A`, Gate 1) closes `OD-03`, `OD-06`, and `OD-07` and approves the safe dataset (public/synthetic default).
- **Days 11–15 (Pre-Pilot Go/No-Go Check):** Investment Director (`A`, Gate 2) signs the W5H1 Brief; Risk (`A`, Gate 4) signs off on `OD-05` tolerances and replay test cases. **Hard rule:** If any mandatory prerequisite in §4.1 is open, pause and remediate—do not start Phase 2.

### Phase 2: Days 16–30 — Stage A Retrospective / Synthetic Replay & Red-Team
- **Days 16–22 (Replay Execution):** Run the pilot workflow on **2–3 historical stress episodes or synthetic deal packs** (stripped of hindsight outcomes). Enforce [Pocket Card 3](/playbook/anti-hallucination-prompt-cheatsheet) prompting rules and strict deterministic spreadsheet/Layer 2 math.
- **Days 23–26 (Negative & Security Testing):** Independent Risk (`A`, Gate 4) verifies: (a) deterministic outputs match reference fixtures within `OD-05` tolerances (`AT-01`), (b) expired test files trigger `STALE / UNKNOWN`, (c) contradictory source pages are surfaced rather than averaged, and (d) negative access tests confirm zero unauthorized visibility.
- **Days 27–30 (20-Minute Red-Team Premortem — Ch. 7):** Advisor and Risk run one structured premortem (*"Assume this pilot produced a costly misleading brief at Day 50 — how did it happen?"*) and patch template or prompt weaknesses before shadow mode.

### Phase 3: Days 31–50 — Stage B Non-Binding Shadow Mode (3–5 Cycles)
- **Parallel Execution:** Run the workflow across **3–5 real or simulated bi-weekly/weekly review cycles** alongside existing human analysis, with **zero binding authority**.
- **Anti-Bias Protocol (Ch. 7):** Analysts and Risk record their independent human view *before* reading the AI-assisted draft (preventing anchoring).
- **Mandatory Artifacts per Cycle:** Every cycle produces: (1) a **1-Page Executive Brief** ([Pocket Card 2](/playbook/one-page-executive-brief)) with `[Fact]/[Assumption]/[Inference]/[Unknown]` tags and primary citations, and (2) a logged **Pilot Decision Record** (Ch. 11) with any overrides documented.
- **Mid-Pilot Health Check (Day 40):** Advisor and Risk run a 30-minute check on citation accuracy, verification overhead, and Goodhart/rubber-stamp warning signs.

### Phase 4: Days 51–60 — Independent Evaluation & Day-60 Decision
- **Days 51–55 (Audit & Evidence Assembly):** Independent Risk (`A`, Gate 4) audits a random **10–20% citation sample**, compiles the Balanced Scorecard KPIs vs. the Phase 1 baseline, and reviews override patterns.
- **Days 56–58 (Executive Usefulness Review — `AT-08`):** Investment Director reviews the compiled shadow briefs and rates clarity, non-redundancy, and decision usefulness.
- **Days 59–60 (Day-60 Gate & Lessons Learned):** Investment Director (`A`, Gate 2) issues a formal **Go / Scale / Revise / Kill** verdict; Legal/Compliance (`A`, Gate 1) verifies any required purge/retention actions; Advisor logs lessons learned (§9).

---

## 6. Baseline Metrics & Measurable Acceptance Criteria

Following Chapter 12's **Balanced Scorecard** and **Anti-Goodhart** discipline, the pilot is judged on **decision quality and governance integrity**—never prompt counts or login frequency.

### 6.1 Mandatory Acceptance Gates (All Must Pass for "Go")

| Metric / Test ID | Baseline Anchor (Captured Days 1–15) | Mandatory Pass Threshold (Day 60) | Anti-Gaming / Audit Control |
|---|---|---|---|
| **1. Deterministic Calculation Integrity (`AT-01`)** | Audited reference model / spreadsheet outputs | **100% of deterministic metrics** match audited model within agreed rounding tolerances (`OD-05`); **zero LLM arithmetic**. | Verified by Independent Risk (`A`, Gate 4) on all replay & shadow cycles. |
| **2. Verified Provenance Coverage** | Baseline % of material claims traced to primary sources | **≥ 95% verified primary-source citations** (exact doc, version, page/date); **0 fabricated citations** in final Advisor-cleared briefs. | Independent Risk random 10–20% blind citation spot-check. |
| **3. Security, Privacy & Staleness Integrity** | Pre-pilot ACL & freshness policy (`OD-03`, `OD-04`, `OD-07`) | **Zero unauthorized data exposure** or unapproved external-AI egress; **100% of expired test inputs** flagged `STALE / UNKNOWN`. | Legal/Compliance (`A`, Gate 1) & Risk negative test sign-off. |
| **4. Decision Record Completeness** | Pre-pilot governance documentation completeness | **100% of pilot cycles** carry a complete Decision Record (named `A`, epistemic tags, counterevidence, overrides, fixed-date Brier event). | Audited by Advisor & Independent Risk. |
| **5. Net Decision-Prep Value (Rework & Time)** | Baseline **IC/Review Rework Rate** & **Time-to-Verified-Brief** | **No increase in rework rate** (target: measurable reduction vs. baseline) **and** net positive or neutral *verified* preparation time (no hidden verification bloat). | Rework scored by independent reviewer, never self-reported by sponsor. |
| **6. Meaningful Override & Challenge Health** | Pre-pilot challenge/override baseline (if tracked) | Override rate sits inside a healthy band (**not ~0%** rubber-stamping and **not >80%** broken utility); every override has written rationale. | Quarterly/Day-60 Override-KRI audit by Risk (`A`, Gate 4). |
| **7. Executive Usefulness (`AT-08`)** | Baseline executive satisfaction with legacy briefs | Investment Director (`A`) formally confirms pilot briefs are **clear, non-redundant, and actionable** for committee prep. | Written sign-off by Investment Director on Day 56–60. |

### 6.2 Optional Stretch Metrics (Informative Only — Not Hard Pass/Fail Blockers)
- **Early-Warning Lead Time (for EWS pilots):** Days of advance notice prior to a stress or covenant threshold breach, always paired with **False-Alarm Ratio** (Ch. 6) to prevent cry-wolf noise.
- **Contradiction Detection Yield (for Diligence pilots):** Count of genuine cross-document discrepancies caught earlier than legacy review, paired with analyst false-positive review time (`AT-04`).

> **Calibration Note:** Do **not** adopt generic vendor ROI claims (e.g., *"70% faster underwriting"*) as Day-60 targets. Anchor every numeric target strictly to your own Days 1–15 baseline (Ch. 12).

---

## 7. Human Review, Escalation, Override & Audit Procedures

### 7.1 Mandatory 4-Step Human Review (Defeating Rubber-Stamping)
Every shadow-mode brief follows Chapter 11's staging boundary:
1. **Independent Human First-Pass (Ch. 7):** Before viewing AI-assisted synthesis, the analyst or reviewer writes down their own top 2–3 risks or hypotheses.
2. **Advisor Epistemic & Citation Audit (Gate Tier 2 HITL):** The Strategy Advisor (`R`) verifies that `[Fact]` items link to final signed/primary sources, deterministic numbers match Layer 2 spreadsheets, and high-VoI `Unknown`s are surfaced rather than smoothed over.
3. **Independent Risk Challenge (Gate 4):** For any material flag, red-team premortem, or threshold breach, Independent Risk (`A`, Gate 4) reviews downside assumptions without sponsor interference.
4. **Executive Review (Gate 5 — Shadow Only During Pilot):** The Investment Director (`A`) reviews the 1-page brief and records whether they would *Align, Modify, or Override*—with zero binding execution during Stage B.

### 7.2 Escalation Rules During the Pilot
- **Data / Privacy Incident (Immediate Freeze):** Any suspected unauthorized data upload, cross-desk leakage, or unapproved external-AI call triggers an **immediate pilot pause** and escalation to Legal/Compliance (`A`, Gate 1) within **2 hours**.
- **Hallucination / Math Breach:** Any LLM arithmetic attempt or fabricated citation that escapes draft review is logged as a **Severity-1 Pilot Defect**, halts shadow distribution until root-caused, and triggers a template/guardrail fix.
- **Acute Real-World Stress Signal:** If a shadow-mode brief uncovers a genuine live portfolio or macro risk (e.g., sudden regulatory shock or liquidity drop), the Advisor escalates through the **standard human IC / EWS channel** (3-Bullet Flash Alert within 2 hours for EWS Tier 3 Red) after independent primary-source verification—never relying on unverified pilot output.

### 7.3 Override & Audit Trail Procedure (Ch. 11)
Whenever a human reviewer modifies or rejects a pilot recommendation or warning flag:
1. **Declare Explicitly:** Mark status as `Aligned`, `Modified`, or `Overridden` in the Pilot Decision Record.
2. **Log Rationale & Counterevidence at Decision Time:** Document the exact off-model fact or judgment justifying the override (no silent overrides).
3. **Record a Brier-Scorable Forecast (Where Applicable):** Follow Chapter 11's 4-field rule—avoid vague labels like *"investment success."* Specify:
   - *Falsifiable Binary Event* (e.g., *"Portfolio company trailing TTM DSCR stays ≥ 1.15x across the next 2 quarters"* — distinct from an initial `≥ 1.25x` entry mandate floor),
   - *Resolution Criteria & Source* (e.g., audited/reconciled quarterly compliance certificate),
   - *Fixed Calendar Evaluation Date* (`YYYY-MM-DD`, locked at decision time—never leave as an unanchored `"T + 6 months"`),
   - *Stated Probability* (ICD-203 Likelihood band + midpoint `p`, resolved as binary `o = 1` or `0`).
4. **Post-Pilot Retention & Purge:** At Day 60, archive Decision Records and audit logs per firm retention rules; if any confidential/NDA test files were cleared under Gate 1, Legal/Compliance (`A`) certifies complete purge across all active and derived stores (`OD-07`).

---

## 8. Day-60 Go / Scale / Revise / Kill Decision

At Day 60, the **Investment Director (`A`, Gate 2)**—informed by Independent Risk's audit (`A`, Gate 4), Legal/Compliance's compliance sign-off (`A`, Gate 1), and the Advisor's summary (`R`)—must select **exactly one** of four binding outcomes:

| Verdict | Criteria to Select | Mandatory Next Action |
|---|---|---|
| **1. GO (Operationalize Wave 1)** | **All 7 Mandatory Acceptance Gates (§6.1) PASS** with zero unresolved security/compliance defects and confirmed executive usefulness (`AT-08`). | Promote this single Gate Tier 2 workflow into standing monthly/bi-weekly cadence (Ch. 12 Phase 3: Days 61–90). Assign permanent Business Owner, Technical Maintainer, and Independent Challenger. |
| **2. SCALE (Controlled Wave 2 Scoping)** | **All 7 Mandatory Gates PASS** *and* the workflow ran cleanly across ≥ 4 cycles with strong repeatability and clear spare team capacity. | Operationalize Wave 1 **and** authorize drafting a *new* W5H1 Solution Brief for **one** adjacent workflow or desk (still subject to its own baseline → replay → shadow discipline; never big-bang). |
| **3. REVISE (One Bounded 30-Day Iteration)** | **Zero security/privacy breaches** and deterministic math passes, **but** 1–2 operational gates miss narrowly (e.g., brief format too dense, alert threshold noisy, or verification overhead slightly high). | Freeze scope; fix the exact root causes; run **at most one** additional 30-day shadow calibration cycle with a hard Day-90 binary **Go or Kill** vote. *(No second "Revise" allowed—prevents pilot purgatory.)* |
| **4. KILL (Clean Retirement)** | **Any unresolved security/privacy breach**, persistent hallucination/math failure, net negative decision utility after calibration, or Investment Director judges output non-actionable. | Retire the workflow/tool cleanly; execute Legal/Compliance (`A`) data/NDA purge (`OD-07`); publish a 1-page blameless Post-Mortem capturing what failed. **Killing a weak pilot at Day 60 is a governance success.** |

---

## 9. Lessons-Learned & Feedback Capture

Regardless of whether the Day-60 verdict is **Go, Scale, Revise, or Kill**, the Strategy Advisor (`R`) completes a **1-Page Pilot Lessons-Learned Log** within 5 business days of Day 60 and feeds verified findings into Chapter 12's **Living Playbook Maintenance Cycle**:

```markdown
# Pilot Lessons-Learned Log — [Pilot ID: PLT-YYYY-NN]
- **Pilot Use Case & Gate Tier:** [Title | Gate Tier 2] | **Data Class Used:** [Data Tier 1 / Synthetic / Cleared Tier 2–3]
- **Day-60 Verdict (`A` — Investment Director):** [GO / SCALE / REVISE / KILL] | **Date:** [YYYY-MM-DD]
- **1. Baseline vs. Pilot Outcome Summary:** [Rework rate, verified provenance %, time-to-verified-brief, override rate, AT-08 rating]
- **2. What Worked (Keep):** [Workflow steps, prompts, or Pocket Cards that delivered immediate executive clarity]
- **3. Friction & Failure Modes Observed:** [Stale data gaps, VDR formatting issues, verification bottlenecks, or bias near-misses]
- **4. Governance & RACI Reflections:** [Did Effective Challenge hold? Were Gate 1–5 handoffs clear and timely?]
- **5. Required Handbook / Playbook Updates (Ch. 12 Maintenance):** [Specific prompt, checklist, threshold, or template refinements]
- **6. Wave 2 Recommendation (If Any):** [Next candidate workflow—only after Wave 1 stabilizes]
```

---

## Quick Cross-References
- **Commissioning & Requirements:** [Chapter 8: W5H1 Solution Briefs](/chapters/chapter-08/) · [W5H1 Solution Brief Template](/templates/w5h1-solution-brief) · [Pocket Card 5](/playbook/w5h1-solution-brief-card)
- **Governance & Accountability:** [Chapter 11: HITL & Decision Accountability](/chapters/chapter-11/) · [Chapter 12: 90-Day Roadmap & Evaluation](/chapters/chapter-12/)
- **Boardroom Field Tools:** [Executive Pocket Playbook](/playbook/) · [Card 1: Question Bank](/playbook/ic-question-bank) · [Card 2: 1-Page Executive Brief](/playbook/one-page-executive-brief) · [Card 3: Anti-Hallucination Prompts](/playbook/anti-hallucination-prompt-cheatsheet) · [Card 4: Framing, VoI & Bayesian Card](/playbook/framing-voi-bayesian-card)
- **Technical Handover & Regulatory Context:** [Technical Reference & IT-Vendor Handover Index](/references/technical-reference-index) · [International & Asia AI Governance Landscape](/research/regulatory-and-standards-landscape)
