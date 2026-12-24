# Chapter 12: The 90-Day Roadmap, Evaluation & Maintenance

> **Status:** v2.0 (QA Pass — [Review 011](/reviews/review-011-chapter-11-and-release)) | **Part V — Governance, Accountability & Capability Rollout** | **Class:** **CORE**

---

## Executive Snapshot

- **Primary Question:** How should an advisor launch, evaluate, and sustain an AI-IDSS capability incrementally without stalling in pilot purgatory?
- **Core Thesis:** Most institutional AI programs fail not because models lack intelligence, but because leaders either launch unmanageable *big-bang* overhauls or drift into *pilot purgatory* — endless sandbox demos measured by vanity metrics (prompt counts, active logins) that never enter the Investment Committee (IC) cadence. A disciplined advisor diagnoses institutional maturity first, establishes a pre-deployment decision baseline, ships one narrow high-signal pilot with explicit **scale-or-kill criteria**, and sustains the handbook through event-driven maintenance.
- **Canonical Concepts Owned:** *90-Day Advisor Execution Roadmap*, *Outcome-Based Evaluation Metrics (vs. Vanity Metrics)*, *Living Playbook Maintenance Cycle*.
- **Key Authorities:** Michael Watkins (*The First 90 Days*, HBS Press 2003, `E-CH11-03`), Charles Goodhart (1975) / Marilyn Strathern (1997) / Rachel Thomas & David Uminsky (2020, `arXiv:2002.08512`, `E-CH11-01`), Robert Kaplan & David Norton (1992 *Harvard Business Review*, `E-CH11-02`), ISO/IEC 42001:2023 PDCA & NIST AI RMF 1.0 (`E-CH11-04`).

---

## 1. Evergreen Execution & Evaluation Radar

Regardless of market cycle, foundation-model generation, or Asian jurisdiction, an executive advisor must continuously monitor five evergreen execution signals to verify whether the AI-IDSS program is compounding decision quality or quietly decaying:

| Radar Dimension | What the Advisor Must Watch | Stress Signal (Red Flag) | Impact on AI-IDSS & Governance |
|---|---|---|---|
| **1. Maturity Alignment** | Fit between rollout ambition and actual data lineage, HITL staffing, and sponsor mandate (`E-CH11-03`). | Sponsor demands firm-wide autonomous memos while source data still lives in unindexed spreadsheets. | Forces premature deployment; halt scope expansion and complete Days 1–30 data audit (Ch. 10). |
| **2. Cadence Integration** | Whether AI-IDSS outputs actually enter live IC memos, EWS alerts, and Decision Records. | Pilot runs in a parallel sandbox for >60 days without ever informing a real committee agenda. | Classic *pilot purgatory*; invoke Day-60 kill-or-promote gate immediately. |
| **3. Metric Integrity (Goodhart Risk)** | Ratio of outcome-linked decision metrics to raw usage/activity metrics (`E-CH11-01`). | Teams celebrate rising prompt volume while IC memo rework rates and blind-spot misses stay flat. | Metric gaming has decoupled activity from value; replace usage targets with balanced outcome KPIs. |
| **4. Guardrail Freshness** | Elapsed time since last prompt/model audit, RBAC review, and regulatory mapping (`E-CH11-04`). | Foundation model silently updates or MAS/OJK/HKMA issues new guidance with no playbook revision. | Silent compliance and drift exposure; trigger event-driven playbook maintenance cycle. |
| **5. Challenger Vitality** | Whether human overrides and red-team premortems remain active after 6+ months (Ch. 7 & 11). | Override rate drops near 0% and Decision Records turn into identical copy-paste rubber stamps. | Automation complacency has set in; restore blind first-pass IC reviews (Ch. 7). |

---

## 2. Maturity Diagnosis & The 90-Day Phased Roadmap

Michael Watkins's *The First 90 Days* (`E-CH11-03`) demonstrates that executive transitions fail when leaders impose a uniform playbook without diagnosing institutional reality. Before proposing a single AI workflow, the advisor classifies the regional office using Watkins's **STARS** lens:

- **Start-up:** No existing AI-IDSS, fragmented data rooms, informal IC memos. *Priority:* Build foundational data hygiene (Ch. 10) and one narrow Gate Tier 2 workflow before touching Gate Tier 3 capital decisions.
- **Turnaround:** A prior vendor AI tool failed, hallucinated in front of the Investment Director, or triggered a compliance freeze. *Priority:* Audit failure root causes, lock down RBAC and epistemic labeling (Ch. 2, Ch. 10), and rebuild trust through verifiable provenance.
- **Realignment:** Existing BI dashboards and analysts work well, but regional cross-border risks (macro/FX/regulatory) are surfacing too late. *Priority:* Wire an Early Warning System (Ch. 6) into existing portfolio reviews rather than replacing core underwriting tools.
- **Sustaining Success / Accelerated Growth:** Mature data warehouse and disciplined IC already exist. *Priority:* Compress the Days 1–30 audit and focus on scaling red-team premortems (Ch. 7) and multi-market coverage across Asia.

### The 3-Phase 90-Day Execution Sequence

```mermaid
flowchart LR
    P1["Phase 1: Days 1–30<br/>Audit, Baseline, W5H1 Brief & OD-01–07"] --> G1{"Gate 1:<br/>W5H1 Signed, OD-01–07 Closed<br/>& Baseline Locked?"}
    G1 -- "Yes" --> P2["Phase 2: Days 31–60<br/>Narrow High-Signal Pilot"]
    G1 -- "No" --> R1["Remediate Data/Legal/RBAC<br/>or Narrow Scope"]
    P2 --> G2{"Gate 2 (Day 60):<br/>Scale, Iterate,<br/>or Kill?"}
    G2 -- "Clears KPIs" --> P3["Phase 3: Days 61–90<br/>Live IC Cadence & Living Governance"]
    G2 -- "Fails KPIs" --> K1["Retire Pilot Cleanly<br/>& Log Post-Mortem"]
```

#### Phase 1 (Days 1–30): Audit, Baseline, W5H1 Brief & Pre-Pilot Sign-Off
1. **Negotiate the Mandate (Ch. 1 & Ch. 11):** Align explicitly with the Investment Director (`A` for commercial/capital/portfolio-intervention decisions) and Legal/Compliance (`A` for privacy, external-AI permission & NDA purge) on gate-separated Decision Rights RACI (Ch. 8 & Ch. 11).
2. **Inventory Data & 4-Tier Regulatory Boundaries (Ch. 8 & Ch. 10):** Map confidential/stale data sources and distinguish applicable **binding laws** (e.g., Indonesia's pre-existing UU PDP binding since 17 Oct 2024 + secondary-reported implementing PP 33/2026 effective 6 months post-promulgation, Singapore PDPA, South Korea AI Basic Act Act No. 20676 eff. 22 Jan 2026 where Art. 4(1)/Art. 2(4)(g) triggers apply, China PIPL/CAC), **binding sectoral regulations** (e.g., POJK 11/2022 commercial-bank IT governance), **regulator-issued supervisory guidance** (OJK Apr 2025, MAS FEAT, HKMA ART), and **voluntary frameworks** via [International & Asia AI Governance Landscape](/research/regulatory-and-standards-landscape).
3. **Lock the Pre-Deployment Baseline (`E-CH11-02`):** Following Kaplan & Norton's baseline-before-target rule, measure 30 days of *current* IC operations before introducing AI: average memo turnaround time, IC rework/clarification cycles, EWS false-alarm rate, and completeness of risk documentation. Without a baseline, post-launch ROI claims are unfalsifiable.
4. **Select One Narrow High-Signal Pilot & Sign the W5H1 Solution Brief (Ch. 8):** Choose a medium-frequency, bounded-risk (Gate Tier 2) workflow — such as automated covenant-headroom extraction for monthly portfolio monitoring (Ch. 5) or structured country-macro stress briefs (Ch. 3) — rather than an irreversible Gate Tier 3 deal-approval engine. Before engaging IT or vendors, author and sign a technology-neutral **W5H1 Solution Brief** ([Ch. 8](/chapters/chapter-08/), [W5H1 Template](/templates/w5h1-solution-brief), [Pocket Card 5](/playbook/w5h1-solution-brief-card)) and formally close firm-specific **Open Decisions (`OD-01`–`OD-07`)** (Delegated Authority Matrix mapping, IPS hard rules, External-AI Permission Policy, freshness limits, numeric rounding tolerances, legally cleared replay cases, and NDA purge standards per [`references/technical-reference-index.md`](/references/technical-reference-index)).

#### Phase 2 (Days 31–60): Narrow High-Signal Pilot & Guardrails
1. **Deploy Inside the Real Workflow (Not a Toy Sandbox):** Run the pilot on live deals or portfolio companies in *shadow-then-assisted* mode alongside existing analysts for 3–5 full committee cycles.
2. **Enforce Epistemic & HITL Discipline from Day 1 (Ch. 2, Ch. 6, Ch. 11):** Require every AI-assisted brief to separate `[Fact]`, `[Assumption]`, `[Inference]`, and `[Unknown]`, link primary citations, and attach a lightweight Decision Record.
3. **Run One Red-Team Premortem (Ch. 7):** Before presenting pilot outputs to the full IC, subject the workflow to a 20-minute red-team stress test to expose hallucination, data-freshness, or prompt-injection flaws.
4. **Enforce the Day-60 Scale-or-Kill Gate:** Evaluate the pilot strictly against pre-agreed exit criteria:
   - **Promote to Phase 3** if provenance accuracy, analyst time-to-verified-brief, and IC utility clear target thresholds with zero unmitigated security/compliance breaches.
   - **Iterate (max 30 days)** if technical accuracy is solid but memo format or alert thresholds need calibration.
   - **Kill Cleanly** if the workflow fails to outperform the baseline after one calibration cycle or creates net verification overhead. Killing a weak pilot early is a governance success — it prevents *pilot purgatory*.

#### Phase 3 (Days 61–90): Operational IC Cadence & Scale Readiness
1. **Institutionalize the Cadence:** Embed the validated workflow into the standing IC calendar, EWS escalation matrix (Ch. 6), and quarterly SR 11-7 / MAS FEAT / OJK governance review (Ch. 11).
2. **Codify Ownership & Training:** Assign a named business owner, technical maintainer, and independent challenger for each active module; onboard analysts on automation-bias defenses (Ch. 7).
3. **Sequence Wave 2 Only After Wave 1 Stabilizes:** Expand to adjacent regional portfolios or asset classes one workflow at a time, reusing the same baseline → pilot → gate discipline.

---

## 3. Outcome-Based Evaluation vs. Vanity Metrics

A pervasive mistake in executive AI programs is measuring **activity** instead of **decision quality**. Counting daily prompts, active user seats, or token consumption tells leadership nothing about whether capital allocation improved.

### Goodhart's Law & The Four AI Metric-Gaming Failure Modes

Marilyn Strathern's (1997) canonical restatement of Goodhart's Law warns: *"When a measure becomes a target, it ceases to be a good measure"* (`E-CH11-01`). Thomas & Uminsky (2020, `arXiv:2002.08512`) and Manheim & Garrabrant (2019) demonstrate that optimizing proxy metrics in AI systems systematically breaks down through four distinct mechanisms:

| Goodhart Failure Mode | How It Manifests in an AI-IDSS | Advisor Countermeasure |
|---|---|---|
| **Regressional Goodhart** | Selecting the top-scoring AI deal screen captures statistical noise alongside true signal. | Require out-of-sample backtesting and primary-source underwriting checks (Ch. 4). |
| **Extremal Goodhart** | Pushing a proxy to extremes (e.g., maximizing alert sensitivity to 99% recall) destroys the system via cry-wolf alert fatigue (Ch. 6). | Pair recall metrics with precision / false-alarm ceilings and tiered alert caps. |
| **Causal Goodhart** | Intervening on a correlated proxy (e.g., mandating 10 AI prompts per analyst per day) adds busywork without improving IC judgment. | Ban usage quotas; evaluate verified decision-memo quality and rework reduction. |
| **Adversarial Goodhart** | Deal sponsors game model inputs or prompt phrasing to obtain a favorable AI risk rating for a preferred deal. | Enforce independent challenger validation (Ch. 11) and blind red-team reviews (Ch. 7). |

### Balanced Scorecard: Outcome KPI Template

Following Kaplan & Norton's Balanced Scorecard (`E-CH11-02`), the advisor maintains a compact dashboard (6–8 metrics maximum) pairing **Leading Operational Drivers** with **Lagging Decision Outcomes** and **Governance Guardrails**, always anchored to the Days 1–30 baseline:

| Perspective | Metric Name | Type | What It Measures (Operational Definition) | Anti-Gaming Guardrail |
|---|---|---|---|---|
| **Decision Quality** | **IC Memo Rework Rate** | Lagging Outcome | % of IC memos sent back for missing evidence, unverified claims, or unmodeled downside scenarios. | Audited by IC Secretary / independent reviewer, not self-reported by deal sponsor. |
| **Risk Detection** | **Early-Warning Lead Time** | Lagging Outcome | Median days between first verified EWS Tier 2/3 alert and formal covenant breach, downgrade, or liquidity event. | Paired with **False-Alarm Ratio** (Ch. 6) so teams cannot inflate lead time by flooding noisy alerts. |
| **Epistemic Integrity** | **Verified Provenance Coverage** | Leading Driver | % of material factual claims in AI-assisted memos linked to primary, timestamped, non-hallucinated sources. | Spot-checked monthly via random 10% red-team citation audit. |
| **Governance & HITL** | **Decision Record Completeness** | Leading Driver | % of Gate Tier 2/3 AI-assisted decisions with logged human owner, assumptions, override rationale, and kill triggers (Ch. 11). | Audited quarterly against compliance checklist (ISO 42001 / MAS / OJK). |
| **Calibration & Bias** | **Meaningful Override Rate** | Guardrail | % of AI recommendations modified or rejected by human reviewers *with documented analytical justification*. | Flag both extremes: near-0% signals automation bias; >80% signals broken model utility. |
| **Cycle Efficiency** | **Time-to-Verified-Brief** | Leading Driver | Hours from request intake to *citation-verified* executive brief (not raw first draft). | Never tracked without Rework Rate and Provenance Coverage to prevent speed-over-accuracy gaming. |

> **Evidence Boundary Note:** Targets for each KPI must be calibrated to your office's own Days 1–30 baseline. Avoid adopting generic vendor promises (e.g., *"70% faster underwriting"*) as contractual KPIs (`E-CH11-02`, `EV-CH11`).

---

## 4. The Living Playbook Maintenance Cycle

An AI-IDSS handbook written once and shelved becomes dangerous within two quarters. Foundation models update silently, Asian macro regimes shift, and regional regulators tighten AI governance rules. Aligning with **ISO/IEC 42001:2023 (PDCA)**, **NIST AI RMF 1.0**, and Book OS `core/governance.md` (`E-CH11-04`), the advisor operates a **dual-cadence maintenance cycle**:

### A. Scheduled Governance Reviews (Time-Driven)
- **Monthly (30 min — Operational Health):** Review EWS false-alarm ratios, data-feed freshness logs, and spot-check 10% of Decision Record citations.
- **Quarterly (90 min — Committee & Model Audit):** Present the Balanced Outcome KPI dashboard to the Investment Director and Risk Lead; audit override rates for automation bias; review vendor model version changes and RBAC permissions.
- **Annually (Full Playbook Refresh):** Re-verify the regulatory landscape (OJK, MAS, HKMA, FSA/METI, Korea, China, EU AI Act), re-validate macro/micro radar weights, and retire obsolete workflows.

### B. Event-Driven Maintenance Triggers (Immediate Action)
Do **not** wait for the quarterly review when any of the following four events occurs:

1. **Model or Concept Drift Trigger (Ch. 7):** Out-of-sample error breaches tolerance, or a foundation-model provider deprecates/updates a model checkpoint. *Action:* Freeze automated scoring, run regression benchmarks, and update prompt/model cards.
2. **Macro or Sector Regime Shift Trigger (Ch. 3, Ch. 7):** Central-bank policy shock, sovereign rating action, currency crisis, or sudden regulatory overhaul in a core Asian market. *Action:* Re-test portfolio stress assumptions and suspend historical correlation defaults.
3. **Regulatory or Compliance Update Trigger (Ch. 10, Ch. 11):** New binding law, sectoral regulation, or regulator-issued supervisory circular (see [Regulatory Landscape](/research/regulatory-and-standards-landscape)). *Action:* Map delta against current data-residency, audit-trail, and HITL controls within 15 business days with Legal/Compliance (`A`).
4. **Post-Mortem / Near-Miss Trigger (Ch. 11, Ch. 7):** A realized investment loss, missed covenant breach, or severe AI hallucination caught late in IC review. *Action:* Log a root-cause Decision Record amendment and update the relevant chapter checklist so the failure cannot recur.

---

## 5. Composite Illustrative Scenario: Escaping Pilot Purgatory

*(Note: All figures and entities below are composite illustrations designed to show the 90-day mechanism in practice.)*

**Context:** A Southeast Asian multi-strategy regional office (*Turnaround* STARS profile) previously spent six months on a vendor-led generative AI "deal copilot." Usage dashboards boasted 400+ prompts/week, yet the Investment Director ignored its outputs because an early memo fabricated a borrower's EBITDA covenant threshold.

- **Days 1–30 (Audit & Baseline):** The newly appointed AI-IDSS Advisor halts broad expansion, audits the failure (ungrounded RAG chunking of PDF footnotes + zero RBAC separation), and logs a 30-day baseline: monthly portfolio credit memos average 14 analyst hours with a 35% IC rework rate due to missing FX-sensitivity checks.
- **Days 31–60 (Narrow High-Signal Pilot):** Instead of rebuilding a full deal copilot, the advisor launches a single Gate Tier 2 pilot: *Monthly Covenant & FX-Headroom Extraction* across 12 portfolio companies, enforcing mandatory primary-source page citations, `[Fact]/[Assumption]` tags, and a 1-page Decision Record. At Day 60, the pilot clears its gate: citation provenance hits 98% (audited), time-to-verified-brief drops from 14 to 7.5 hours, and IC rework drops from 35% to 12% across four committee cycles.
- **Days 61–90 (Cadence & Living Governance):** The Investment Director formally adopts the workflow into the standing monthly portfolio review. A parallel experimental "automated valuation commentary" pilot that failed to beat analyst verification speed is **killed cleanly at Day 60** rather than kept alive as a vanity demo. Quarterly event-driven maintenance is wired into the office's risk calendar.

---

## 6. Trade-Offs, Failure Modes & Strong Counterargument

### Strong Counterargument: *"Why not execute a big-bang firm-wide AI transformation?"*
**The Case For Big-Bang:** Impatient sponsors or board members sometimes argue that incremental 90-day pilots move too slowly, risk losing competitive edge to faster peers, and fail to justify enterprise platform licensing costs unless every desk adopts AI simultaneously.

**Advisor Rebuttal & Boundary:** A big-bang rollout only succeeds when an institution *already* possesses clean, unified data lineage, mature model risk governance, and high analytical standardization (*Sustaining Success* STARS profile — where Phase 1 can indeed be compressed). For the vast majority of regional investment offices operating across heterogeneous Asian markets, currencies, and legal systems, big-bang deployment multiplies unverified hallucinations across every committee simultaneously, triggering a trust collapse (*Turnaround* failure) that sets adoption back 12–24 months.

### Core Failure Modes to Guard Against
1. **Pilot Purgatory:** Running perpetual "Phase 2" proofs-of-concept with no Day-60 kill-or-promote authority. *Fix:* Pre-commit to a binary Day-60 gate signed by the Investment Director.
2. **Vanity-Metric Theater:** Reporting prompt counts or tool logins to senior management while decision quality stagnates (`E-CH11-01`). *Fix:* Report only Balanced Outcome KPIs tied to verified baselines.
3. **Playbook Ossification:** Treating this handbook and its guardrails as a static PDF rather than a versioned operating system (`E-CH11-04`). *Fix:* Tie playbook revisions directly to the four event-driven triggers.

---

## 7. Advisor Action Protocol: The 90-Day Launch Checklist

### Phase 1: Days 1–30 (Audit, Baseline & Alignment)
- [ ] Classify regional office maturity using the **STARS** diagnosis (`E-CH11-03`).
- [ ] Sign off on the **Decision Rights RACI** and Gate Tier 1/2/3 materiality boundaries with the Investment Director (Ch. 11).
- [ ] Complete **Data Classification & 4-Tier Cross-Border Regulatory Audit** (Ch. 8 & Ch. 10; see [Regulatory Landscape](/research/regulatory-and-standards-landscape)).
- [ ] Lock the **30-Day Pre-Deployment Baseline** (IC rework rate, EWS false-alarm rate, time-to-verified-brief).
- [ ] Select **one narrow Gate Tier 2 pilot**, sign its **W5H1 Solution Brief** ([Ch. 8](/chapters/chapter-08/) / [Template](/templates/w5h1-solution-brief)), formally close firm-specific **Open Decisions (`OD-01`–`OD-07`)**, and pre-publish its **Day-60 Scale-or-Kill Criteria**.

### Phase 2: Days 31–60 (Narrow High-Signal Pilot & Guardrails)
- [ ] Run the pilot on live committee inputs for **3–5 full decision cycles**.
- [ ] Enforce mandatory **Epistemic Tagging** (`Fact / Assumption / Inference / Unknown`) and primary citations (Ch. 2, Ch. 6).
- [ ] Attach a **Decision Record** to every pilot output (Ch. 11).
- [ ] Conduct at least one **20-Minute Red-Team Premortem** before full IC presentation (Ch. 7).
- [ ] Execute the **Day-60 Gate**: Promote, Iterate (once), or Kill cleanly.

### Phase 3: Days 61–90 (Operational Cadence & Living Governance)
- [ ] Integrate the promoted workflow into the standing **IC & EWS Calendar** (Ch. 6).
- [ ] Publish the first **Balanced Outcome KPI Dashboard** comparing pilot outcomes against the Days 1–30 baseline.
- [ ] Assign named **Business Owner, Technical Maintainer, and Independent Challenger** roles.
- [ ] Activate the **Monthly / Quarterly / Event-Driven Maintenance Schedule** (`E-CH11-04`).
- [ ] Scope Wave 2 only after Wave 1 clears two consecutive stable operational cycles.

---

## 8. Evidence Boundaries, Open Unknowns & Cross-References

### Open Unknowns (*And How Your Office Can Know Them*)
- **Universal AI-IDSS Cost & Payback Benchmarks (`Unknown`):** Software, data-engineering, and compliance costs vary drastically across Asian fund sizes and asset classes. *How to know it:* track internal hours saved, rework avoided, and direct licensing/audit spend against your Days 1–30 baseline.
- **Long-Horizon Attribution to Realized Fund IRR / MOIC (`Unknown`):** Because private-market and infrastructure investments take 3–7 years to realize, attributing realized IRR directly to AI-IDSS in Year 1 is epistemically invalid. *How to know it:* evaluate Year 1 on validated leading decision-quality indicators (rework, provenance, early-warning lead time) while logging Decision Records for multi-year attribution.

### Cross-References
- **Previous Chapter:** [Chapter 11 — Human-in-the-Loop & Decision Accountability](/chapters/chapter-11/)
- **Full Handbook Integration:** [Ch. 1 — Mandate](/chapters/chapter-01/) | [Ch. 2 — Epistemic Discipline](/chapters/chapter-02/) | [Ch. 3 — Macro-Micro Signals](/chapters/chapter-03/) | [Ch. 6 — Memos & EWS](/chapters/chapter-06/) | [Ch. 7 — Red-Teaming & Bias](/chapters/chapter-07/) | [Ch. 8 — W5H1 Solution Briefs](/chapters/chapter-08/) | [Ch. 10 — Data & Security](/chapters/chapter-10/) | [Ch. 11 — HITL & Accountability](/chapters/chapter-11/)
- **Supporting Technical Handover:** [Technical Reference & IT-Vendor Handover Index](/references/technical-reference-index)
- **Evidence Log:** [Chapter 11 Evidence Review](/research/chapter-11-evidence)
- **Architecture & Release Record:** [ADR 0004 — 12-Chapter Architecture](/decisions/0004-executive-first-12-chapter-architecture) | [Release v2.0](/releases/release-v2.0)
