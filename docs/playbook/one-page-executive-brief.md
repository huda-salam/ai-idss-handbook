# Pocket Card 2: 1-Page Executive Brief Template

> **Use Case:** Compress any deal, portfolio escalation, or regional strategy decision into a single scannable brief | **Hard Rule:** Maximum **1 page (~300–450 words)** | **Backbone:** Ch. 2, Ch. 3–5, Ch. 6, Ch. 11

---

## Operating Rule

If a brief exceeds **450 words**, move detailed valuation grids, data-room excerpts, and model logs into a linked **Technical Appendix**. Never bury the decision ask, never omit `Unknown`s, and never delegate financial arithmetic to an LLM.

---

## Copy-Paste Markdown Template

```markdown
# Executive Decision Brief — [Decision Title]

- **Decision ID:** [DR-YYYY-NNN]
- **Date & Data Cut-off:** [YYYY-MM-DD HH:MM TZ] | **Oldest Material Feed:** [YYYY-MM-DD]
- **Materiality Gate:** [Gate Tier 1 HOTL / Gate Tier 2 Advisor HITL / Gate Tier 3 Investment Director / IC HITL] | **Data Class:** [Data Tier 1–4]
- **Accountable Owner (`A`):** [Single Named Human & Title]
- **Responsible Advisor (`R`):** [Name & Title]

## 1. Bottom Line (Max 2 Sentences)
[Sentence 1: Exact decision requested today and recommended option.]
[Sentence 2: Core thesis paired with ICD-203 Likelihood & Analytic Confidence—e.g., "Expected outcome is Likely (55–80%) with Moderate Confidence pending [key unknown]."]

## 2. Three Highest-Signal Facts & Indicators (`Fact` / `Evidence`)
1. **[Indicator 1]:** [Deterministic Layer 2 figure or verified fact] — *Source & Date*
2. **[Indicator 2]:** [Deterministic Layer 2 figure or verified fact] — *Source & Date*
3. **[Indicator 3]:** [Deterministic Layer 2 figure or verified fact] — *Source & Date*

## 3. Core Tension & Biggest Open Unknown (`Assumption` vs. `Unknown`)
- **Core Tension:** [Key trade-off, e.g., growth speed vs. FX/covenant downside protection.]
- **Critical Assumption:** [Single assumption whose failure breaks the thesis.]
- **Biggest Open Unknown & VoI Verdict:** [Unverified item + VoI Decision-Flip verdict: Delay to resolve / Gate via CP / Zero VoI.]

## 4. Options & Trade-Offs
| Option | Structure / Action | Deterministic Return / Coverage (Layer 2) | Primary Downside & Reversibility |
|---|---|---|---|
| **Option A (Recommended)** | [Structured / Safeguarded path] | [Metric] | [Downside; reversibility] |
| **Option B (Alternative)** | [Base / Unmodified or alternative path] | [Metric] | [Downside; reversibility] |
| **Option C (Defer / Pass)** | [Wait for verification or decline] | [Capital preserved] | [Opportunity cost; fully reversible] |

## 5. Recommendation, Safeguard, Kill Trigger & AI-IDSS Audit
- **Recommendation & Safeguard:** [Option chosen + binding condition precedent / hedge / reserve.]
- **Pre-Committed Kill Trigger:** [Exact measurable threshold & mandatory action if breached.]
- **AI-IDSS Pre-Vote Audit:**
  - [ ] Zero LLM arithmetic (all WACC/CRP/λ/DSCR/IRR computed in Layer 2 deterministic model)
  - [ ] Primary sources & final signed contract versions verified (no draft RAG collision)
  - [ ] Data Tier 3/4 confidentiality, external-AI permission & NDA status cleared by Legal/Compliance (`A`, Ch. 8 & 10)
  - [ ] Independent human risk view recorded before reviewing AI output (Ch. 7)
  - [ ] Single named Accountable (`A`) human owner logged in Decision Record (Ch. 11)
```

---

## Filled Composite Example `[ILLUSTRATIVE ONLY]`

> **Notice (`[ILLUSTRATIVE ONLY]`):** All figures, deal parameters, and entities below are a **synthetic composite example** demonstrating the 1-page format (~370 words). They are **not** live market quotes, real counterparties, or investment advice.

### Executive Decision Brief — Indonesia Cold-Chain Expansion (Tranche 1) `[ILLUSTRATIVE ONLY]`

- **Decision ID:** `DR-DRY-001` `[ILLUSTRATIVE ONLY]`
- **Date & Data Cut-off:** 2026-12-23 09:00 WIB | **Oldest Material Feed:** 2026-12-18 (BI FX & JIBOR curve)
- **Materiality Gate:** `Gate Tier 3` — Investment Director / IC Formal HITL Sign-Off | **Data Class:** `Data Tier 3` (Deal-Confidential)
- **Accountable Owner (`A`):** Investment Director / IC Chair, ASEAN Infrastructure & Private Credit *(or Regional Director where designated by firm DAM)*
- **Responsible Advisor (`R`):** AI-IDSS Strategy & Intelligence Advisor

#### 1. Bottom Line
Approve **Option A (Modified 60% IDR-Hedged Tranche 1)** rather than the sponsor's proposed 100% USD facility, strictly conditioned on executing the unsigned Surabaya lease addendum and independent land appraisal before financial close. Under Option A, maintaining covenant headroom over 24 months is assessed as **Likely (55–80%)** with **Moderate Confidence**, capped by two unresolved legal and governance `Unknown`s.

#### 2. Three Highest-Signal Facts & Indicators (`Fact` / `Evidence` — `[ILLUSTRATIVE ONLY]`)
1. **Joint Macro-FX Stress Break-Point (Layer 2):** Under a simultaneous **+15% USD/IDR depreciation and +200 bps rate shock**, the sponsor's 100% USD debt structure breaks debt service at **0.94x stressed DSCR** (`[ILLUSTRATIVE ONLY]`, Layer 2 model v2.4, 2026-12-22).
2. **Hedged Structure Resilience (Layer 2):** Shifting to a **60% IDR-hedged tranche** lifts stressed DSCR to **1.28x** (`[ILLUSTRATIVE ONLY]`, Layer 2 model v2.4) while trimming base-case Net IRR by 110 bps (`[ILLUSTRATIVE ONLY]`).
3. **Revenue Pass-Through Lag:** Audited anchor cold-storage contracts reprice electricity and FX pass-through semi-annually (`Fact`, signed Jakarta master leases, 2026-11-30), creating a **2-quarter margin compression lag** during sudden energy shocks (`Inference`).

#### 3. Core Tension & Biggest Open Unknown (`Assumption` vs. `Unknown`)
- **Core Tension:** Headline USD coupon savings versus severe IDR-revenue / USD-debt currency mismatch under emerging-market FX stress (Ch. 3).
- **Critical Assumption:** Top-3 anchor food-logistics tenants maintain >= 92% utilization through 2027 (`[ILLUSTRATIVE ONLY]`).
- **Biggest Open Unknowns & VoI Verdict:** (1) The **Surabaya facility lease addendum remains unsigned** (`Unknown` — *High VoI: gate via CP before close*), and (2) the **collateral land parcel appraisal involves a sponsor-related party** without an independent valuer sign-off (`Unknown` — *High VoI: gate via independent MAPPI/RICS appraisal*).

#### 4. Options & Trade-Offs `[ILLUSTRATIVE ONLY]`
| Option | Structure / Action | Layer 2 Stressed DSCR (+15% FX / +200 bps) | Primary Downside & Reversibility |
|---|---|---|---|
| **Option A (Recommended)** | 60% IDR-hedged Tranche 1 + CPs on lease & appraisal | **1.28x** `[ILLUSTRATIVE ONLY]` | Lower headline spread (-110 bps); protected downside |
| **Option B (Sponsor Proposal)** | 100% USD debt facility, unhedged | **0.94x** `[ILLUSTRATIVE ONLY]` | Immediate covenant breach under FX/rate shock; hard to unwind |
| **Option C (Defer / Pass)** | Defer IC vote 30 days until CPs clear, or pass | N/A (capital preserved) | Risk of losing allocation; fully reversible |

#### 5. Recommendation, Safeguard, Kill Trigger & AI-IDSS Audit
- **Recommendation & Safeguard:** Approve **Option A** with mandatory Conditions Precedent: (1) executed final Surabaya lease addendum, (2) independent RICS/MAPPI land valuation, and (3) 6-month Debt Service Reserve Account funded at close.
- **Pre-Committed Kill Trigger:** Freeze Tranche 2 drawdown and convene emergency IC restructuring review if **realized trailing TTM DSCR drops below 1.15x for 2 consecutive quarters** or **top-3 tenant churn exceeds 8%** (`[ILLUSTRATIVE ONLY]`). *(Threshold distinction: the `>= 1.25x` entry mandate floor tests forward/stressed DSCR before capital close, whereas the `< 1.15x` for 2 quarters kill trigger tests realized trailing DSCR post-close—set below entry floor to filter single-quarter noise, yet above `1.00x` technical default.)*
- **AI-IDSS Pre-Vote Audit:**
  - [x] Zero LLM arithmetic (stressed DSCR 0.94x / 1.28x verified in Layer 2 deterministic model)
  - [x] Primary sources & final signed contract versions checked (unsigned Surabaya addendum isolated)
  - [x] Data Tier 3 confidentiality & external-AI gate cleared by Legal/Compliance (`A`)
  - [x] Independent human risk views logged prior to viewing AI brief (Ch. 7)
  - [x] Single named Accountable (`A`) owner recorded in `DR-DRY-001` (Ch. 11)

---

## Quick Cross-Links
- [Executive Pocket Playbook Overview](/playbook/)
- [Pocket Card 1: IC & Due Diligence Question Bank](/playbook/ic-question-bank)
- [Pocket Card 3: Anti-Hallucination Prompting Cheatsheet](/playbook/anti-hallucination-prompt-cheatsheet)
- [Pocket Card 4: Strategic Framing, VoI & Bayesian Calibration](/playbook/framing-voi-bayesian-card)
- [Pocket Card 5: W5H1 Solution Brief & Vendor Evaluation](/playbook/w5h1-solution-brief-card)
