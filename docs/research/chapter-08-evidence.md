# Evidence Review — Chapter 8: Decision Memos & Early Warning Systems

> **ADR 0004 Chapter Mapping:** Backs **Chapter 6** (Part III — *CORE*; migrated from Legacy Ch. 8). Preserved filename & `E-CH08-xx` IDs per ADR 0004.

- **Target chapter:** Chapter 8 (Part IV — Executive Operations & Governance)
- **Reviewer:** Book OS Research & Evidence Pass
- **Verification date:** December 22, 2026
- **Scope:** Authoritative decision-analysis, human-factors alarm-reliability, and intelligence-communication scholarship governing executive decision memos (*pull mode*) and early warning systems (*push mode*).

---

## 1. Evidence Registry

### `E-CH08-01` — Six Elements of Decision Quality & Anti-Advocacy Framing (Howard; Spetzler, Winter & Meyer)
- **Citations:**
  - Spetzler, C., Winter, H., & Meyer, J. (2016), building on Howard, R. A. (Stanford University). *Decision Quality: Value Creation from Better Business Decisions*. Wiley. (`https://www.oreilly.com/library/view/decision-quality/9781119144670/c02.xhtml`)
  - Illinois Institute of Technology — Center for Decision Quality. *What Is Decision-Making?* (`https://www.iit.edu/decision-quality-center/what-decision-making`)
- **Key Verified Findings:**
  - A high-quality executive decision requires **six interconnected elements** (the decision chain is only as strong as its weakest link):
    1. **Appropriate Frame:** Defining the exact decision problem at the right strategic level.
    2. **Creative, Meaningful Alternatives:** Presenting real, doable, mutually exclusive choices (including "do nothing / pass" or structured alternatives)—explicitly rejecting *advocacy-based* single-option pitches.
    3. **Relevant and Reliable Information:** Drawing on unbiased evidence while surfacing material uncertainties and unknowns.
    4. **Clear Values and Trade-Offs:** Stating explicit capital, risk, and opportunity-cost preferences.
    5. **Sound Reasoning:** Logically connecting information, values, and alternatives.
    6. **Commitment to Action:** Clear decision ownership and execution follow-through.
  - **Decisions vs. Outcomes:** Under uncertainty, Decision Quality must be judged *at the moment of decision*—not purely by hindsight outcomes.
- **Evidence Boundary:** Decision Quality governs structured high-stakes choices; during acute operational emergencies, compressed flash alerts precede full 6-element memos.
- **Used in Chapter 8 for:** Structuring the canonical 1–2 Page Executive Decision Memo and eliminating single-option advocacy decks.

### `E-CH08-02` — Cry-Wolf Effect, Probability Matching & Workload Degradation in Warning Systems (Breznitz, 1984; Bliss, Gilson & Deaton, 1995)
- **Citations:**
  - Breznitz, S. (1984). *Cry Wolf: The Psychology of False Alarms*. Hillsdale, NJ: Lawrence Erlbaum Associates.
  - Bliss, J. P., Gilson, R. D., & Deaton, J. E. (1995). *Human probability matching behaviour in response to alarms of varying reliability*. Ergonomics, 38(11), 2300–2312. (`https://www.tandfonline.com/doi/abs/10.1080/00140139508925269`)
  - Anesthesia Patient Safety Foundation (APSF) (2019). *Alarm Fatigue and Patient Safety* (synthesizing Breznitz 1984; Bliss, Gilson & Deaton 1995; Bliss & Dunn 2000). (`https://www.apsf.org/article/alarm-fatigue-and-patient-safety/`)
- **Key Verified Findings:**
  - **Probability Matching (~90% of operators):** In controlled experiments across alarm reliabilities (25%, 50%, 75% true alarms), roughly **90% of human operators do not respond to all alarms**; instead, they match their response frequency to the expected probability that an alarm is true.
  - **Cry-Wolf Degradation:** Low true-alarm reliability (high false-alarm rates) degrades human response **frequency, speed, and accuracy**, causing decision-makers to mistrust and ignore genuine alerts.
  - **Workload Amplification:** Under high primary-task cognitive workload (characteristic of senior regional executives), operators prioritize primary tasks at the expense of checking unreliable alarms.
  - **Design Remedy:** Raising visual/auditory "urgency" (e.g., turning every warning red) without improving underlying **Positive Predictive Value (PPV)** only adds stress; sustainable EWS design requires high-reliability composite triggers paired with transparent likelihood indicators.
- **Evidence Boundary:** Laboratory experiments stem from aviation, nuclear, and clinical human-factors domains; exact response-rate percentages in investment committees are not empirically fixed, though the underlying attentional and cry-wolf mechanisms generalize directly to executive dashboards.
- **Used in Chapter 8 for:** Grounding EWS tiering, false-alarm budgets, and mandatory *Trigger → Owner → Action* contracts.

### `E-CH08-03` — Strategy-Generation Tables & Multi-Criteria Trade-Offs (Howard, 1988; Keeney & Raiffa, 1976)
- **Citations:**
  - Howard, R. A. (1988). *Decision Analysis: Practice and Promise*. *Management Science*, 34(6):679–695 (`doi:10.1287/mnsc.34.6.679`).
  - Keeney, R. L., & Raiffa, H. (1976). *Decisions with Multiple Objectives: Preferences and Value Tradeoffs*. Cambridge University Press (ISBN `978-0521438835`).
- **Key Verified Findings:**
  - **Strategy-Generation Tables:** Decomposing a complex strategic choice into discrete decision areas (columns) and options (rows) enables teams to synthesize genuinely distinct composite strategies rather than anchoring on binary Approve/Pass choices.
  - **Multi-Attribute Trade-Offs & Dominance:** Comparing alternatives across conflicting objectives (return, downside floor, liquidity, reversibility, strategic fit) starts by eliminating strictly dominated options and surfacing explicit trade-offs—avoiding arbitrary weighted-sum scores that hide value judgments behind fake decimals.
- **Used in Chapter 8 for:** Closing Workflow Steps 6 and 11 inside the Executive Decision Memo.

### `E-CH08-04` — Cross-Chapter Anchors (Reused)
- **Citations:** ODNI ICD 203 Analytic Standards (`E-CH02-02`), VoI (`E-CH02-06`), Bayesian updating (`E-CH02-07`), Kaminsky–Lizondo–Reinhart (1998) noise-to-signal ratio (`E-CH05-01`), BCBS 239 timeliness & accuracy (`E-CH04-01`).

---

## 2. Explicit Unknowns & Boundaries

1. **Exact Optimal Alert Volume per Regional Executive (`Unknown`):** Executive bandwidth varies by portfolio size and committee cadence. *How your office can know it:* log monthly alert counts, true-positive action rates, and executive dismissal rates for 90 days (Ch. 11), and prune any EWI whose 6-month true-action rate falls below your agreed floor.
2. **Enterprise Notification Tooling & Delivery Channels (`Unknown` / Out of Scope):** Whether alerts route through email, Slack/Teams, mobile executive apps, or an internal IC portal depends on firm IT security policies (Ch. 4). *How your office can know it:* bind the *Trigger → Owner → Action* contract first, then map channels with InfoSec.
