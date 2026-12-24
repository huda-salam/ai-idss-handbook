# Chapter 8: Translating Advisory Needs into Solution Briefs (The W5H1 Framework)

> **Part IV — Translating Advisory Needs into Solutions (W5H1 & Technical Enablers)** | **Content Class:** **CORE**  
> **Primary Question:** *How does an Investment Director or Strategy Advisor specify a required AI-IDSS capability and evaluate IT or vendor proposals without designing software code?*  
> **Status:** v1.0 (Task 17 — Full CORE Authoring per [ADR 0004](/decisions/0004-executive-first-12-chapter-architecture); paired with [W5H1 Solution Brief Template](/templates/w5h1-solution-brief), [Pocket Card 5](/playbook/w5h1-solution-brief-card), and [W5H1 Evidence Log](/research/w5h1-solution-translation-evidence))

---

## Executive Snapshot

If you have 60 seconds before commissioning an internal IT team, external vendor, or AI solution provider, lock in three rules:

1. **Define, evaluate, and govern the solution — never code the solution.** An Investment Director or Strategy Advisor should never specify programming languages, vector databases, or API schemas. Your job is to define the exact investment decision, required intelligence behaviors, governance guardrails, and proof of acceptance.
2. **Separate three requirement levels strictly.** Keep **Requirement Level 1: Business & Decision Requirements** (owned by leadership) and **Requirement Level 2: Functional Solution Requirements** (co-authored via W5H1) cleanly separate from **Requirement Level 3: Technical Implementation Specifications** (owned by IT and vendors). Mixing these levels causes either unused AI demos or executive micromanagement of engineering.
3. **Never buy a black box on vendor slides alone.** Every commissioned AI-IDSS capability—whether built in-house or procured externally—must pass a **W5H1 Solution Brief**, close firm-specific legal/data gates (`OD-01`–`OD-07`), and prove itself in **historical replay** and **non-binding shadow mode** before touching a live Investment Committee vote.

---

## 1. Why the Business–Technology Translation Gap Breaks AI-IDSS Initiatives

Parts I through III established *what* an Investment Director needs: disciplined decision framing (Ch. 1), epistemic and uncertainty honesty (Ch. 2), macro-micro and investment intelligence (Ch. 3–5), anti-advocacy Decision Memos and Early Warning Systems (Ch. 6), and red-team resilience (Ch. 7).

Yet when an investment office attempts to turn those advisory needs into an operational AI-IDSS tool, initiatives routinely fail at the **business–technology handover** through two symmetric errors:

- **Failure Mode A — Vague Wish-List Delegation (*"Build us an AI tool for deals"*):** Leadership hands IT or an external vendor a broad buzzword brief without naming the target decision, freshness rules, deterministic math boundary, or access controls. Because vendors optimize for impressive demos, the firm receives a generic chatbot over unstructured PDFs that confabulates financial ratios, leaks confidential deal data across desks, and is abandoned after two Investment Committee meetings.
- **Failure Mode B — Executive Technical Micromanagement (*"Use LLM X with Vector DB Y"*):** Attempting to avoid vendor hype, non-technical sponsors prescribe specific models, cloud tools, or software architectures. Doing so locks the organization into brittle technical choices, shifts engineering liability onto investment leaders, and distracts leadership from what actually matters: whether the tool improves capital judgment under uncertainty.

> **Governing Principle:** *The W5H1 Solution Brief is the institutional contract between the Investment Office and Technology. It translates executive judgment needs into verifiable, technology-neutral requirements that IT or vendors can design against—and that leadership can objectively accept or reject.*

---

## 2. The Three-Level Requirement Separation

International requirements-engineering and business-analysis standards—specifically **ISO/IEC/IEEE 29148:2018** (`E-W5H1-01`) and **IIBA BABOK Guide v3** (`E-W5H1-02`)—establish a rigorous principle: well-formed business and stakeholder requirements must be **implementation-free**, **unambiguous**, and **verifiable**, with clear traceability from organizational goal down to technical testing.

> **Editorial Provenance Note:** While the three-level requirement separation and implementation-free verifiability rules below draw on ISO/IEC/IEEE 29148:2018 and IIBA BABOK v3, the **W5H1 Solution Brief** itself is **this handbook's practical executive synthesis**, not a formal ISO or IIBA standard.

For an investment organization commissioning AI-IDSS capabilities, this translates into **three non-overlapping requirement levels** *(kept semantically distinct from `Gate Tier 1–3`, `EWS Tier 1–3`, and `Data Tier 1–4`)*:

| Requirement Level | Primary Owner (RACI) | What It Defines | What Stays Strictly Out | Executive Example (*Early Warning Intelligence*) |
|---|---|---|---|---|
| **Requirement Level 1: Business & Decision Requirements** | **Investment Director (`A` — Commercial, Capital & Portfolio-Intervention Gate)**; **Strategy Advisor (`R`)** *(Primary Audience)* | *Why* the capability exists, *which* investment decision changes, materiality gate tier, gate-separated human accountability (`A`), risk appetite, and decision-outcome success criteria. | Software tools, workflows, data schemas, vendor names. | *"Detect portfolio liquidity and FX refinancing stress 1–2 quarters ahead of covenant breach so the IC can intervene proactively; the Investment Director retains sole accountability (`A`) for commercial, capital, and portfolio-intervention decisions."* |
| **Requirement Level 2: Functional Solution Requirements** *(W5H1 Solution Brief)* | **Strategy Advisor (`R` — Author & Coordinator)** with **Legal/Compliance (`A` — Privacy, External-AI Permission & NDA Purge Gate)**, Risk (`C`), and IT BA (`C`) *(Bridge)* | *What* the solution must do and *how* it must behave for users and governance: required inputs/outputs, source citations, `Fact/Assumption/Unknown` separation, deterministic financial math rules, freshness/staleness flags, confidentiality boundaries, escalation tiers, **transition requirements** (replay/shadow runs), and **testable acceptance criteria**. | Programming languages, cloud topologies, database engines, prompt syntax, API JSON payloads. | *"Ingest monthly portfolio cash/working-capital metrics and daily FX/sovereign feeds; compute DSCR headroom deterministically (zero LLM arithmetic) within sponsor-agreed rounding tolerances (`OD-05`); trigger EWS Tier 2 Amber review only when >=2 corroborating signals breach thresholds; flag `STALE / UNKNOWN` if feeds expire; enforce deal-level access control; pass historical replay and 60-day shadow mode."* |
| **Requirement Level 3: Technical Implementation Specifications** | **IT Department, External Vendors & AI Solution Providers** *(Supporting Audience — `R` for Engineering)* | *How* the software is engineered, integrated, secured, and operated: domain models, port/interface contracts, storage/search architecture, identity/ACL enforcement, model adapters, CI/CD, and automated test harnesses. | Redefining investment logic, overriding HITL gates, or changing materiality/risk thresholds without sponsor sign-off. | *"Clean Architecture domain contracts, typed REST interfaces, pre-retrieval RBAC predicate filters across hybrid search indexes, immutable audit logs, containerized deployment, and automated unit/integration test suites."* |

### Why Transition Requirements Matter (IIBA BABOK v3, `E-W5H1-02`)
Many executive briefs specify only the steady-state tool and forget **Transition Requirements**—the temporary capabilities needed to move safely from today's workflow to the new capability (such as historical replay datasets stripped of hindsight, parallel non-binding shadow runs, analyst verification training, and NDA-compliant data purge procedures). In AI-IDSS, transition requirements are where safety is proven; Chapter 8 embeds them directly inside the **WHEN** and **HOW** sections of every W5H1 brief.

---

## 3. The W5H1 Solution Translation Framework

The **W5H1 Framework** (*What, Why, Who, Where, When, How*) is **this handbook's practical executive synthesis**—adapting requirements-engineering discipline into a repeatable, 1–3 page structure that enables the Strategy Advisor to translate any advisory need from Parts I–III into a technology-neutral **Solution Brief**.

| W5H1 Element | Executive Question Answered | Must Specify *(Technology-Neutral)* | Must NOT Specify Here *(Belongs to Requirement Level 3 IT/Vendor)* |
|---|---|---|---|
| **1. WHAT** | *What intelligence or decision-support capability is required?* | The exact target decision, specific problem solved, required analytical/advisory outputs, and explicit **Out-of-Scope / Human-Only** boundaries. | Specific LLMs, software frameworks, vector databases, or UI libraries. |
| **2. WHY** | *Why is this capability needed now, and what decision value does it create?* | The concrete executive pain point (lagging visibility, advocacy bias, VDR blind spots), cost of inaction, and **decision-outcome success criteria** (not vanity usage counts). | Generic AI hype, unverified vendor ROI claims, or prompt-count targets. |
| **3. WHO** | *Who uses it, who verifies inputs, and who holds `A` on each gate?* | Primary consumers (Director, Advisor, IC), verification/execution roles (`R`: Strategy Advisor & Analysts; `C`: Independent Risk Challenger), **strictly one human `A` per specific decision/governance gate** (Investment Director = `A` strictly for commercial, capital & portfolio-intervention decisions; Legal/Compliance = separate `A` for privacy, external-AI permission & NDA purge), access groups, and excluded roles. | IAM directory schemas, service-account tokens, or SSO protocol details. |
| **4. WHERE** | *Where in the investment lifecycle and organizational boundary does it operate?* | Exact workflow stage (screening, underwriting, monthly portfolio review), geographic/regulatory scope (distinguishing **binding laws**, **binding sectoral regulations**, **regulator-issued supervisory guidance**, and **voluntary frameworks** per jurisdiction), **4-tier confidentiality classification** (Ch. 10), and NDA / cross-border data boundaries. | Cloud region codes, VPC subnet layouts, or Kubernetes clusters. |
| **5. WHEN** | *When is it needed, at what cadence, and how is rollout phased?* | Pull vs. push operating rhythm, signal freshness limits (normal vs. stress periods), escalation response windows, and **phased transition gates** (Replay → Non-Binding Shadow → Live). | Cron job syntax, millisecond API latency SLAs, or internal queue polling intervals. |
| **6. HOW** | *How must the solution behave, what guardrails must it obey, and how do we verify acceptance?* | Mandatory behavior rules: clickable source citations, `Fact / Assumption / Unknown` tagging, **zero LLM arithmetic** (deterministic financial math within sponsor-agreed rounding tolerances), explicit `STALE / UNKNOWN` handling, alert-fatigue limits, HITL sign-off gates, and **testable pass/fail acceptance criteria**. | JSON payload schemas, prompt-engineering templates, or database table definitions. |

### Five Quality Tests Before Signing Any W5H1 Brief (`E-W5H1-01`)
Before handing a W5H1 Solution Brief to IT or issuing it to vendors, verify five quality checks adapted from ISO/IEC/IEEE 29148 principles:
1. **Implementation-Free:** Could two competent vendors propose different technical stacks and both fully satisfy this brief? *(If not, you over-specified Requirement Level 3.)*
2. **Decision-Anchored:** Does `WHAT` and `WHY` name the exact Investment Committee or portfolio decision that changes?
3. **Gate-Separated Human Accountability:** Does `WHO` assign **exactly one human `A` per specific decision or governance gate** (separating Investment Director commercial authority, Legal/Compliance approval, and Strategy Advisor `R` execution) and keep AI strictly as a tool?
4. **Failure-Aware:** Does `HOW` state what the tool must do when data is missing, stale, conflicting, or outside NDA permissions?
5. **Verifiable:** Does `HOW` contain concrete, testable pass/fail acceptance criteria (including agreed numeric rounding tolerances) that the Investment Director and Independent Risk Challenger can verify before go-live?

---

## 4. Two Practical Worked Examples

> **Illustrative Notice:** Both Solution Briefs below are marked `[ILLUSTRATIVE ONLY]`. They demonstrate the exact level of executive clarity, technology neutrality, and governance rigor expected in a real W5H1 Solution Brief—not live firm commitments or vendor contracts.

### Worked Example 1: Investment Early Warning Intelligence (`SB-EWI-001`) `[ILLUSTRATIVE ONLY]`

- **Brief ID:** `SB-EWI-001` | **Lifecycle Stage:** Post-Investment Portfolio Monitoring (Ch. 5 & Ch. 6)
- **Prepared By (`R` — Author & Coordinator):** AI-IDSS Strategy & Intelligence Advisor | **Commercial Sponsor (`A` — Commercial, Capital & Portfolio-Intervention Gate):** Investment Director (Asia Regional Portfolio) | **Legal Gate (`A` — Privacy, External-AI Permission & NDA Purge Gate):** Legal & Compliance

| W5H1 Element | Technology-Neutral Specification |
|---|---|
| **WHAT** | **Capability:** A *Portfolio & Macro Early Warning Intelligence* capability combining external country macro/FX/regulatory signals with internal monthly portfolio operating telemetry to surface early covenant, liquidity, and margin stress across regional holdings.<br>**Out of Scope (Human-Only):** Automated trading, automated lender notices, autonomous restructuring decisions, or replacing audited financial statements. |
| **WHY** | **Pain Point:** Audited quarterly statements arrive 60–90 days after period-end—too late for low-cost out-of-court restructuring when FX or working-capital stress hits. Meanwhile, raw news alerts create severe executive alert fatigue.<br>**Success Criteria:** Measurably increase early-warning lead time ahead of covenant stress; keep false-alarm dismissal rates within sponsor-agreed thresholds via composite confirmation; require every EWS Tier 2/3 alert to trace to a verified primary source and deterministic stress output within agreed rounding tolerances (`OD-05`). |
| **WHO** | **Consumers:** Strategy Advisor (`R` for EWS Tier 2 Amber review & advisory synthesis) and Investment Director / IC Chair (EWS Tier 3 Red escalations).<br>**Contributors & Challenge:** Portfolio Analysts (`R` for verifying monthly operating feeds), Risk Officer (`C` for validating stress thresholds).<br>**Gate-Separated Accountability (`A`):** Investment Director is sole `A` for commercial, capital, and portfolio-intervention decisions; Legal/Compliance holds separate `A` for privacy, external-AI permission, and NDA purge gates. **Access Boundary:** Portfolio financials restricted strictly to authorized portfolio/risk teams; zero cross-desk leakage. |
| **WHERE** | **Workflow:** Post-Investment Portfolio Monitoring across Asia regional holdings (local-currency revenues with USD/floating-rate debt).<br>**Data Classification & Legal Scope:** Separates **Data Tier 1 (Public)** macro/regulatory feeds from **Data Tier 3 (Deal-Confidential)** portfolio operating packs, distinguishing applicable **binding laws** (e.g., Indonesia's pre-existing *UU PDP* `UU No. 27/2022` + secondary-reported implementing *PP No. 33/2026*, Singapore *PDPA*, South Korea *AI Basic Act* Act No. 20676 effective 22 Jan 2026 where Art. 4(1) extraterritorial or Art. 2(4)(g) individual-rights triggers apply), **binding sectoral regulations** (e.g., Indonesia *POJK 11/2022* — IT governance for commercial banks, not AI-specific), **regulator-issued supervisory guidance** (e.g., OJK Apr 2025 AI Governance guidance for Indonesian banks, MAS FEAT, HKMA GenAI Circular/ART), and **voluntary frameworks** (e.g., ASEAN AI Guide) as cleared by local counsel per jurisdiction. |
| **WHEN** | **Cadence & Freshness:** Macro/FX/regulatory feeds refreshed daily (normal) and same-day (acute market stress); portfolio operating pack monthly (cash, DSO/DIO/DPO, debt headroom), escalating to weekly 13-week cash tracking for Watchlist assets.<br>**Escalation Windows:** EWS Tier 1 single-signal deviations logged silently; EWS Tier 2 Amber (corroborated) reviewed by Advisor within 48 hours; EWS Tier 3 Red (severe composite breach or acute shock) triggers a 3-Bullet Flash Alert to the Director within 2 hours.<br>**Transition Phasing:** Validate via historical replay on 2 past stress episodes → 60-day non-binding shadow run alongside current monthly reviews → sponsor go/no-go vote. |
| **HOW** | **Mandatory Behaviors:** (1) All DSCR, cash-runway, and FX stress calculations run deterministically—**zero LLM arithmetic**; (2) routine alerts require >=2 corroborating signals (Ch. 6 composite PPV discipline), while acute discrete shocks (e.g., sudden regulatory ban/default) bypass delay via Flash Alert; (3) every alert separates `Fact` (with timestamp & source link), `Assumption`, and `Unknown`; (4) expired feeds display `STALE / UNKNOWN`—never a false "Green"; (5) every EWS Tier 2/3 alert states *Trigger, Named Owner, Exposure, Recommended Action, and Response Window* (zero "FYI-only" alerts).<br>**Acceptance Proof:** Pass pre-live acceptance tests on replay fixtures: reproduce deterministic DSCR and cash-runway outputs within sponsor-agreed numeric rounding tolerances (`OD-05`), verify zero unauthorized cross-user data visibility on negative access tests, verify automatic `STALE / UNKNOWN` flagging on expired feeds, and obtain Investment Director sign-off that sample alerts are clear and actionable. |

---

### Worked Example 2: Pre-Investment Deal Diligence & Underwriting Intelligence (`SB-DD-002`) `[ILLUSTRATIVE ONLY]`

- **Brief ID:** `SB-DD-002` | **Lifecycle Stage:** Pre-Investment Due Diligence & Underwriting (Ch. 4 & Ch. 6)
- **Prepared By (`R` — Author & Coordinator):** AI-IDSS Strategy & Intelligence Advisor | **Commercial Sponsor (`A` — Commercial, Capital & Portfolio-Intervention Gate):** Investment Committee Chair / Investment Director | **Legal Gate (`A` — Privacy, External-AI Permission & NDA Purge Gate):** Legal & Compliance

| W5H1 Element | Technology-Neutral Specification |
|---|---|
| **WHAT** | **Capability:** A *Single-Deal Underwriting & Contradiction-Hunting Intelligence* capability that extracts and cross-checks key financial, covenant, and commercial claims across a Virtual Data Room (VDR), feeds verified inputs into the firm's deterministic underwriting model, and produces an auditable, anti-advocacy Pre-IC Decision Brief.<br>**Out of Scope (Human-Only):** Autonomous bid-price approval, automated legal interpretation of SPA/facility clauses, direct external negotiation, or replacing independent legal/financial due diligence. |
| **WHY** | **Pain Point:** Under tight M&A auction timelines (2–4 weeks), deal teams miss contradictions buried across hundreds of VDR files (e.g., draft vs. final facility covenants, working-capital peg exclusions, or management projections diverging from reference-class base rates), leading to Winner's Curse overpayment (Ch. 4) and late IC rework.<br>**Success Criteria:** Reduce pre-IC factual rework cycles; surface material document contradictions and high-VoI `Unknown`s early enough to shape bid ceiling or Conditions Precedent (CPs); match all Decision Brief figures against the audited underwriting model within sponsor-agreed numeric rounding tolerances (`OD-05`). |
| **WHO** | **Consumers:** Investment Director / IC Members (final capital verdict), Strategy Advisor (`R` for epistemic audit, W5H1 governance & IC challenge), Deal Principal (`R` for underwriting execution).<br>**Contributors & Challenge:** Deal Analysts (`R` for verifying extracted claims against source pages), Independent Risk Challenger (`C` for downside stress & premortem).<br>**Gate-Separated Accountability (`A`):** Investment Director / IC Chair is sole `A` for the commercial verdict (`Bid / Bid Ceiling / Structural Conditions / Walk Away`); Legal/Compliance holds separate `A` for external-AI permission and post-deal NDA purge certification. |
| **WHERE** | **Workflow:** Pre-Investment Diligence & IC Underwriting for private equity / structured credit transactions in Asia.<br>**Data Classification & Legal Scope:** Primarily **Data Tier 3 (Deal-Confidential)** and **Data Tier 4 (Restricted/MNPI)** VDR files governed by strict deal-specific NDAs and applicable local privacy/securities laws. Zero commingling across competing deals or unauthorized teams; default external-AI egress policy is `DENIED` unless explicitly cleared in writing by Legal (`A`). |
| **WHEN** | **Cadence & Freshness:** Event-driven per live transaction (initial screening triage within 48 hours of VDR access; full contradiction & sensitivity refresh 72 hours prior to IC submission). Any VDR document superseded by a newer upload must immediately mark older versions `SUPERSEDED` so stale draft terms never enter IC memos.<br>**Transition Phasing:** **Stage A (Retrospective Replay)** on 3–5 legally cleared past deals stripped of post-IC hindsight files → **Stage B (Non-Binding Shadow Mode)** running parallel to live IC packs with zero binding authority → formal scale-or-kill review. |
| **HOW** | **Mandatory Behaviors:** (1) Every extracted VDR claim carries an exact document, version, and page citation; unverified claims cannot enter the `Fact` section; (2) all DCF, WACC/CRP, CFADS, NWC, DSCR, and bid-ceiling math runs exclusively in deterministic underwriting logic (zero LLM calculation, no double-hedging); (3) flag conflicting numbers across VDR files explicitly rather than averaging them; (4) present at least 3 distinct structuring options (e.g., *Bid at Ceiling / Staged Tranches with CPs / Walk Away*) with explicit `Unknown`s and kill triggers; (5) certify complete NDA data purge across all active and derived stores within the contractual deadline when a deal closes or is passed.<br>**Acceptance Proof:** Pass objective pre-live acceptance tests (`AT-01`–`AT-08` equivalent) covering: deterministic calculation reproduction within sponsor-agreed rounding tolerances (`OD-05`) on all replay fixtures, verified document/version/page citations for every material `Fact`, contradiction detection within acceptable analyst review overhead, zero cross-deal data leakage on negative security tests, certified NDA purge verification, and Investment Director usefulness sign-off. |

---

## 5. Vendor & IT Proposal Evaluation, Acceptance Criteria & Handover Protocol

Once the Investment Director (`A` — Commercial, Capital & Portfolio-Intervention Gate) and Legal/Compliance (`A` — Privacy, External-AI Permission & NDA Purge Gate) sign off on a W5H1 Solution Brief, IT departments, external vendors, or AI solution providers respond with proposed architectures and commercial terms. Across **ISO/IEC 42001:2023** (explicit Clause 8.1 control of externally provided AI processes and risk-selected Annex A.10 supplier controls, interpreted here alongside financial oversight norms; `E-W5H1-03`), **NIST AI RMF 1.0 / 600-1** (`E-W5H1-04`), **SR 11-7** (`E-W5H1-05`), and Asia's four-tier regulatory landscape—spanning **binding laws**, **binding sectoral regulations**, **regulator-issued supervisory guidance**, and **voluntary regional/national frameworks** (`E-W5H1-06`)—one governance principle holds across jurisdictions: **outsourcing or buying a tool never transfers institutional accountability.**

### 5.1 Six-Point Executive Proposal Evaluation Scorecard
Evaluate every internal IT proposal or external vendor bid against six plain-language executive gates (before checking price or UI polish):

| Evaluation Gate | Executive Question to Ask IT / Vendor | Pass Standard |
|---|---|---|
| **1. W5H1 Requirement Fit** | *Does the proposal directly answer our `WHAT / WHY / WHEN` decision need—or is it a generic chatbot repackaged for our RFP?* | Maps explicitly to every Requirement Level 1–2 requirement without inventing unwanted autonomous features. |
| **2. Zero-LLM-Arithmetic Integrity** | *Where exactly do financial ratios, valuations, and stress tests execute?* | Deterministic calculation engine strictly separated from generative text synthesis (cross-check with Ch. 9). |
| **3. Provenance & Staleness Honesty** | *How does the system prove every `Fact` citation and behave when data is stale, missing, or contradictory?* | Exact source/version traceability; automatic `STALE / UNKNOWN` flagging; surfaces contradictions rather than smoothing them. |
| **4. Confidentiality, ACL & NDA Purge** | *How are Deal-Confidential / MNPI files isolated before retrieval, and how is full NDA destruction certified?* | Pre-retrieval access control (Ch. 10), explicit external-AI egress control (default `DENIED`), and verifiable purge across derived indexes/backups. |
| **5. Transparency & Independent Validation** | *Will you provide enough documentation and test access for our Risk team to validate conceptual soundness independently (`E-W5H1-05`)?* | Refuses "trust our proprietary score" excuses; supports empirical replay testing and contractual notification of model/API updates (`E-W5H1-03`). |
| **6. Transition & Exit Reversibility** | *Can we run Stage A Replay and Stage B Shadow Mode safely, and can we export our Decision Records and exit without vendor lock-in?* | Clean phased pilot gates, zero binding live authority during pilot, and full firm ownership of Decision Records and evidence logs. |

### 5.2 Five Automatic Walk-Away Red Flags in Vendor Pitches
Pause or disqualify any vendor or internal proposal exhibiting any of the following:
1. **"Our AI calculates WACC/DSCR directly from your PDFs"** — violates deterministic math integrity (Ch. 9).
2. **"We cannot disclose how the risk score works or test on your replay cases — it is proprietary IP"** — violates SR 11-7 independent validation (`E-W5H1-05`).
3. **"Just upload your VDR into our shared multi-tenant cloud; our prompt instructions prevent leaks"** — prompt-level privacy is not security (Ch. 10).
4. **"We measure success by daily active prompts and time saved drafting memos"** — vanity metrics detached from capital-decision quality (Ch. 12).
5. **"Sign a multi-year enterprise license first; we'll define acceptance criteria during onboarding"** — reverses commissioning discipline and traps the firm in pilot purgatory.

### 5.3 The Formal Handover Bridge: From W5H1 Brief to ENABLER & HANDOVER
Chapter 8 completes the executive commissioning loop by connecting three distinct layers of this repository:

```text
[CORE — Ch. 8: Signed W5H1 Solution Brief]
        │  Defines Requirement Level 1 (Business/Decision) & Level 2 (Functional/Governance) requirements
        ▼
[ENABLER — Ch. 9 & Ch. 10: Conceptual Executive Verification]
        │  Advisor runs 10-Question Architecture Audit (Ch. 9) & 8-Point Data Readiness Gate (Ch. 10)
        ▼
[HANDOVER — Technical Reference Index (references/technical-reference-index.md)]
        │  IT / Vendors receive detailed domain contracts, ports, state machines & acceptance test specs
        │  ONLY AFTER sponsor closes firm-specific Open Decisions (OD-01 to OD-07)
        ▼
[GATED TRANSITION — Stage A Retrospective Replay ──► Stage B Non-Binding Shadow ──► Go/Kill Decision]
```

**Mandatory Pre-Build Gate (`Zero Approvals Inferred`):**
No technical document in [`references/technical-reference-index.md`](/references/technical-reference-index) authorizes software coding, vendor contracting, or external AI egress by itself. Before engineering begins, the Investment Director (`A`) and Legal/Compliance must formally close the firm's **Open Decisions (`OD-01`–`OD-07`)**: Delegated Authority Matrix mapping, Investment Policy hard rules, External AI Permission Policy, freshness limits, numeric rounding tolerances, legally cleared replay cases, and NDA purge/backup verification standards.

---

## 6. Trade-offs, Failure Modes & Counterarguments

### Key Trade-offs
- **Upfront Clarity vs. Early Speed:** Writing a disciplined W5H1 brief takes 2–4 hours of Advisor and Director focus before contacting IT or vendors. That modest upfront investment routinely saves months of misaligned prototypes, failed security reviews, and committee rejection.
- **Standardization vs. Discovery:** Locking every detail too early can stifle legitimate technical creativity; keeping the W5H1 brief **strictly implementation-free** solves this by locking *outcomes and guardrails* while leaving *engineering design* open to IT and vendors.

### Common Failure Modes
1. **The "Shelfware Brief":** Writing a clean W5H1 brief at kickoff, then failing to score vendor proposals or Stage A/B pilot outputs against its `HOW` acceptance criteria.
2. **Scope Creep During Demo Season:** Allowing a vendor's flashy extra feature (e.g., automated email drafting or sentiment scoring) to displace the core `WHAT` decision need.
3. **Unowned Legal/Data Gates:** Treating confidentiality, external-AI egress, and NDA purge as "IT implementation details" rather than explicit `WHO` and `WHERE` sponsor/legal gates.

### Counterargument & Proportionality Boundary
- **Counterargument — Bureaucratic Overhead:** Critics rightly note that heavyweight waterfall specifications (hundreds of pages of `BRS`/`SyRS` paperwork) slow down modern organizations and fail when requirements evolve.
- **Why the W5H1 Boundary Holds:** A W5H1 Solution Brief is **not** a 200-page waterfall specification—it is a **1–3 page executive decision contract**. Apply proportionality by materiality tier:
  - **`Gate Tier 1` (Low-Risk, Reversible, Non-Confidential Workflow Helper):** A 1-page W5H1 brief and lightweight review suffice.
  - **`Gate Tier 2 / Gate Tier 3` (Material Deal, Portfolio, or Confidential Intelligence Capability):** Full W5H1 Solution Brief, Ch. 9–10 ENABLER audits, formal closure of `OD-01`–`OD-07`, and Stage A Replay → Stage B Shadow Mode acceptance testing are mandatory.

---

## 7. Advisor Action Protocol: The 6-Step W5H1 Commissioning Checklist

Before commissioning any internal build, vendor RFP, or AI pilot, execute these six steps in order:

1. **Confirm Stage 0 Decision Need (Ch. 1):** Verify the target investment decision, named human owner (`A`), and why standard BI or deterministic spreadsheets are insufficient.
2. **Draft the W5H1 Solution Brief:** Complete all six fields (*What, Why, Who, Where, When, How*) using [`templates/w5h1-solution-brief.md`](/templates/w5h1-solution-brief) (or [Pocket Card 5](/playbook/w5h1-solution-brief-card) for rapid scoping). Strip out any accidental Requirement Level 3 software/vendor prescriptions.
3. **Lock Legal, Risk & Confidentiality Boundaries:** Obtain early sign-off from Risk and Legal/Compliance on `WHERE` (confidentiality tier, cross-border/NDA rules) and `WHO` (external-AI permission policy and purge responsibility).
4. **Sponsor Sign-Off:** Present the 1–3 page brief to the Investment Director (`A`) to sign off on Requirement Level 1 Business/Decision Requirements and Requirement Level 2 Acceptance Criteria.
5. **Evaluate Proposals & Hand Over Cleanly:** Score IT or vendor proposals against the 6-Point Scorecard (§5.1) and the ENABLER audits in [Chapter 9](/chapters/chapter-09/) and [Chapter 10](/chapters/chapter-10/). Only then share the supporting handover specs in [`references/technical-reference-index.md`](/references/technical-reference-index).
6. **Gate Rollout Through Replay & Shadow Mode:** Require empirical proof on historical replay (`Stage A`) and parallel non-binding shadow execution (`Stage B`) before granting live Investment Committee adoption (detailed in [Chapter 12](/chapters/chapter-12/)).

---

## 8. Evidence Boundaries, Open Unknowns & Cross-References

- **What this chapter establishes:**
  - The authoritative rationale for separating Business/Decision, Functional/Stakeholder, Transition, and Technical Implementation requirements (`ISO/IEC/IEEE 29148:2018`, `E-W5H1-01`; `IIBA BABOK v3`, `E-W5H1-02`), while noting explicitly that the **W5H1 Solution Brief** format is **this handbook's practical executive synthesis** rather than an ISO or IIBA standard.
  - Clear distinction between **explicit ISO/IEC 42001:2023 AIMS requirements/controls** (Clause 8.1 & risk-selected Annex A.10) and **handbook governance interpretation** (`E-W5H1-03`), alongside **NIST AI RMF 1.0 / 600-1** (`E-W5H1-04`), **SR 11-7** independent vendor validation (`E-W5H1-05`), and Asia's four distinct regulatory tiers—binding laws (incl. South Korea AI Basic Act effective 22 Jan 2026), binding sectoral regulations (incl. Indonesia POJK 11/2022 IT governance for commercial banks), regulator-issued supervisory guidance (incl. OJK Apr 2025 banking AI governance guidance), and voluntary frameworks (`E-W5H1-06`).
  - Gate-separated RACI discipline (strictly one human `A` per specific decision/governance gate: Investment Director `A` strictly for commercial, capital & portfolio-intervention decisions; Legal/Compliance `A` for privacy, external-AI permission & NDA purge; Strategy Advisor `R`) and testable acceptance criteria anchored in agreed numeric rounding tolerances (`OD-05`).
- **Evidence boundary on worked examples:** Both worked examples (`SB-EWI-001` and `SB-DD-002`) are `[ILLUSTRATIVE ONLY]` composite blueprints demonstrating structure and governance rigor—not audited firm contracts or empirical deployment case studies.
- **Explicit Unknown & How to Know It:**
  - *Empirical reduction in AI project failure or rework rates attributable specifically to W5H1 Solution Briefs in Asian investment offices:* **Unknown** in open peer-reviewed literature. **How your office can know it:** track (a) vendor/IT proposal rework cycles, (b) pilot pass rates across Stage A Replay and Stage B Shadow Mode, and (c) Investment Director usefulness ratings (`AT-08`) across your first 90-day rollout (Chapter 12).
- **Reusable Artifacts & Cross-References:**
  - **Reusable Worksheet:** [W5H1 Solution Brief Template](/templates/w5h1-solution-brief)
  - **Boardroom Field Card:** [Pocket Card 5: W5H1 Solution Brief Field Card](/playbook/w5h1-solution-brief-card)
  - **Primary Evidence Log (Non-Colliding):** [Chapter 8 (W5H1) Evidence Review](/research/w5h1-solution-translation-evidence) | [International & Asia AI Governance Landscape](/research/regulatory-and-standards-landscape)
  - **Previous Chapter:** [Chapter 7 — Red-Teaming, Failure Modes & Cognitive Bias](/chapters/chapter-07/)
  - **Next in Learning Path:** [Chapter 9 — Anatomy of an AI-IDSS *(ENABLER)*](/chapters/chapter-09/)
  - **Companion Technical Enabler:** [Chapter 10 — Data Governance, Signal Quality & Security *(ENABLER)*](/chapters/chapter-10/)
  - **Downstream Governance & Rollout:** [Chapter 11 — Human-in-the-Loop & Decision Accountability](/chapters/chapter-11/) · [Chapter 12 — The 90-Day Roadmap, Evaluation & Maintenance](/chapters/chapter-12/)
  - **IT / Vendor Handover Reference:** [Technical Reference & IT-Vendor Handover Index](/references/technical-reference-index)
