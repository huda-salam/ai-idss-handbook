# Chapter Brief — Chapter 2: Epistemic Discipline & Evidence Boundaries

## Identity

- **Chapter:** 2 (Part I — Strategic North Star, Mandate & Epistemic Discipline | Class: **CORE**)
- **Purpose:** Provide a rigorous language enabling advisors to separate facts, evidence, assumptions, inference, interpretation, judgment, recommendations, and unknowns inside AI-assisted analyses.
- **Reader capability improved:** Audit analyst reports and LLM outputs for overclaiming, false precision, and citation laundering, and establish explicit validity boundaries for every material claim.
- **Primary question:** How do we prevent probabilistic signals or AI confabulations from being treated as settled facts in the boardroom?
- **Related questions:** How do we separate *likelihood* from *analytic confidence*? When is `Unknown` the strongest answer?

## Knowledge

### Canonical concepts
- Claim Typing (`Fact` / `Assumption` / `Evidence` / `Inference` / `Interpretation` / `Judgment` / `Recommendation` / `Unknown`)
- Evidence Boundary (what a source proves vs. does not prove)
- Likelihood vs. Confidence Separation (ICD 203 / Kent calibration)
- Mechanism Before Judgment

### Claims
| Claim | Type | Evidence required | Canonical source |
|---|---|---|---|
| Polished prose can mask weak underlying evidence (*processing fluency* + *confabulation*) | Evidence / Inference | Cognitive psychology & NIST GenAI profile | `research/evidence/chapter-02-evidence.md` (E-CH02-03, E-CH02-04) |
| Separating likelihood from analytic confidence prevents misreading vague estimative language | Institutional Standard | Intelligence tradecraft standards (Kent 1964; ODNI ICD 203) | `research/evidence/chapter-02-evidence.md` (E-CH02-01, E-CH02-02) |
| Uncalibrated LLM self-reported confidence scores should not be trusted as calibrated probabilities | Empirical / Inference | Empirical LLM calibration studies | `research/evidence/chapter-02-evidence.md` (E-CH02-05) |
| A citation identifies provenance; it does not automatically establish causality or transferability | Epistemic Principle | Book OS Epistemic Model | `core/epistemic-model.md` |

### Mechanism
Language models and analytical pipelines output fluent, confident text. Because human cognition uses *processing fluency* as a shortcut for truth (Alter & Oppenheimer, 2009), executive readers naturally mistake linguistic polish for factual reliability unless claims are typed, confidence is separated from likelihood, and evidence boundaries are enforced.

### Requirements / constraints
- Must stay fully aligned with `core/epistemic-model.md` and `core/evidence.md` in Book OS.

### Alternatives
- Relying on vendor credibility, raw LLM confidence scores, or unstandardized adjectives ("likely", "possible", "significant").

### Trade-offs
- Exposing uncertainty and unknowns feels slower upfront, yet prevents costly reversals and boardroom blind spots.

### Failure modes
- *Citation laundering:* attaching links or papers that do not actually support the stated claim.
- *Premature precision:* reporting false decimal precision (e.g., "73.4%") from subjective or uncalibrated estimates.
- *Confidence-likelihood conflation:* mixing event probability with evidence strength.

### Counterexamples
- During urgent risk alerts (*circuit breakers*), immediate defensive action may be required before evidence is complete—yet uncertainty remains explicitly labeled.

### Practical implications
- Include a compact *What We Know / What We Infer / What Remains Unknown* block and a 10-minute Epistemic Audit Checklist before any major brief reaches the Investment Director / IC Chair.

## Evidence boundary
- **Established:** Book OS epistemic rules, intelligence tradecraft standards (Kent 1964, ICD 203), processing fluency mechanism, and NIST confabulation taxonomy.
- **Not established:** Cross-firm empirical error-reduction percentages in Asian investment committees (*Unknown* — measurable internally via quarterly Decision Record post-mortems).

## Cross-references
- **Depends on:** Ch. 1
- **Used by:** Ch. 3–12 (all downstream chapters)
- **Related chapters:** Ch. 6 (memo format), Ch. 7 (cognitive bias & red-teaming)

## Retrieval metadata
- **Questions:** How do I separate facts from inference in AI reports? What is the difference between likelihood and confidence? How do I catch citation laundering?
- **Concepts:** Claim Typing, Evidence Boundary, Likelihood vs. Confidence, Mechanism Before Judgment, Unknown State
- **Cases:** Auditing an AI-summarized investment memo before committee review
- **Red flags:** False precision, raw LLM confidence percentages, conclusions stronger than evidence, uncited causal jumps

## v2.0 Additions (ADR 0003)

- **Analytical Sub-Layer Cross-Walk:** Distinguishes *Estimate*, *Hypothesis*, *Probability*, *Scenario*, and *Decision* beneath the 8 canonical Book OS claim types without expanding boardroom memo length.
- **Value of Information (VoI) Triage:** Adds the 3-Question *Decision-Flip Test* (Howard, 1966; Raiffa & Schlaifer, 1961) so advisors separate decision-relevant `Unknown`s from low-value diligence sinks.
- **Disciplined Bayesian Updating, Calibration & Knightian Boundary:** Introduces base-rate priors, likelihood-ratio updating, banded posteriors, Brier-score calibration (Brier, 1950; Mellers et al., 2015), and the Knight (1921) boundary separating quantifiable risk from deep uncertainty.
- **Strategic Intelligence Tradecraft & Causality:** Adds Heuer's (1999) *Analysis of Competing Hypotheses (ACH)* disconfirmation matrix, NATO AJP-2.1 *Source Reliability × Information Credibility* grading, and Pearl's (2009) causal vs. correlational mechanism check.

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
