# Chapter 6: Decision Memos & Early Warning Systems

> **Status:** v3.0 (v2.0 Academic Deepening — [ADR 0003](/decisions/0003-v2-academic-and-decision-science-deepening): adds Strategy Generation Table, Non-False-Precision MCDA Trade-Off Protocol, Bayesian EWS Base-Rate PPV & VoI Memo Gate) | **Part III — Intelligent Advisory & Decision Resilience** | **Class:** **CORE**

---

## 1. Executive Snapshot

- **Core Question:** How do we package AI-IDSS signals and uncertainty into executive decision memos and early warning indicators that scan rapidly without triggering alert fatigue?
- **Core Mechanism:** Operating at **Layer 3** of the 3-Layer Executive Mental Model (Ch. 1; technical enablers detailed in Ch. 9–10), executive intelligence runs in two distinct modes: **Pull Mode** (*Decision Memos* prepared ahead of committee reviews) and **Push Mode** (*Early Warning Systems [EWS]* that interrupt leadership when macro, micro, or portfolio thresholds breach). Both modes fail if they dump raw metrics without decision framing: memos must satisfy the **Six Elements of Decision Quality** (`E-CH08-01`), and EWS alerts must respect **human alarm-reliability limits** to prevent the **cry-wolf effect** (`E-CH08-02`).
- **Executive Takeaway:** Never send a 40-slide dashboard dump before an Investment Committee meeting, and never deploy an EWS alert that lacks a **named owner and pre-agreed action**. A 1–2 page Decision Memo with explicit alternatives, epistemic tags (Ch. 2), and *"What Would Change Our Mind"* triggers beats an exhaustive report every time.

::: tip Evidence Boundary
Decision-framing architecture is grounded in the Decision Quality framework (Howard; Spetzler, Winter & Meyer, `E-CH08-01`), Strategy-Generation Tables (Howard, 1988) and Multi-Criteria Trade-Offs (Keeney & Raiffa, 1976, `E-CH08-03`), and ODNI ICD 203 analytic standards (`E-CH02-02`). Early warning alert-fatigue and probability-matching dynamics are grounded in peer-reviewed human-factors research (Breznitz 1984; Bliss, Gilson & Deaton 1995, `E-CH08-02`) paired with Kaminsky–Lizondo–Reinhart noise-to-signal calibration (`E-CH05-01`) and Bayesian PPV (`E-CH02-07`). Firm-specific alert budgets and notification tooling are flagged as `Unknown` and require local 90-day calibration (Ch. 12).
:::

---

## 2. The Evergreen Executive Communication Radar: What You Must Watch

| Communication Mode | What You Must Watch (Time-Independent) | Red Flag (Failure Signal) | Required Advisor Fix |
|---|---|---|---|
| **Pull Mode — Decision Memo** | Decision requested upfront (BLUF), $\ge 2$ real alternatives, epistemic tags, deterministic downside, reversal triggers | Single-option advocacy pitch; buried ask on page 5; raw LLM narrative with unverified numbers | Enforce the **6-Part Executive Decision Memo** template (§3) |
| **Push Mode — Early Warning (EWS)** | Composite trigger reliability (PPV), clear severity tiering, named human owner, pre-agreed action & SLA | Unprioritized amber alerts every week; "FYI" warnings with no action owner; false-alarm creep | Enforce **Trigger → Owner → Action → SLA** contract & false-alarm pruning (§4) |
| **Crisis Mode — Flash Alert** | Verified core fact, immediate capital/liquidity exposure, 1-hour containment decision needed | Waiting 48 hours to polish a 2-page memo while a currency or counterparty crisis unfolds | Trigger a **3-Bullet Flash Alert** (§4.3) immediately; follow with full memo after containment |

---

## 3. Pull Mode: The Executive Decision Memo (Anti-Advocacy Design)

In many investment organizations, committee packs default to **advocacy**: a deal team picks its preferred outcome first and arranges 40 slides of confirming evidence to persuade leadership (`E-CH08-01`). AI accelerates this dysfunction when LLMs polish advocacy prose into effortless fluency (Ch. 2).

Drawing on **Ronald Howard** and **Carl Spetzler, Hannah Winter & Jennifer Meyer's *Decision Quality* framework** (`E-CH08-01`), every high-stakes memo must establish six structural elements—because a decision chain is only as strong as its weakest link:
1. **Appropriate Frame:** What exact capital, portfolio, or risk decision is being made—and why now?
2. **Creative, Meaningful Alternatives:** At least two genuinely distinct, doable options (always including *"Pass / Hold / Re-price"* alongside *"Approve"*).
3. **Relevant & Reliable Information:** Verified facts and deterministic Layer 2 numbers (Ch. 3–5, 9–10), explicitly separated from assumptions and unknowns (Ch. 2).
4. **Clear Values & Trade-Offs:** What upside is sacrificed to protect downside (e.g., speed vs. covenant safety; IRR vs. DPI)?
5. **Sound Reasoning:** Explicit causal mechanism linking macro/micro reality (Ch. 3) and deal/portfolio math (Ch. 4–5) to the recommendation.
6. **Commitment to Action:** Named human owner, next-step timeline, and pre-committed **reversal / kill triggers**.

**Decisions vs. Outcomes (`E-CH08-01`):** Under uncertainty, a rigorous decision can still suffer an adverse outcome, and a reckless decision can get lucky. Capturing all six elements *before the vote* lets the Investment Committee audit **Decision Quality** objectively in Decision Records (Ch. 11) rather than falling into hindsight blame.

### 3.1 Canonical 1–2 Page Executive Decision Memo Template

> **Header:** `[Decision Title] | Tier [2/3] Gate | Named Decision Owner: [Name/Role] | Date & Data Cut-off: [Timestamp]`

1. **Decision Needed & Bottom Line Up Front (BLUF — 3 lines max):** State the exact vote or sign-off required, the recommended option, and the single sharpest risk.
2. **Decision Options & Trade-Off Matrix (Compact Table):** Compare 2–3 mutually exclusive options (e.g., *Option A: Approve as Structured*, *Option B: Re-Price with FX Hedge & Covenant Floor*, *Option C: Pass / Exit*) across Capital at Risk, Expected Return (IRR/MOIC or DSCR), Key Downside, and Reversibility.
3. **Verified Evidence & Deterministic Math (`Fact` / `Evidence`):** Core Layer 2 outputs (Ch. 3 CRP/$\lambda$, Ch. 4 DCF/TV/DSCR, or Ch. 5 Z''-Score/cash runway) with source lineage and data freshness timestamps (Ch. 10).
4. **Critical Assumptions, Counterevidence, Open Unknowns & VoI Gate (`Assumption` / `Unknown`):** The 3 assumptions that, if wrong, break the thesis; the strongest counterargument; and what remains `Unknown`—explicitly tagged with **VoI Decision-Flip status** (Ch. 2: *Worth delaying to resolve vs. price into terms vs. zero VoI*).
5. **What Would Change Our Mind (Pre-Committed Kill / Reversal Triggers):** Exact measurable thresholds that automatically force an IC review or thesis exit (e.g., *"If DSO exceeds 70 days for two consecutive months or trailing TTM DSCR drops below 1.15x for two consecutive quarters"* `[ILLUSTRATIVE ONLY]`). **Mandate Floor vs. Kill Trigger Distinction:** Keep the **initial underwriting mandate floor** (e.g., $\ge 1.25\times$ projected/stressed forward DSCR at financial close — entry safety buffer) clearly distinct from the **operational kill trigger** (e.g., $< 1.15\times$ realized trailing DSCR for 2 consecutive quarters — post-close intervention line set below entry floor to filter single-quarter noise, yet above $1.00\times$ technical default).
6. **Linked Technical Appendix (On Demand):** Full Layer 2 valuation sheets, Tornado sensitivity ranking, VDR citation logs, and RAG source excerpts—kept *out* of the 2-page executive core so depth remains auditable without burying the decision.

### 3.2 Generating Options & Comparing Trade-Offs (Without False Scoring Theater)
Demanding "$\ge 2$ alternatives" fails if teams merely pair one real pitch with a straw-man option. Operationalize **Howard's (1988) Strategy-Generation Table** and **Keeney & Raiffa's (1976) Multi-Criteria Trade-Off discipline** (`E-CH08-03`):
- **Strategy Generation Table (Closing Workflow Step 6):** Break a deal or portfolio escalation into five structuring columns—*Capital Instrument* (Senior Debt / Mezzanine / Equity), *Commitment Staging* (Full Upfront / Staged Tranches with CPs), *FX & Rate Risk* (Unhedged / Partial Hedge / Local Currency), *Governance & Covenants* (Standard / Tight DSCR + Escrow / Board Veto), and *Exit / Liquidity Path*. Trace 3 distinct, coherent paths across the columns to engineer asymmetric options rather than binary Approve/Pass votes.
- **Dominance & Trade-Off Frontier (Closing Workflow Step 11):** Compare the 3 surviving options across five dimensions (*Layer 2 Return, Downside/DSCR Floor, Liquidity/DPI, Reversibility, and Ch. 4 Non-Financial Score*). First **eliminate strictly dominated options** (worse on every dimension). For remaining options on the frontier, state the **explicit trade-off** in plain language (e.g., *"Option A sacrifices 110 bps of base IRR to lift stressed DSCR from 0.94x to 1.28x"* `[ILLUSTRATIVE ONLY]`). **Do not invent arbitrary weighted-sum scores** (e.g., *"Option A = 7.84/10 vs. Option B = 7.41/10"*) that disguise subjective executive value judgments as objective math.

---

## 4. Push Mode: Early Warning Systems (Defeating the Cry-Wolf Effect)

While Decision Memos operate on a scheduled cadence, **Early Warning Systems (EWS)** push time-sensitive signals from Layer 1–2 (macro KLR indicators in Ch. 3; working-capital & covenant telemetry in Ch. 5) directly to decision-makers.

### 4.1 The Human-Factors Science of Alarm Fatigue
Peer-reviewed human-factors research explains why naive AI-IDSS alert dashboards fail silently (`Evidence`, `E-CH08-02`):
- **Probability Matching (Bliss, Gilson & Deaton, 1995):** Across varying alarm reliabilities, approximately **90% of operators match their response rate to the alarm's historical true-positive rate** (`E-CH08-02`). If an EWS fires 70% false alarms, executives subconsciously stop opening roughly 70% of alerts—including the real crisis warning.
- **The Cry-Wolf Effect Under High Workload (Breznitz, 1984; Bliss & Dunn, 2000):** Senior regional directors operate under chronic high cognitive workload. Under high workload, unreliable secondary alarms are systematically ignored in favor of urgent primary tasks (`E-CH08-02`).
- **Why "Making Everything Red" Fails:** Escalating visual urgency without raising underlying **Positive Predictive Value (PPV)** increases stress without restoring trust (`E-CH08-02`).
- **The Base-Rate Trap in Rare-Event Alerts (`E-CH02-07`, `E-CH05-01`):** Because true sovereign or covenant crises are rare, even a strong single indicator (catching 80% of real crises with only a 10% false-alarm rate) still produces **roughly 7 out of 10 false alarms** when the underlying crisis frequency is 5% per year (`[ILLUSTRATIVE ONLY]`). Requiring **composite confirmation** ($\ge 2$–$3$ independent corroborating signals) cuts false alarms sharply and preserves executive trust.

::: details Optional Mathematical Audit Reference (Bayesian EWS PPV Calculation — Ch. 6)
*For analysts and risk teams calibrating EWS thresholds in Layer 2 deterministic models (`E-CH02-07`, `E-CH05-01`):*
- **Illustrative Single-Indicator PPV (`[ILLUSTRATIVE ONLY]`):** Given sensitivity $= 80\%$, false-alarm rate $= 10\%$, and annual crisis base rate $= 5\%$:
  $$\text{PPV} = \frac{0.80 \times 0.05}{0.80 \times 0.05 + 0.10 \times 0.95} \approx 29.6\%$$
- *Implication:* Roughly 70% of single-indicator alarms are false positives, directly triggering Bliss et al. (1995) probability-matching alert dismissal unless composite confirmation raises PPV.
:::

### 4.2 The Three-Tier EWS Governance Model
To keep PPV high and preserve executive attention, every EWI in an AI-IDSS must be assigned to one of three operational tiers—and **no alert may be deployed without a pre-agreed Trigger → Owner → Action → SLA contract**:

| EWS Severity Tier | Trigger Standard (Composite PPV) | Primary Recipient / Owner | Required Action & SLA |
|---|---|---|---|
| **EWS Tier 1 — Green / Watchlist Log** | Single leading indicator deviates (e.g., 1 macro metric or minor DSO uptick) | Analyst / AI-IDSS Monitoring Queue (**Never** paged to Investment Director) | Logged silently for monthly review; zero executive interruption |
| **EWS Tier 2 — Amber / Advisor Review** | $\ge 2$ corroborating indicators breach (e.g., DSO + DPO stretch, or Z''-Score enters *Gray Zone*) | **Strategy & Intelligence Advisor** + Deal Lead | Verify data freshness (Ch. 10) & deliver 1-page review memo within **48 hours** |
| **EWS Tier 3 — Red / Executive Escalation** | Composite crisis/covenant breach ($\ge 3$ KLR macro signals, DSCR $< 1.10\times$, or acute liquidity/regulatory shock) | **Investment Director / IC Chair** (Human HITL Gate, Ch. 11) | **3-Bullet Flash Alert within 2 hours** + emergency containment / restructuring triage within **24 hours** |

### 4.3 Crisis Mode: The 3-Bullet Flash Alert Template (EWS Tier 3 Shocks)
When an acute, high-materiality event breaks (e.g., sudden capital controls, counterparty default, or abrupt regulatory ban), do **not** delay for a polished 2-page memo. Issue a verified 3-bullet Flash Alert immediately:
1. **Verified Fact & Timestamp:** What exact event occurred, from which primary source, and what remains unverified (`Unknown`).
2. **Direct Portfolio / Deal Exposure:** Exact holdings, unhedged FX/debt exposure, or live deal commitments affected (Layer 2 deterministic lookup).
3. **Immediate Containment Decision Needed (Next 2–24 Hours):** Named owner and the specific temporary action requested (e.g., pause capital disbursement, freeze trading line, convene emergency IC call).

::: warning Red Flag — The "FYI" Alert Anti-Pattern
Any EWS notification whose implied action is *"FYI — please monitor"* is a design defect. If no concrete human action changes when the alert fires, demote it to a passive Tier 1 log or delete it entirely.
:::

---

## 5. Architecture: Connecting Layer 2 Signals to Pull & Push Outputs

```mermaid
flowchart LR
    L2["AI-IDSS Layer 2<br/>Deterministic Macro (Ch. 3),<br/>Underwriting (Ch. 4) & Portfolio (Ch. 5) Engines"] --> PULL["Pull Mode (Scheduled)<br/>1–2 Page Decision Memo<br/>(6 Elements of DQ + Epistemic Tags)"]
    L2 --> PUSH["Push Mode (Event-Driven)<br/>Composite EWS Filter<br/>(Noise-to-Signal + Tier 1/2/3 Routing)"]
    PULL --> IC["Human Decision Gate (Ch. 11)<br/>Approve / Re-Price / Restructure / Pass"]
    PUSH --> IC
    IC --> DR["Decision Record & Kill-Trigger Registry<br/>(Feeds Back into Layer 2 EWS)"]
```

---

## 6. Composite Illustrative Scenario: From 38-Slide Dump to 1-Page Decision

> **Label:** *Composite Illustrative Scenario* (synthetic operational comparison demonstrating memo and EWS discipline).

- **Before (Legacy Workflow):** Ahead of a regional portfolio review, an analyst emails a 38-slide deck alongside 14 automated "Amber" macro/news alerts generated that week. The Investment Director skims three slides, ignores the noisy alerts (classic probability matching, `E-CH08-02`), and misses a covenant-headroom squeeze buried on slide 29.
- **After (Chapter 6 Protocol):**
  - Routine single-indicator news items stay silently in **EWS Tier 1**.
  - When a portfolio company simultaneously hits **DSO > 70 days** and **projected DSCR = 1.12x** under the Ch. 3 FX curve, Layer 3 fires **one EWS Tier 2 Amber alert** to the Advisor.
  - The Advisor delivers a **1.5-page Decision Memo** (BLUF upfront, 3 structured options—*Proactive Refinancing*, *Working-Capital Facility + Covenant Waiver*, or *Accelerated Divestiture*—explicit `Fact`/`Assumption`/`Unknown` tags, and kill triggers). The IC approves Option B in 20 minutes and logs the Decision Record (Ch. 11).

---

## 7. Trade-Offs, Failure Modes & The Strong Counterargument

### 7.1 Core Trade-Offs
- **Brevity vs. Auditable Depth:** Compressing complex regional analysis into 1–2 pages forces ruthless prioritization; the trade-off only works safely when every figure links directly to an auditable technical appendix.
- **Composite Confirmation vs. Speed:** Waiting for $\ge 2$–$3$ corroborating indicators slashes false alarms (`E-CH08-02`), slightly delaying initial alert timing—which is why acute discrete shocks (e.g., sudden regulatory bans or counterparty defaults) bypass composite rules via the **3-Bullet Flash Alert**.

### 7.2 High-Frequency Failure Modes
1. **Buried Decision:** Forcing executives to read four pages of background before learning what vote is requested.
2. **False-Choice Framing:** Presenting one real option next to two absurd straw-man alternatives (violating Decision Quality, `E-CH08-01`).
3. **Orphaned Alerts:** Firing EWS warnings with no named owner or SLA.
4. **Missing Kill Criteria:** Approving capital without writing down in advance what evidence would force a reversal.

### 7.3 The Strong Counterargument: "Senior Leaders Want All the Detail Before Signing"
Analysts often push back: *"If I send a 1–2 page memo, our Investment Director will think we skipped the deep work and ask for every raw table anyway."*

**Our Response (`Judgment`):** Executives rarely complain about clarity; they complain when brevity hides missing rigor. A disciplined 1–2 page memo paired with a **hyperlinked, page-cited Technical Appendix** gives leadership immediate decision clarity while proving that every Layer 2 calculation and VDR footnote is one click away.

---

## 8. Advisor Action Protocol: 6-Step Memo & EWS Gate

1. **Test the 30-Second BLUF:** Can the Investment Director identify the decision needed, recommended option, and top downside in the first 3 lines?
2. **Audit All Six DQ Elements:** Confirm $\ge 2$ genuine alternatives (no single-option advocacy), explicit trade-offs, and named ownership (`E-CH08-01`).
3. **Verify Epistemic Tags & Lineage:** Check that every headline metric carries `Fact` / `Assumption` / `Inference` / `Unknown` status (Ch. 2) and a freshness timestamp (Ch. 10).
4. **Lock In "What Would Change Our Mind":** Require at least two quantitative kill/reversal triggers wired directly into Layer 2 monitoring.
5. **Enforce EWS Contracts:** Reject any EWS alert lacking a composite PPV rule, severity tier (1/2/3), named human owner, and response SLA.
6. **Prune Noisy Alerts Quarterly:** Audit alert dismissal rates and retire or recalibrate any EWI driving cry-wolf fatigue (`E-CH08-02`, Ch. 12).

---

## 9. Evidence Boundaries, Open Unknowns & Cross-References

### Open Unknowns (*And How Your Office Can Know Them*)
- **Optimal Monthly Alert Budget per Executive (`Unknown`):** Executive bandwidth varies across offices. *How to know it:* track Tier 2/3 alert counts and true-action rates over your first 90 days (Ch. 12) and tighten thresholds whenever false alarms exceed agreed limits.
- **Internal Distribution Channel Fit (`Unknown`):** Optimal delivery (portal, encrypted email, chat) depends on firm InfoSec and MNPI rules (Ch. 10). *How to know it:* finalize the *Trigger → Owner → Action* contract first, then clear channels with InfoSec.

### Cross-References
- **Previous Chapter:** [Chapter 5 — Portfolio Management, Value Creation, Restructuring & Exit (Post-Investment)](/chapters/chapter-05/)
- **Next in Learning Path:** [Chapter 7 — Red-Teaming, Failure Modes & Cognitive Bias](/chapters/chapter-07/)
- **Upstream Foundations:** [Chapter 2 — Epistemic Discipline](/chapters/chapter-02/) | [Chapter 3 — Country Macro, Sector Micro & IDSS](/chapters/chapter-03/) | [Chapter 4 — Pre-Investment Underwriting](/chapters/chapter-04/)
- **Evidence Log:** [Chapter 8 Evidence Review](/research/chapter-08-evidence)
- **Downstream Application:** [Chapter 8 — Translating Advisory Needs into Solution Briefs (W5H1)](/chapters/chapter-08/) | [Chapter 11 — Human-in-the-Loop & Decision Accountability](/chapters/chapter-11/) | [Chapter 12 — The 90-Day Roadmap, Evaluation & Maintenance](/chapters/chapter-12/)
