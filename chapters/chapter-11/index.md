# Chapter 11: Human-in-the-Loop & Decision Accountability

> **Status:** v3.0 (v2.0 Academic Deepening — [ADR 0003](/decisions/0003-v2-academic-and-decision-science-deepening): adds Calibrated Decision Record with Brier-Score & PROV-DM Fields, Override Value-Add Tracking & Official SR 11-7 Source) | **Part V — Governance, Accountability & Capability Rollout** | **Class:** **CORE**

---

## 1. Executive Snapshot

- **Core Question:** Where must human control gates sit inside an AI-IDSS workflow, and how should approvals, challenges, and overrides be documented?
- **Core Mechanism:** Human oversight must scale with **materiality and irreversibility**, mapped cleanly across the four stages of human–automation interaction (`E-CH09-01`): high auditable automation in **information acquisition and analysis** (Stages 1–2), paired with strict human authority in **decision selection and capital execution** (Stages 3–4). Crucially, nominal *"a human clicked approve"* workflows fail into **rubber-stamping** (`E-CH09-02`) unless backed by **Effective Challenge** (`E-CH09-03`), explicit **Decision Rights (RACI)**, and immutable **Decision Records**.
- **Executive Takeaway:** An AI system—or an external AI vendor—is **never** the Accountable (`A`) owner of a capital or risk decision. When an **Investment Director / IC Chair** approves or overrides an AI-IDSS recommendation, institutional safety depends on recording **who decided, what evidence and counterevidence existed at decision time, and why any AI warning was overridden**.

::: tip Evidence Boundary
Human–automation staging is grounded in Parasuraman, Sheridan & Wickens (2000, *IEEE Transactions on Systems, Man, and Cybernetics*, `E-CH09-01`); structural critiques of rubber-stamp human oversight are grounded in Green (2022, *Computer Law & Security Review*, `E-CH09-02`); institutional Effective Challenge, non-transferable senior accountability, and override-KRI tracking are grounded in Federal Reserve SR 11-7 (`E-CH09-03`) alongside Asian supervisory expectations (MAS FEAT, Indonesia OJK 2025, HKMA ART, Japan METI/FSA in [Regulatory Landscape](/research/regulatory-and-standards-landscape)). Firm-specific currency thresholds and binding fiduciary law remain `Unknown` and require alignment with your Delegated Authority Matrix and General Counsel.
:::

---

## 2. The Evergreen Governance Radar: What You Must Watch

| Accountability Lens | What You Must Watch (Time-Independent) | Red Flag (Governance Failure) | Required Advisor Control |
|---|---|---|---|
| **Human Authority Boundary** | Named human Accountable (`A`) owner for every Gate Tier 2–3 capital or risk decision | "The model/vendor recommended it" cited in post-mortems; missing named owner | Enforce AI-IDSS RACI Matrix (§4) — AI & vendors are never `A` |
| **Effective Challenge vs. Rubber-Stamp** | Review time spent, counterevidence examined, independent validation separation | 30-second one-click approvals; deal sponsor also validates own AI model | Enforce **Effective Challenge** (`E-CH09-03`) & mandatory counterevidence block |
| **Override Discipline** | Logged rationale, supporting evidence, and quarterly override-frequency KRI | **Silent overrides** (ignoring red flags off the record) or chronic unexamined override spikes | Enforce **Override Protocol & Decision Record** (§5) |
| **Delegated Automation Tiering** | Alignment between decision irreversibility/materiality and HITL vs. HOTL tier | Full automation on illiquid deals, or manual sign-off on trivial news tags | Enforce **3-Tier HITL Gate Model** (§3.2) |

---

## 3. Designing Real HITL: Staging Automation & Defeating Rubber-Stamping

### 3.1 Four Stages of Human–Automation Interaction (Parasuraman, Sheridan & Wickens, 2000)
Automation is not an all-or-nothing toggle. **Parasuraman, Sheridan & Wickens (2000)** (`E-CH09-01`) decompose human–machine workflows into **four distinct stages**:
1. **Information Acquisition** (Layer 1 feeds, VDR ingestion, regulatory gazette scraping) → *High automation safe when freshness & ACLs are verified (Ch. 10).*
2. **Information Analysis** (Layer 2 deterministic CRP/$\lambda$, DCF/DSCR, Z''-Score, RAG contradiction hunting) → *High automation safe when math is deterministic and citations are traceable (Ch. 9, Ch. 3–5).*
3. **Decision & Action Selection** (Choosing between *Approve / Re-Price / Restructure / Pass* in Ch. 6) → *Must remain Human-Owned at material stakes.*
4. **Action Implementation** (Capital disbursement, covenant waiver, trade execution, external communication) → *Strictly gated by formal human sign-off and dual-control execution.*

### 3.2 Why Ceremonial HITL Fails (Ben Green, 2022) & The 3-Tier Gate Model
In a landmark review of 40 algorithmic-oversight policies, **Ben Green (2022)** (`E-CH09-02`) demonstrated that simply inserting a human approval click fails in two ways: humans struggle to catch hidden algorithmic flaws (producing **rubber-stamping**), and ceremonial human sign-off creates an **illusion of safety** that lets institutions shirk accountability.

To make human oversight real rather than theatrical, pair **SR 11-7 Effective Challenge** (`E-CH09-03`)—reviewers with competence, dedicated time, and independence from deal sponsors—with a **3-Tier Decision Materiality / HITL Gate Model (`Gate Tier 1`–`Gate Tier 3`)** *(distinct from the 4-level **Data Confidentiality Tiers** `Data Tier 1`–`Data Tier 4` in Chapter 10)*:

| Decision Materiality / HITL Gate | Oversight Mode | Scope (Materiality & Irreversibility) | Required Human Control |
|---|---|---|---|
| **Gate Tier 1 — Monitored Automation** | **Human-on-the-Loop (HOTL)** | Low-risk, reversible information tasks (public-news tagging, macro feed ingestion, routine peer-table refresh) | Automated execution with periodic sampling audit & drift monitoring (Ch. 10) |
| **Gate Tier 2 — Advisor Effective Challenge** | **Human-in-the-Loop (HITL)** | Medium-materiality analytical outputs (deal screening shortlists, Amber EWS portfolio reviews, valuation stress updates) | **Advisor** independently audits lineage, assumptions, and counterevidence before forwarding to leadership |
| **Gate Tier 3 — Executive / IC Sign-Off** | **Formal Multi-Person HITL** | High-materiality or hard-to-reverse commitments (capital deployment, covenant waivers, restructuring, exits, Red EWS escalations) | **Investment Director / IC Chair** *(or Regional Director where designated by firm governance)* formal vote after dedicated pre-read, explicit red-team challenge (Ch. 7), and logged **Decision Record** |

```mermaid
flowchart LR
    AI["AI-IDSS Stages 1–2<br/>(Acquisition & Deterministic Analysis)"] --> T1["Gate Tier 1: HOTL<br/>(Low-Risk / Reversible)<br/>Periodic Sampling Audit"]
    AI --> T2["Gate Tier 2: HITL<br/>(Medium Materiality)<br/>Advisor Effective Challenge"]
    T2 --> T3["Gate Tier 3: Multi-Person HITL<br/>(High Stakes / Hard to Reverse)<br/>Investment Director / IC Vote"]
    T3 --> DR["Immutable Decision Record<br/>(Approve / Modify / Override + Kill Triggers)"]
    DR --> KRI["Quarterly Override-KRI<br/>& Model Re-Validation Loop"]
    KRI -.-> AI
```

---

## 4. Decision Rights Matrix (Gate-Separated RACI for AI-IDSS)

Per **SR 11-7** (`E-CH09-03`), **Chapter 8** (W5H1 Commissioning), and Asian supervisory frameworks (MAS FEAT, Indonesia OJK 2025, HKMA ART, Japan METI/FSA), senior management and the board retain **non-transferable accountability** for model-supported decisions. Consistent with Chapter 8, this matrix enforces **strictly one human Accountable (`A`) per specific decision or governance gate**, explicitly separating **analytical execution** from **independent risk validation**, limiting the **Investment Director / IC Chair's `A`** to commercial, capital, and portfolio-intervention decisions, preserving **separate Legal/Compliance `A`** for privacy, external-AI permission, and NDA purge gates, and keeping the **Strategy & Intelligence Advisor strictly `R`**:

| Decision / Governance Gate | Investment Director / IC Chair | Strategy & Intelligence Advisor | Deal / Portfolio Lead | Data / AI Engineering | Independent Risk / Model Validation | Legal & Compliance | AI-IDSS System |
|---|---|---|---|---|---|---|---|
| **1. Privacy, External-AI Permission, NDA Purge & ACL Policy Gate (Ch. 8 & 10)** | `I` | `C` | `I` | `R` *(Tech Controls)* | `C` | **`A` *(Legal / Compliance)*** | *Tool Only* |
| **2. W5H1 Solution Brief & Pilot Go/Kill Commercial Gate (Ch. 8 & 12)** | **`A` *(Commercial & Adoption)*** | `R` *(Author & Coordination)* | `C` | `C` *(Feasibility)* | `C` | `C` *(Legal Gate Linked)* | *Tool Only* |
| **3. Analytical Work-Product Execution (Macro, Underwriting & Portfolio, Ch. 3–5)** | `I` | `C` *(Epistemic Review)* | **`A` *(Work-Product Delivery; Analysts `R`)*** | `C` *(Layer 2 Models)* | `I` | `I` | *Tool Only* |
| **4. Independent Risk, Model Validation & Quarterly Override-KRI Gate (Ch. 7, 9–11)** | `I` | `R` *(Coordinates Red-Team / Telemetry)* | `C` | `C` | **`A` *(Independent Risk Validation)*** | `I` | *Telemetry Only* |
| **5. Commercial, Capital & Portfolio-Intervention Decision / Override (Ch. 6 & 11)** | **`A` *(Final Capital & Intervention Owner)*** | `R` *(Decision Memo & Record Logging)* | `R` *(Execution)* | `I` | `C` *(Independent Challenge)* | `C` *(Compliance Sign-Off)* | **Never `R` or `A`** |

> **Legend:** `A` = Accountable (**strictly one named human owner per specific gate**; never AI or a vendor), `R` = Responsible (does the work), `C` = Consulted (mandatory input/challenge), `I` = Informed. Note that **Gate 3 (Analytical Execution)** and **Gate 4 (Independent Risk Validation)** are intentionally split so the team building or championing a deal never validates its own risk model (`E-CH09-03`).

**Third-Party & Vendor Accountability Rule (`E-CH09-03`):** Buying a third-party LLM, data feed, or valuation platform does **not** transfer model risk or fiduciary accountability to the vendor. Every vendor-supplied AI component remains subject to internal inventorying, independent validation, and named human `A` ownership.

---

## 5. Override Protocol & The Auditable Decision Record

Human leaders *should* override AI-IDSS recommendations whenever off-model context (promoter integrity, local political shifts, or strategic relationship value) outweighs quantitative signals. What breaks governance is not overriding the AI—it is **silent overriding** without logging the reasoning (`E-CH09-03`).

### 5.1 Four-Step Override Protocol
1. **Explicit Declaration:** The Decision Owner formally declares an override of an AI-IDSS Gate Tier 2/3 flag or deterministic model boundary.
2. **Written Rationale & Counter-Evidence:** Record the exact off-model facts, assumptions, or strategic trade-offs justifying the override *at the time of decision* (preventing hindsight rationalization).
3. **Compensating Control & Kill Trigger:** Attach a binding safeguard (e.g., smaller ticket size, tighter covenant, 90-day review gate, or explicit kill trigger per Ch. 6).
4. **Override Frequency & Value-Add as KRIs (`E-CH09-03`, `E-CH09-04`):** Track both override *frequency* and *realized override value-add* quarterly. A **0% override rate** warns of dangerous automation bias / rubber-stamping (Ch. 7); a **chronically high override rate** warns that the AI-IDSS model is miscalibrated or out of regime and requires re-validation. Comparing 12–24 month outcomes of overridden vs. aligned decisions tells leadership empirically *where* human off-model judgment beats vs. lags Layer 2 models.

### 5.2 Canonical Decision Record Template (Calibrated & PROV-DM Linked)

```markdown
# Decision Record — [ID: DR-YYYY-NNN]
- **Date & Data Cut-off:** [Timestamp] | **W3C PROV-DM Lineage ID:** [PROV-YYYY-NNN]
- **Decision Materiality Gate:** Gate Tier 2 (Advisor HITL) / Gate Tier 3 (Investment Director / IC HITL) | **Data Classification:** Data Tier 1–4 (Ch. 10)
- **Named Accountable Owner (A — Gate 5):** [Full Name & Title — default: Investment Director / IC Chair]
- **Decision Chosen:** [Exact Option Selected from Ch. 6 Memo]
- **AI-IDSS Signal / Model Output:** [Summary + Layer 2 Version + Epistemic Tags]
- **Reference Class Benchmark:** [Outside-view base rate from Reference-Class Store]
- **Brier-Scorable Forecast Specification (No Vague "Investment Success" Labels):**
  - *Falsifiable Binary Event:* [e.g., "Trailing TTM DSCR remains >= 1.15x across all 8 quarters post-close"]
  - *Resolution Criteria & Source:* [e.g., Audited/reconciled quarterly lender compliance certificates]
  - *Fixed Calendar Evaluation Date:* [YYYY-MM-DD — exact calendar date locked at decision time, e.g., 2028-12-24; convert planning horizons like "T + 24 months" into a fixed date before sign-off]
  - *Stated Probability:* [ICD-203 Likelihood band + midpoint `p`, e.g., Likely (55–80%), midpoint 0.675]
- **Override Status:** [Aligned / Modified / Overridden]
- **Rationale & Counterevidence Considered:** [Why chosen over alternatives; off-model facts if overridden]
- **Open Unknowns Accepted (with VoI Status):** [What remains Unknown, VoI triage verdict, and how it is priced/mitigated]
- **Pre-Committed Kill / Review Triggers:** [Measurable operational thresholds & review date — distinct from initial entry mandate floor]
- **Post-Vote Operational Handoff:** [If Approved: Freeze IC baseline in Layer 2 for Ch. 5 telemetry | If Passed/Closed: Trigger Legal/Compliance (`A` Gate 1) NDA Data Purge per Ch. 8 & Ch. 10]
- **Outcome Resolution & Calibration Check (Logged on Evaluation Date):** [Binary outcome `o` (`1` = event occurred, `0` = did not occur); Brier Score `(p - o)^2`; Override Value-Add]
- **Independent Risk / Challenger Sign-Off (`A` Gate 4):** [Independent Risk / Challenger Name]
- **Legal & Compliance Gate Sign-Off (`A` Gate 1 — Data Tier 3/4 Deals):** [Legal / Compliance Officer Name or N/A]
```

---

## 6. Composite Illustrative Scenario: A Disciplined Executive Override

> **Label:** *Composite Illustrative Scenario* (synthetic governance walkthrough illustrating documented override discipline).

During a regional infrastructure credit review, Layer 2 flags an **EWS Tier 2 Amber Warning** because the borrower's trailing 12-month DSCR sits at **1.18x (Illustrative)** due to a temporary one-time port closure. The **Investment Director** decides to **override the Amber pass-flag and approve a structured tranche**—but enforces the Chapter 11 protocol:
1. **Effective Challenge:** The Advisor and Risk Officer verify via port-authority records (`Fact`) that throughput has already recovered, while flagging lingering FX refinancing exposure (`Assumption`).
2. **Compensating Control:** Approval is conditioned on a **6-month Debt Service Reserve Account (DSRA)** funded at closing and a mandatory **90-day DSCR re-test**.
3. **Logged Decision Record:** All facts, counterarguments, and the 90-day kill trigger are committed to `DR-2026-014` under the **Investment Director's** name—turning an override into an auditable institutional learning asset rather than an untraceable gut call.

---

## 7. Trade-Offs, Failure Modes & The Strong Counterargument

### 7.1 Core Trade-Offs
- **Governance Rigor vs. Execution Speed:** Multi-person Gate Tier 3 reviews slow decision turnaround; reserve them strictly for material or hard-to-reverse commitments while keeping routine data tasks at Gate Tier 1 HOTL.
- **Audit Transparency vs. Psychological Safety:** Logging overrides exposes human judgment to future review; leadership must evaluate Decision Records on **Decision Quality at decision time** (Ch. 6), not hindsight punishment, or teams will hide disagreements.

### 7.2 High-Frequency Failure Modes
1. **Accountability Vacuum:** Diffusing ownership across "the committee," "the vendor," or "the AI model" so no individual owns the downside.
2. **Independence Theater (`E-CH09-03`):** Letting the deal sponsor or model builder serve as the sole "independent validator."
3. **Rubber-Stamp Fatigue (`E-CH09-02`):** Routing hundreds of minor EWS Tier 1 alerts to senior executives until they click *Approve* without reading.
4. **Silent Overrides:** Ignoring AI red flags verbally in meetings without recording rationale or compensating controls.

### 7.3 The Strong Counterargument: "Logging Overrides Creates Fear and Slows Decisive Leaders"
Senior executives sometimes resist formal Decision Records: *"If every time I use business judgment to override a model it gets logged for compliance, leaders will either stop taking smart calculated risks or blindly obey the AI to stay safe."*

**Our Response (`Judgment` grounded in `E-CH08-01` & `E-CH09-03`):** A well-governed Decision Record **protects** decisive leaders rather than trapping them. When leadership explicitly separates *Decision Quality* from *Outcome Quality*, a documented override backed by sound off-model evidence and a compensating control proves fiduciary diligence—even if an unforeseeable macro shock hits later. By contrast, undocumented overrides leave executives exposed to both regulatory scrutiny and hindsight blame.

---

## 8. Advisor Action Protocol: 6-Step Accountability Audit

1. **Check the Single `A` Owner:** Verify every Gate Tier 2/3 decision has one named human Accountable owner—never a model, vendor, or anonymous committee.
2. **Audit Stage Boundaries:** Confirm AI-IDSS automation is concentrated in Stages 1–2 (acquisition/analysis) and strictly gated in Stages 3–4 (selection/execution, `E-CH09-01`).
3. **Verify Real Effective Challenge:** Confirm the reviewer has dedicated pre-read time, raw evidence access, and reporting-line independence from deal sponsors (`E-CH09-03`).
4. **Enforce No-Silent-Overrides:** Require a completed Decision Record with rationale and compensating controls whenever leadership departs from a Gate Tier 2/3 AI warning.
5. **Track Override Rate as a KRI:** Review quarterly override frequency—investigate both suspiciously low rates (rubber-stamping) and chronically high rates (broken model).
6. **Align with Local Counsel:** Verify Decision Record retention and sign-off rules against local Asian regulatory expectations (`research/evidence/regulatory-and-standards-landscape.md`).

---

## 9. Evidence Boundaries, Open Unknowns & Cross-References

### Open Unknowns (*And How Your Office Can Know Them*)
- **Firm-Specific Capital Materiality Cutoffs (`Unknown`):** Exact thresholds separating Gate Tier 1, Gate Tier 2, and Gate Tier 3 vary by organization. *How to know it:* map your existing Delegated Authority Matrix (DAM) directly onto the 3-Tier Gate table.
- **Binding Local Fiduciary & Statutory Liability (`Unknown`):** Legal accountability rules differ across Indonesia, Singapore, Hong Kong, Japan, South Korea, and China. *How to know it:* obtain formal General Counsel sign-off on your RACI and Decision Record retention policy.

### Cross-References
- **Previous Chapter:** [Chapter 10 — Data Governance, Signal Quality & Security *(ENABLER)*](/chapters/chapter-10/)
- **Next in Learning Path:** [Chapter 12 — The 90-Day Roadmap, Evaluation & Maintenance](/chapters/chapter-12/)
- **Upstream Foundations:** [Chapter 1 — The Advisor Mandate](/chapters/chapter-01/) | [Chapter 6 — Decision Memos & Early Warning Systems](/chapters/chapter-06/) | [Chapter 7 — Red-Teaming, Failure Modes & Cognitive Bias](/chapters/chapter-07/) | [Chapter 8 — W5H1 Solution Translation](/chapters/chapter-08/)
- **Regulatory Context:** [Asia & International AI Governance Landscape](/research/regulatory-and-standards-landscape)
- **Evidence Log:** [Chapter 9 Evidence Review](/research/chapter-09-evidence)
