# Advisory Workflow Gap Analysis — 15-Step Investment Director Lifecycle (Phase 3A)

- **Audit Scope:** End-to-end mapping of the 15-step Investment Director advisory workflow against `chapters/chapter-01..11/index.md` and `playbook/*.md` (v1.0 / v1.1)
- **Date:** 2026-12-23
- **Identity Anchor:** *Special Assistant to the Regional Director / AI-IDSS Strategy & Intelligence Advisor* supporting capital and strategic decisions

---

## Executive Summary

Mapping the handbook against the **15-Step Investment Director Advisory Workflow** reveals a clear structural asymmetry:

- **Downstream Governance, Communication & Verification Are Strong (Steps 5, 12, 13, 14, 15):** The handbook excels at epistemic separation, 1–2 page executive memo compression, EWS/kill triggers, Decision Records, and preserving human authority (`Ch. 2, Ch. 8, Ch. 9, Playbook Cards 1–3`).
- **Upstream Problem Framing, Option Generation & Structured Comparison Are Underspecified (Steps 1, 2, 6, 11):** The handbook largely assumes the strategic question, objective hierarchy, and candidate options already exist when a deal teaser or portfolio alert arrives. It lacks dedicated protocols for **decomposing ambiguous strategic questions (Step 1)**, **specifying multi-objective constraints & risk appetite (Step 2)**, **systematically generating creative alternatives via Strategy Tables (Step 6)**, and **comparing multi-attribute trade-offs rigorously without false scoring precision (Step 11)**.
- **Midstream Analytical Engines Need Deeper Non-Financial, Systemic, Sensitivity & Counterparty Rigor (Steps 4, 7, 8, 9, 10):** Intelligence collection lacks Priority Intelligence Requirements (PIRs) and source-reliability grading (Step 4); non-financial and strategic-optionality impacts are underdeveloped compared to financial math (Step 7); systemic feedback loops and strategic counterparty interactions are missing from risk interdependencies (Step 8); sensitivity analysis lacks Tornado/global driver ranking and VoI/Bayesian updating (Step 9); and bias challenge lacks Reference Class Forecasting, formal ACH, and Decision Noise hygiene (Step 10).

---

## 1. Existing Strengths (Verified in Current Repository)

- **Strong Downstream Decision Packaging (`chapters/chapter-08/index.md`, `playbook/one-page-executive-brief.md`):** The 1–2 page Decision Memo and 300–450 word Pocket Card 2 enforce BLUF, options tables, epistemic blocks, and pre-committed kill triggers.
- **Unambiguous Human Decision Authority (`chapters/chapter-09/index.md` §3–5):** The 3-tier HITL/HOTL model, RACI matrix (where AI is *never* `R` or `A`), Override Protocol, and canonical Decision Record cleanly anchor Steps 14 and 15.
- **Disciplined Financial & Macro-Micro Mechanics (`chapters/chapter-05..07/index.md`):** Leading macro indicators (KLR 1998), CRP/$\lambda$, Porter Five Forces, DCF/$\text{RR}=g/\text{ROIC}$, ILPA return triangulation, DSCR break-points, and Altman EM Z''-Score give Steps 3, 7, and 8 a robust financial core.
- **Actionable Field Tools (`playbook/`):** The 15-question IC Bank (`playbook/ic-question-bank.md`) and 6 copy-paste prompts (`playbook/anti-hallucination-prompt-cheatsheet.md`) bridge theory directly into 2–4 minute executive execution.

---

## 2. Complete 15-Step Workflow Coverage & Gap Matrix

| Step | Investment Director Workflow Stage | Coverage Rating | Current Repo Mapping (Exact Files & Sections) | Concrete Gaps & Missing Capabilities | Priority |
|---|---|---|---|---|---|
| **1** | **Understand strategic question** | **Weak / Gap** | `chapters/chapter-01/index.md` (§7, Q1 "Named Decision"); `chapters/chapter-08/index.md` (§3, DQ Element 1 "Appropriate Frame") | No structured **Strategic Question Decomposition Protocol** (e.g., separating *decision trigger*, *scope boundary*, *time horizon*, *reversibility*, and *hidden framing bias* before analysis starts). | **High** |
| **2** | **Define objective & constraints** | **Weak / Gap** | `chapters/chapter-06/index.md` (§2, IPS filter); `chapters/chapter-08/index.md` (§3, DQ Element 4) | Mentions IPS filters and "clear values" abstractly, but lacks a formal **Objective Hierarchy & Hard-vs-Soft Constraint Specification** (return floor, max drawdown/CVaR, liquidity/FX limits, regulatory/ESG red lines, capital-allocation budget). | **High** |
| **3** | **Establish investment context** | **Strong** | `chapters/chapter-05/index.md` (§2–5: Country Macro, FX Regimes, CRP/$\lambda$, Porter Five Forces); `chapters/chapter-06/index.md` (§3.2 Asset-Class Economics) | Strong macro-micro foundation; minor gap in capturing **capital-market cycle regime & competitive bidding environment** (auction intensity / strategic rival posture). | **Medium** |
| **4** | **Gather & assess intelligence** | **Partial** | `chapters/chapter-03/index.md` (§2 RAG); `chapters/chapter-04/index.md` (§1–4 Lineage, Freshness, Bias, ACLs); `playbook/anti-hallucination-prompt-cheatsheet.md` (Prompts 1–4) | Strong technical data governance, but lacks **Intelligence Tradecraft**: no **Priority Intelligence Requirements (PIRs)**, no **2-axis Source Reliability × Information Credibility grading** for non-audited market/channel intelligence, and no **VoI gating** to stop low-value collection. | **High** |
| **5** | **Separate evidence, assumptions & uncertainties** | **Strong (Gap on VoI & Estimates)** | `core/epistemic-model.md`; `chapters/chapter-02/index.md` (§2–4, §7); `playbook/one-page-executive-brief.md` | Strong 8-type tagging and ICD 203 Likelihood/Confidence split; missing explicit **Estimate / Hypothesis / Probability** sub-typing, **Knightian uncertainty boundary**, and **VoI ranking** of unknowns. | **Critical** |
| **6** | **Develop alternative options** | **Weak / Gap** | `chapters/chapter-08/index.md` (§3, DQ Element 2 "$\ge 2$ real alternatives"); `playbook/one-page-executive-brief.md` (§4, Options A/B/C) | Demands $\ge 2$ options in the memo, yet provides **zero methodology for generating creative strategic alternatives** (e.g., **Strategy Generation Table** varying ticket size, capital instrument, tranche staging/real options, hedging, and governance rights—preventing binary Invest/Pass traps). | **Critical** |
| **7** | **Analyze financial & non-financial implications** | **Partial (Financial Strong / Non-Financial Thin)** | `chapters/chapter-05..07/index.md` (DCF, WACC/$\lambda$, IRR/MOIC/DPI, DSCR, Value Bridge); `chapters/chapter-06/index.md` (§8 "off-model unknowns") | Financial math is rigorous, but **non-financial implications** (strategic optionality / real options, regulatory/political capital, reputation, organizational bandwidth, ecosystem/portfolio synergies, stakeholder alignment) are treated only as unstructured caveats rather than structured analytical dimensions. | **High** |
| **8** | **Evaluate risks & interdependencies** | **Partial** | `chapters/chapter-05/index.md` (§6 Transmission Matrix); `chapters/chapter-07/index.md` (§4.2 Longin & Solnik bear-market correlation); `chapters/chapter-10/index.md` (§3) | Captures cross-portfolio macro correlation well, but omits **System Dynamics feedback loops & delays** (second-order contagion), **multi-hop Entity Knowledge Graph dependencies** (shared guarantors/SPVs/suppliers), and **Game-Theoretic counterparty/regulatory reactions**. | **High** |
| **9** | **Conduct scenario & sensitivity analysis** | **Partial** | `chapters/chapter-03/index.md` (§3 Scenario Engine); `chapters/chapter-05/index.md` (§7); `chapters/chapter-06/index.md` (§4.4 DSCR stress grid) | Uses ad-hoc 2-factor shocks; lacks **Tornado single-driver sensitivity ranking**, **global interaction checks** (Borgonovo & Plischke, 2016), **structured Scenario Planning** (Schoemaker, 1995), and **Bayesian scenario-weight updating**. | **Critical** |
| **10** | **Challenge assumptions & cognitive biases** | **Strong (Targeted Gaps)** | `chapters/chapter-10/index.md` (§4–5 Tversky & Kahneman, Klein Premortem, 15-Point Checklist); `playbook/anti-hallucination-prompt-cheatsheet.md` (Prompt 5) | Strong premortem and anchoring defenses; missing **formal ACH disconfirmation matrix** (Heuer, 1999), **Reference Class Forecasting / Outside View** (Flyvbjerg, 2006), **Prospect Theory loss-aversion audit** (Ch. 7), **Decision Noise hygiene** (Kahneman et al., 2021), and **Bansal et al. (2021) AI-explanation over-reliance defense**. | **High** |
| **11** | **Compare alternatives & trade-offs** | **Partial / Weak** | `chapters/chapter-08/index.md` (§3.1 Trade-Off Matrix); `playbook/one-page-executive-brief.md` (§4) | Provides a clean 3-row options table, but lacks a disciplined **Multi-Criteria Trade-Off Comparison Protocol** (dominance screening, explicit value-trade-off frontier between Return, Downside/CVaR, Liquidity/DPI, Reversibility, and Strategic Fit per Keeney & Raiffa, 1976—without arbitrary weighted-sum theater). | **High** |
| **12** | **Produce structured recommendation** | **Strong** | `chapters/chapter-08/index.md` (§3.1 6-Part Decision Memo); `playbook/one-page-executive-brief.md` (Card 2); `playbook/anti-hallucination-prompt-cheatsheet.md` (Prompt 6) | Excellent synthesis structure; only minor upgrade needed to display **VoI status** ("is remaining uncertainty worth delaying the vote?") and **Bayesian prior-to-posterior shift** cleanly in the brief. | **Medium** |
| **13** | **Identify conditions, triggers & monitoring indicators** | **Strong** | `chapters/chapter-05/index.md` (§3, §6 KLR EWS); `chapters/chapter-07/index.md` (§2, §4); `chapters/chapter-08/index.md` (§4 Tier 1/2/3 EWS & Trigger-Owner-Action-SLA); `playbook/one-page-executive-brief.md` (§5) | Strong kill-trigger and EWS contracts; strengthen by explicitly wiring **Bayesian PPV / base-rate calibration** into Tier 2/3 triggers and linking **decision-tree contingent actions** (real-option exercise/abandonment triggers). | **Medium** |
| **14** | **Record rationale & evidence** | **Strong** | `chapters/chapter-09/index.md` (§5.2 Canonical Decision Record); `chapters/chapter-11/index.md` (§3–4) | Strong Decision Record schema; enhance by adding **explicit probability forecasts (for Brier-score calibration)**, **Reference Class benchmark**, and **W3C PROV-DM lineage IDs** so post-mortems test predictive calibration quantitatively. | **Medium** |
| **15** | **Preserve final decision authority with Investment Director** | **Strong** | `chapters/chapter-01/index.md` (§4–5); `chapters/chapter-09/index.md` (§3–5 RACI, HITL Tiers, Override Protocol); `playbook/index.md` (Ground Rule 4) | Rock-solid non-transferable single human `A` ownership; enhance by tracking **override-outcome value-add** over 4–8 quarters so leadership learns *where* human intuition beats vs. lags Layer 2 models. | **Low** |

---

## 3. Evidence from the Current Repository

- **Evidence of Upstream Framing Gap (Steps 1–2):** `chapters/chapter-01/index.md` (§3) starts the 5-stage Investment Decision Lifecycle at **Stage 1: Signal Ingestion**, bypassing *Problem Framing & Objective/Constraint Definition* entirely! While §7 includes a 5-question gate for evaluating AI *projects*, there is no analogous intake protocol for framing an *investment decision* before intelligence gathering begins.
- **Evidence of Option-Generation Gap (Step 6):** `chapters/chapter-08/index.md` (§3) cites Spetzler's Element 2 (*Creative, Meaningful Alternatives*) and warns against "straw-man alternatives" (§7.2), yet neither Ch. 6 nor Ch. 8 provides a structured tool (like a Strategy Generation Table or deal-structuring matrix) to *create* genuinely distinct options beyond "Approve / Re-Price / Pass."
- **Evidence of Non-Financial & Sensitivity Gaps (Steps 7–9):** `chapters/chapter-06/index.md` (§4.4, §6) tests a single synthetic stress pair (`+10% FX + 150 bps rate`), and `chapters/chapter-08/index.md` (§3.1) leaves non-financial strategic factors compressed inside a single "Key Downside / Reversibility" column.

---

## 4. Proposed Improvements (Closing the End-to-End 15-Step Loop)

1. **Upgrade the Ch. 1 Decision Lifecycle from 5 Stages to a Framed 6-Stage Loop (Fixing Steps 1–2):** Insert **Stage 0: Strategic Framing, Objectives & Constraints** *ahead of* Signal Ingestion in `chapters/chapter-01/index.md` (§3), supported by a 1-page **Decision Framing Charter** (Strategic Question, Hard Constraints, Risk Budget, Reversibility Tier, Priority Intelligence Requirements).
2. **Add a Deal & Strategy Option-Generation Table (Fixing Step 6 & Step 11):** Introduce a reusable **Strategy Generation Table** in `chapters/chapter-06/index.md` & `chapters/chapter-08/index.md` combining five structuring levers (*Capital Instrument, Tranche/Real-Option Staging, FX/Rate Risk Transfer, Governance/Covenant Controls, Exit/Liquidity Path*) plus a **Dominance & Trade-Off Frontier** check (Keeney & Raiffa, 1976) that eliminates dominated options before IC review.
3. **Introduce a Structured Non-Financial & Strategic Impact Scorecard (Fixing Step 7):** Pair Layer 2 deterministic financials in Ch. 6 & Ch. 8 with five explicit non-financial dimensions: *(1) Strategic Optionality / Real-Option Value, (2) Regulatory & Political Durability, (3) Governance / Related-Party Integrity, (4) Portfolio Synergy / Concentration Impact, and (5) Execution & Bandwidth Load*.
4. **Embed Tornado Sensitivity + VoI Triage + Bayesian Updating into Midstream Analysis (Fixing Steps 4, 5, 9):** Require Layer 2 to output a **Tornado Driver Chart** (ranking top-5 value/DSCR sensitivities) alongside multi-factor scenarios, apply a **3-Question VoI Filter** to all `Unknown`s, and track **Prior → Evidence → Posterior** belief shifts across diligence milestones.
5. **Strengthen Challenge & Calibration Loops (Fixing Steps 8, 10, 14):** Add a **System Feedback & Counterparty Reaction Check** (Ch. 5/7), **ACH + Reference Class Forecasting + Decision Noise Hygiene** (Ch. 2/6/10), and **Brier-Score Calibration Fields** inside the Ch. 9 Decision Record.

---

## 5. Expected Impact on the Investment Director's Decisions

- **Stops Solving the Wrong Problem Fast:** Adding Stage 0 (Steps 1–2) prevents deal teams and AI pipelines from spending weeks analyzing a transaction framed around the wrong strategic objective or incompatible with portfolio constraints.
- **Breaks Binary "Yes/No" Committee Traps:** Strategy Generation Tables and Real-Option structuring (Steps 6–7, 11) systematically convert high-risk deals into structured, asymmetric opportunities (e.g., staged tranches, downside floors, convertible structures) rather than forcing crude Approve-or-Pass votes.
- **Compounds Institutional Judgment Over Time:** Closing the loop from Step 1 (Framing) through Step 14 (Calibrated Decision Records with Brier tracking) builds a measurable institutional memory unique to the Investment Director's regional portfolio.

---

## 6. Priority Summary

| Workflow Cluster | Steps Covered | Priority |
|---|---|---|
| **Epistemic VoI, Scenario/Sensitivity Rigor & Option Generation** | Steps 5, 6, 9 | **Critical** |
| **Upstream Framing, Intelligence Tradecraft, Non-Financials, Interdependencies, Bias/Noise & Trade-Off Comparison** | Steps 1, 2, 4, 7, 8, 10, 11 | **High** |
| **Context Enhancement, Memo Polish, Bayesian EWS & Calibration Records** | Steps 3, 12, 13, 14 | **Medium** |
| **Final Decision Authority Preservation (Already Strong — Override Value-Add Telemetry Only)** | Step 15 | **Low** |
