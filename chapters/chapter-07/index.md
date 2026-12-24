# Chapter 7: Red-Teaming, Failure Modes & Cognitive Bias

> **Status:** v3.0 (v2.0 Academic Deepening — [ADR 0003](/decisions/0003-v2-academic-and-decision-science-deepening): adds Decision Noise Hygiene, Bansal et al. 2021 Explanation-Induced Over-Reliance, Dietvorst et al. 2015 Citation & Repaired Drift/Regime DOIs) | **Part III — Intelligent Advisory & Decision Resilience** | **Class:** **CORE**

---

## 1. Executive Snapshot

- **Core Question:** How can we systematically break an AI-assisted recommendation before markets or operational reality do it for us?
- **Core Mechanism:** Across all three layers of the 3-Layer Executive Mental Model (Ch. 1; technical enablers detailed in Ch. 9–10), AI-IDSS failures rarely announce themselves with an error screen; they fail **silently and fluently** through six technical failure modes (*Data Drift, Model/Concept Drift, Structural Regime Shift, Hallucination, Silent Staleness, and Indirect Prompt Injection*) compounded by human cognitive traps (*Automation Bias, Algorithm Aversion, Anchoring, and Redundant-Signal Overconfidence*). **Structured Red-Teaming** inverts normal advocacy by using **Prospective Hindsight (Premortems)** (`E-CH10-02`) to hunt for hidden break-points before capital is committed.
- **Executive Takeaway:** Never treat a clean historical backtest as proof of future resilience. Before any Gate Tier 3 capital commitment (Ch. 11), run a structured **Red-Team & Premortem Protocol**—starting from the assumption that the investment has *already failed*—to surface the exact macro, micro, data, or governance crack that breaks the thesis.

::: tip Evidence Boundary
Cognitive bias mechanisms (anchoring, representativeness, availability, and redundant-input overconfidence) are grounded in Tversky & Kahneman (1974, *Science*, `E-CH10-01`); decision noise hygiene is grounded in Kahneman, Sibony & Sunstein (2021, `E-CH10-04`); automation bias (*omission* vs. *commission* errors), algorithm aversion, and explanation-induced over-reliance are grounded in Parasuraman & Manzey (2010, `E-CH01-03`), Dietvorst, Simmons & Massey (2015, `E-CH01-06`), and Bansal et al. (2021, *ACM CHI*, `E-CH10-04`); premortem prospective hindsight is grounded in Klein (2007, *Harvard Business Review*, `E-CH10-02`); concept drift and structural regime switching are grounded in Gama et al. (2014, *ACM Computing Surveys*) and Hamilton (1989, *Econometrica*, `E-CH10-03`). Firm-specific loss-reduction rates and novel geopolitical shock timing remain `Unknown`.
:::

---

## 2. The Evergreen Resilience Radar: What You Must Watch

| Failure Domain | What You Must Watch (Time-Independent) | Red Flag (Silent Failure Signal) | Required Red-Team Defense |
|---|---|---|---|
| **Data & Concept Drift (`E-CH10-03`)** | Gradual shift in input distributions, missing fields, or decaying forecast accuracy | Backtest looks pristine, but live error variance widens quarter-over-quarter | Continuous out-of-sample drift tracking & Layer 1 freshness audits (Ch. 10) |
| **Structural Regime Shift (`E-CH10-03`)** | Abrupt shift in interest rates, FX regime, inflation, or regulatory policy | Model trained exclusively in low-rate/low-vol years extrapolated into tightening | Run nonstationary Ch. 3 macro shock & Ch. 5 bear-market correlation stress tests |
| **LLM Fluency & Hallucination** | Confident prose without page-level citations or deterministic Layer 2 math | Executive team accepts unverified narrative because it reads smoothly (Ch. 2) | Enforce strict epistemic tagging & source-verification spot checks |
| **Automation Bias vs. Algorithm Aversion** | **Omission/commission errors** (blind reliance) OR permanent dismissal after one minor miss | 0% override rate (rubber-stamping) OR chronic silent dismissal of valid warnings | Blind human first-pass judgment + transparent Layer 2 math lineage |
| **Anchoring & Redundant Inputs (`E-CH10-01`)** | Initial pitch/AI numbers dominating debate; 10 correlated metrics all flashing "Green" | IC debates ±5% around seller's valuation instead of challenging base assumptions | Force independent downside build & strip redundant/correlated indicators |

---

## 3. The AI-IDSS Failure Mode Catalog: Drift vs. Regime Shift

A critical diagnostic distinction for any advisor is telling **gradual drift** apart from an abrupt **structural regime shift** (`E-CH10-03`):

| Failure Mode | Underlying Mechanism | How It Manifests in Investment AI-IDSS | Diagnostic & Remedy |
|---|---|---|---|
| **1. Data Drift** | Input feature distributions shift (e.g., new accounting standard, changed customer mix) | Layer 2 ratios subtly misclassify credit or margin health | Audit Layer 1 schema & input distributions (Ch. 10); re-map inputs |
| **2. Concept / Model Drift (`Gama et al., 2014`)** | Statistical relationship between inputs and target outcomes decays over time | Screening or scoring model loses predictive power on recent deals | Monitor rolling out-of-sample error & override KRI (Ch. 11); retrain/recalibrate |
| **3. Structural Regime Shift (`Hamilton, 1989`)** | Macro/market environment switches nonstationarily (e.g., easy credit → tightening, FX peg break) | Correlations spike asymmetrically (Ch. 5 Longin & Solnik) and historical backtests fail simultaneously | **Do not merely retrain on old data**—switch to deterministic stress scenarios (Ch. 3–4) and human judgment |
| **4. Hallucination & Retrieval Miss** | LLM fabricates citations or RAG retrieves superseded draft instead of signed contract (Ch. 9) | IC memo cites wrong covenant clause or outdated revenue figure | Enforce deterministic Layer 2 math, ACL version pinning, and page-level verification |
| **5. Silent Staleness** | Data pipeline fails quietly without alerting users (Ch. 10) | EWS displays "Green" using 45-day-old FX or reserve data | Hard freshness TTLs that degrade display to `STALE / UNKNOWN` automatically |
| **6. Indirect Prompt Injection (`OWASP LLM01`, Ch. 10)** | Adversarial instructions embedded in external filings, web pages, or sell-side teasers | LLM alters summary tone, suppresses risk flags, or leaks instructions | Strict separation of untrusted retrieved text from system prompts; human citation check |

---

## 4. How AI Amplifies Human Cognitive Biases

AI does not eliminate human bias—poorly designed AI interfaces **turbocharge** the exact heuristics documented by **Tversky & Kahneman (1974)** (`E-CH10-01`) and **Parasuraman & Manzey (2010)** (`E-CH01-03`):

1. **Anchoring Amplification (`E-CH10-01`):** Tversky & Kahneman proved that initial reference numbers pull final judgments even when arbitrary—and financial incentives do not erase the effect. When an AI-IDSS displays a single headline valuation or "8.5/10 Deal Score" at the top of a memo, the entire Investment Committee anchors around that number. *Countermeasure:* present **ranges and downside break-points**, never single-point scores, and collect independent human views *before* displaying the AI output.
2. **Illusion of Validity from Redundant Signals (`E-CH10-01`):** Showing six highly correlated bullish indicators (e.g., GDP growth, retail sales, PMI, equity index, ad spend, consumer confidence—all driven by the same credit cycle) **increases human overconfidence while reducing predictive accuracy** (`E-CH10-01`). *Countermeasure:* require genuinely independent orthogonal checks (macro + micro + cash flow + governance).
3. **Automation Bias — Omission & Commission (`E-CH01-03`):** Executives commit *omission errors* when they ignore deteriorating off-model governance because the AI dashboard stayed green, and *commission errors* when they approve a flawed AI recommendation despite contradictory footnotes.
4. **Algorithm Aversion (The Mirror Trap — Dietvorst, Simmons & Massey, 2015, `E-CH01-06`):** The opposite extreme of blind reliance is *executive dismissal*—permanently abandoning a valid deterministic early-warning engine after a single understandable false alarm. Calibrating expectations transparently (noise-to-signal ratio and Bayesian PPV, Ch. 3 & Ch. 6) prevents both blind trust and premature rejection.
5. **Explanation-Induced Over-Reliance (Bansal et al., 2021, `E-CH10-04`):** A seductive misconception in enterprise AI is that *"asking the LLM to explain its reasoning"* lets executives catch errors. Controlled ACM CHI experiments prove the opposite: **fluent AI explanations systematically increase human acceptance of AI recommendations even when the AI is wrong**, preventing true human–AI complementarity. *Countermeasure:* never rely on narrative explainability as a safety net—enforce **blind first-pass human judgment** before revealing AI prose, and verify deterministic Layer 2 math and primary-source citations independently.
6. **Decision Noise vs. Cognitive Bias (Kahneman, Sibony & Sunstein, 2021, `E-CH10-04`):** Even an unbiased committee suffers from *decision noise*—unwanted variability where two identical deals receive different verdicts depending on meeting order, reviewer mood, or vocal first-speakers. Apply three lightweight **Decision Hygiene** rules on every Tier 2/3 review: (a) evaluate deals against the same structured multi-attribute criteria (Ch. 4 & Ch. 6), (b) collect independent written risk assessments *before* group debate or AI display, and (c) delay holistic final judgment until verified facts and Layer 2 outputs are on the table.

---

## 5. The Structured Red-Team & Premortem Protocol

Drawing on **Gary Klein's Project Premortem** (2007, *Harvard Business Review*, `E-CH10-02`)—a practical risk technique informed by laboratory behavioral research on prospective hindsight (**Mitchell, Russo & Pennington, 1989**, *Journal of Behavioral Decision Making*, which found that while temporal perspective alone had relatively little independent influence, framing an outcome as *certain* rather than uncertain produced longer, more specific explanations)—and **NIST AI RMF / AI 600-1** adversarial testing (`E-CH10-04`), every Gate Tier 3 decision (Ch. 11) must pass a repeatable **4-Step Red-Team Protocol** *(note: applying premortems to Investment Committee red-teaming is a practical institutional inference, not an empirical investment-industry benchmark)*:

```mermaid
flowchart LR
    S1["1. Assign Independent<br/>Red-Team Challenger<br/>(Not Deal Sponsor)"] --> S2["2. Run 20-Min Premortem<br/>'Assume This Deal Failed<br/>Catastrophically in 24 Months'"]
    S2 --> S3["3. Attack 15-Point<br/>Technical, Economic &<br/>Governance Checklist"]
    S3 --> S4["4. Log Findings &<br/>Mandatory Mitigations<br/>in Decision Record (Ch. 11)"]
```

### 5.1 The 15-Question AI-IDSS Red-Team Checklist

**A. Epistemic & Data Integrity (Ch. 2 & Ch. 10)**
1. Which headline numbers are verified `Fact` from audited sources vs. management `Assumption` or LLM `Inference`?
2. What is the oldest data timestamp feeding this memo—could any key macro, FX, or working-capital feed be silently stale?
3. Did RAG retrieval inspect the *final signed* contract/audited footnotes, or could a superseded draft or untrusted external document be contaminating the index?

**B. Technical & Model Resilience (Ch. 9 & Ch. 7)**
4. Were all valuation, WACC/$\lambda$, DSCR, and return calculations executed deterministically in Layer 2 (zero LLM math)?
5. Does the model rely on historical backtests drawn exclusively from a single benign macro regime?
6. Are multiple "Green" indicators actually redundant proxies for the same underlying factor (`E-CH10-01`)?

**C. Macro, Micro & Core Business Break-Points (Ch. 3–5)**
7. If local currency depreciates 15% and rates rise 200 bps simultaneously, where does **DSCR break below 1.0x**?
8. Is Country Risk Premium scaled by company-specific operational exposure ($\lambda$) and currency-consistent with cash flows?
9. Does Terminal Value respect Damodaran's reinvestment constraint ($\text{RR} = g / \text{ROIC}$), or is perpetual growth fabricated?
10. If input costs jump, how many quarters of margin compression occur before buyer power allows price pass-through (Porter Five Forces)?
11. How does this asset correlate with existing portfolio holdings during a regional bear market (Longin & Solnik)?

**D. Governance, Bias & Reversibility (Ch. 6 & 11)**
12. What is the single strongest argument for **passing** on this deal (or **exiting** this holding) today?
13. Did we form independent human risk judgments *before* anchoring on the AI recommendation?
14. What undisclosed off-model risk (related-party governance, regulatory cap, promoter integrity), **second-order feedback loop** (Ch. 3/7), or **strategic counterparty/rival reaction** (Ch. 3–5) could invalidate the thesis?
15. Are our *"What Would Change Our Mind"* kill triggers, **VoI triage verdict**, probabilistic forecast band, and named Accountable (`A`) owner logged in the Decision Record?

---

## 6. Composite Illustrative Scenario: A Premortem Saves a Regional Expansion

> **Label:** *Composite Illustrative Scenario* (synthetic walkthrough demonstrating premortem red-teaming).

An investment team proposes backing a regional consumer-fintech expansion across two ASEAN markets. Historical delinquency models trained on a 4-year post-pandemic credit boom forecast a clean **3.2% default rate (Illustrative)**, and the AI memo recommends approval.
- **Premortem Challenge (`E-CH10-02`):** The Advisor convenes a 30-minute red-team session assuming *"24 months from now, this portfolio lost 40% of its equity."*
- **Three Hidden Cracks Surfaced:**
  1. **Regime Shift Blindness:** The credit-scoring model had never observed a high-inflation / rising-rate tightening cycle (`E-CH10-03`).
  2. **Redundant Signals:** Four "independent" approval metrics were all proxies for recent urban wage growth (`E-CH10-01`).
  3. **Omission Error:** The AI stayed green because draft local regulatory caps on consumer-lending APRs were not yet wired into Layer 1.
- **Outcome:** Instead of rejecting the sector blindly, the IC approves a **capped pilot tranche (30% of original ticket)** gated on a 6-month vintage delinquency audit and formal regulatory-cap clearance.

---

## 7. Trade-Offs, Failure Modes & The Strong Counterargument

### 7.1 Core Trade-Offs
- **Adversarial Rigor vs. Team Cohesion:** Red-teaming can feel politically abrasive if deal teams interpret challenges as personal attacks; institutionalizing it as a **mandatory, non-personal protocol** on all Tier 3 deals removes personal friction.
- **Red-Team Scope vs. Speed:** Running a full 15-point premortem on trivial operational updates wastes bandwidth; restrict full red-team sessions to Gate Tier 3 material/irreversible decisions (Ch. 11).

### 7.2 High-Frequency Failure Modes
1. **Theater Red-Teaming:** Testing only mild, comfortable scenarios guaranteed to pass while avoiding the true thesis-killer.
2. **Post-Hoc Rationalization:** Dismissing past red-team misses as "unpredictable bad luck" without updating Layer 1 feeds or Layer 2 stress rules.
3. **Sponsor-Led Red-Teaming:** Asking the deal champion to red-team their own favorite transaction (violating SR 11-7 independence, Ch. 11).

### 7.3 The Strong Counterargument: "Red-Teaming Breeds Cynicism and Paralysis"
Growth-oriented partners sometimes argue: *"If you always imagine failure first, committees become overly defensive, kill every bold regional opportunity, and underperform competitors."*

**Our Response (`Judgment`):** The goal of red-teaming is **not** to say "no" to every risk—it is to ensure you **only take risks you consciously understand and are paid for**. A deal that survives a rigorous premortem actually earns *higher* IC conviction and cleaner protective covenants than a deal waved through on unchallenged optimism.

---

## 8. Advisor Action Protocol: 6-Step Red-Team Execution

1. **Gate by Materiality:** Mandate full red-team premortems for all Gate Tier 3 capital commitments, restructurings, and major model launches; exempt trivial Gate Tier 1 updates.
2. **Enforce Challenger Independence:** Appoint a red-team lead outside the deal sponsor's reporting line (Ch. 11).
3. **Collect Blind First-Pass Views:** Have IC reviewers note key risks *before* seeing the AI recommendation to curb anchoring (`E-CH10-01`).
4. **Run the 20-Minute Premortem:** Frame the session as *"assume this failed in 24 months—write down why"* (`E-CH10-02`).
5. **Audit All 15 Checklist Items:** Verify technical drift/regime boundaries, macro/micro break-points, and off-model governance risks.
6. **Close the Loop in Decision Records:** Log red-team findings, required mitigations, and kill triggers directly into the Ch. 11 Decision Record.

---

## 9. Evidence Boundaries, Open Unknowns & Cross-References

### Open Unknowns (*And How Your Office Can Know Them*)
- **Empirical Loss-Avoidance ROI of Red-Teaming in Your Specific Portfolio (`Unknown`):** While behavioral research shows certainty-framed explanation generates more specific failure reasons (Mitchell, Russo & Pennington, 1989; adapted into project premortems by Klein, 2007, `E-CH10-02`), no universal empirical loss-avoidance benchmark exists for private-market Investment Committees—actual impact varies by mandate and team candor. *How to know it:* track pre-identified red-team risks against realized 12–24 month portfolio outcomes in Decision Records (Ch. 12).
- **Timing of Novel Geopolitical or Regulatory Shocks (`Unknown`):** Unprecedented shocks cannot be predicted from historical data. *How to know it:* test *portfolio survivability* and liquidity buffers rather than chasing point probabilities.

### Cross-References
- **Previous Chapter:** [Chapter 6 — Decision Memos & Early Warning Systems](/chapters/chapter-06/)
- **Next in Learning Path:** [Chapter 8 — Translating Advisory Needs into Solution Briefs (The W5H1 Framework)](/chapters/chapter-08/)
- **Upstream Foundations:** [Chapter 1 — Automation Bias](/chapters/chapter-01/) | [Chapter 2 — Epistemic Discipline](/chapters/chapter-02/) | [Chapter 3 — Macro-Micro Shocks](/chapters/chapter-03/)
- **Evidence Log:** [Chapter 10 Evidence Review](/research/chapter-10-evidence)
- **Downstream Governance & Rollout:** [Chapter 11 — HITL & Decision Accountability](/chapters/chapter-11/) | [Chapter 12 — The 90-Day Roadmap, Evaluation & Maintenance](/chapters/chapter-12/)
