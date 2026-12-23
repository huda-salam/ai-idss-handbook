# Chapter Brief — Chapter 7: Red-Teaming, Failure Modes & Cognitive Bias

## Identity

- **Chapter:** 7 (Part III — Intelligent Advisory & Decision Resilience | Class: **CORE**; migrated from Legacy Ch. 10 per ADR 0004)
- **Purpose:** Equip advisors with a structured catalog of AI-IDSS failure modes and a repeatable *Red-Team Protocol* to stress-test recommendations before capital is committed.
- **Reader capability improved:** Run objective red-team sessions that uncover regime shifts, model drift, automation bias, and hidden assumptions.
- **Primary question:** How can we systematically break an AI-assisted recommendation before markets or operational reality do it for us?
- **Related questions:** How do we tell model drift apart from a macro regime shift? When does AI amplify executive confirmation bias?

## Knowledge

### Canonical concepts
- AI-IDSS Failure Mode Catalog (Data Drift, Model Drift, Regime Shift, Hallucination, Silent Staleness)
- Cognitive Bias Amplification (*Automation Bias*, *Confirmation Bias*, *Anchoring*)
- Red-Team Protocol

### Claims
| Claim | Type | Evidence required | Canonical source |
|---|---|---|---|
| Automation bias leads decision-makers to miss contradictory evidence when systems output confident recommendations | Evidence / Principle | Human-automation interaction literature | `research/evidence/chapter-10-evidence.md` (`E-CH10-01`, `E-CH10-02`) + Parasuraman & Manzey (2010) |
| Models trained in low-volatility or low-rate regimes are vulnerable to failure during structural regime shifts | Analytical Principle | Quantitative risk & macro-finance literature | `research/evidence/chapter-10-evidence.md` (`E-CH10-03` Gama 2014 & Hamilton 1989) |

### Mechanism
Red-teaming inverts the normal advisory impulse: instead of collecting confirming evidence, reviewers actively hunt for counterexamples, boundary conditions, and the scenario where failure hurts most.

### Requirements / constraints
- Resolve conceptual and evidence defects before cosmetic polish (aligned with Book OS QA).

### Alternatives
- Relying solely on historical backtests as proof of model robustness.

### Trade-offs
- Rigorous red-teaming can feel politically uncomfortable unless framed as a standard institutional safeguard.

### Failure modes
- *Theater red-teaming:* testing only easy scenarios guaranteed to pass.
- *Post-hoc rationalization:* explaining away misses without updating the protocol.

### Counterexamples
- Minor formatting or wording edits with zero decision impact need only lightweight review, not a full red-team.

### Practical implications
- Includes a ready-to-use 15-question red-team checklist for AI-assisted investment memos.

## Evidence boundary
- **Established:** Conceptual failure taxonomy and Book OS adversarial review protocol.
- **Not established:** Verified company-specific failure case studies (to be researched during drafting).

## Cross-references
- **Depends on:** Ch. 2, Ch. 9, Ch. 3, Ch. 11
- **Used by:** Ch. 12
- **Related chapters:** Ch. 2 (evidence boundaries), Ch. 3 (macro regime shifts), Ch. 11 (override & decision record)

## Retrieval metadata
- **Questions:** What are the main AI-IDSS failure modes? How do I run a red-team review? What is automation bias vs. regime shift?
- **Concepts:** Failure Modes, Automation Bias, Regime Shift, Red-Team Protocol
- **Cases:** Stress-testing a regional expansion memo under macro shifts
- **Red flags:** Only a base case presented with no counterevidence

## v2.0 Additions (ADR 0003)

- **Canonical Drift & Regime Citations:** Repairs wrong-paper URLs for Gama et al. (2014) and Hamilton (1989) (`REF-01`).
- **Decision Noise & Decision Hygiene:** Adds Kahneman, Sibony & Sunstein (2021) alongside Tversky & Kahneman (1974) so red-team protocols reduce both directional bias and inter-reviewer variability.
- **Human-AI Complementarity & Algorithm Aversion:** Integrates Bansal et al. (2021, CHI) showing fluent AI explanations can *increase* blind reliance on wrong AI outputs, cites Dietvorst et al. (2015), and adds second-order feedback and counterparty-reaction checks to the Red-Team Checklist.

## Chapter gate
- [x] Purpose is clear
- [x] Primary question is answerable
- [x] Concepts have canonical ownership
- [x] Important claims have evidence plans
- [x] Mechanism is explained where needed
- [x] Alternatives / trade-offs are addressed where material
- [x] Failure modes or boundaries are considered
- [x] Cross-references are consistent
- [x] Retrieval metadata is useful
