# Review: v2.1 AI-IDSS Operational Modelling Blueprint

- **Reviewed:** 2026-12-23
- **Source:** reviews/v2.1-ai-idss-operational-modelling-blueprint.md
- **Review stance:** Architecture and investment-decision modelling review; not independent validation of cited academic sources or a software implementation audit.

## 1. Overall assessment

**Strong direction; suitable as a working modelling inventory, not yet an implementation-ready specification.**

The report makes an important transition from explaining investment theories to defining reusable business models, operational workflows, AI responsibilities, deterministic calculations, outputs, and human authority. The separation between conceptual model, operational specification, and software implementation is especially valuable.

The eight capabilities cover the intended investment lifecycle. The seven shared models reduce the risk of building eight disconnected feature silos. The explicit scope boundary also correctly avoids letting technology choices displace the investment-advisory purpose.

However, the blueprint is still too broad and occasionally too prescriptive to be treated as a validated operating design. Several model names bundle multiple distinct analytical responsibilities. Some thresholds, service levels, and statistical methods appear as fixed design choices without an identified firm policy, empirical calibration, or operating context.

**Recommendation:** retain this report as a v2.1 working blueprint. Do not yet promote its detailed rules into canonical handbook guidance or software requirements. First validate model boundaries, dependencies, and one end-to-end investment workflow.

## 2. What is strong and should be preserved

1. **Three abstraction tiers:** conceptual model, operational specification, and software implementation are clearly distinguished.
2. **Investment lifecycle coverage:** screening through exit and restructuring are all represented.
3. **Reusable model thinking:** entity/exposure, macro transmission, cash-flow stress, reference classes, information gaps, strategy generation, and decision records can serve multiple capabilities.
4. **AI/deterministic separation:** extraction, synthesis, contradiction detection, and explanation are assigned to AI; arithmetic, valuation, stress calculations, and rule enforcement are assigned to deterministic engines.
5. **Human authority:** the Investment Director and Investment Committee retain decision authority; AI outputs are advisory and auditable.
6. **Evidence discipline:** signed-vs-draft document distinction, source grading, provenance, explicit unknowns, and frozen underwriting baselines are useful controls.
7. **Illiquid vs. liquid risk distinction:** avoiding mechanical use of statistical CVaR for illiquid private assets is directionally sound.

## 3. Issues to resolve before operational adoption

### 3.1 The seven reusable models are not yet cleanly bounded

Some model definitions combine separate concerns:
- M2 combines country/sector intelligence, macro transmission, scenario regimes, and company-level pass-through.
- M3 combines cash-flow reconciliation, valuation, debt coverage, credit impairment, sensitivity, and portfolio tail aggregation.
- M5 combines evidence grading, ACH, information-gap triage, decision sensitivity, and formal EVPI/EVSI.
- M7 combines event monitoring, alert routing, forecast calibration, overrides, and institutional learning.

These may share data and services, but they are not necessarily one coherent model. Avoid turning a useful catalogue into oversized components.

**Required refinement:** define each model's purpose, boundary, inputs, outputs, invariants, dependencies, and explicit exclusions. Separate a reusable domain model from the services or workflows that consume it.

### 3.2 Avoid treating illustrative operating values as universal policy

Examples needing explicit calibration or removal from normative language:
- 1–2 quarter macro transmission delay.
- Weekly monitoring in a “Gray Zone”.
- Amber review within 48 hours and Red flash alert within 2 hours.
- P50/P80/P90 reference-class bands as a default for every asset type.
- Any DSCR, liquidity, or covenant floors described as hard constraints.

These may be useful examples, but must be marked as configurable, asset-class-specific, contract-derived, or firm-approved. An SLA is an operating commitment, not a universal investment principle.

### 3.3 The information-value logic needs careful boundaries

The report correctly distinguishes a qualitative decision-flip heuristic from formal EVPI/EVSI. Preserve that distinction.

But a finding that no single or tested joint uncertainty flips a categorical decision does **not** prove that its value of information is zero. Information may still change price, sizing, covenants, timing, negotiation leverage, downside protection, or confidence. The model should record the decision dimension being tested and the limits of the tested combinations.

Use “no material decision impact identified under tested assumptions” rather than “zero VoI” unless a sufficiently complete decision model supports that conclusion.

### 3.4 Statistical calibration requirements are not yet justified

The proposed Brier restriction of N >= 30 is not a universal statistical rule. Sample adequacy depends on forecast type, event base rate, dependence, horizon, and intended inference. Treat sample size as a documented calibration limitation, not a fixed universal threshold.

Similarly:
- Bayesian PPV for leading indicators requires a defined event, observation window, base rate, signal definition, and representative historical data.
- KLR-style indicators should not imply reliable crisis prediction in every country/regime.
- Correlated indicators must not be counted as independent evidence.
- CVaR outputs require adequate data, a defensible horizon, and clear treatment of illiquidity and stale marks.

### 3.5 Some decision logic needs more explicit exception handling

Examples:
- A deterministic IPS hard filter should distinguish true policy violations from missing, stale, or ambiguous data. Unknown must not silently become Pass or Fail.
- “DSCR fails before leverage” is context-dependent, not a general causal law.
- A contractual protection is not always available, enforceable, negotiable, or economically equivalent to verifying the underlying fact.
- A strategy-generation process should not eliminate an option solely because an uncertain input appears to violate a constraint; it should identify whether the constraint is verified, assumed, or unresolved.
- “Zero LLM arithmetic” is a useful control slogan, but the specification should still define numeric input validation, units, currency, period alignment, rounding, and reconciliation.

### 3.6 Governance roles need a firm-specific RACI

Tier 1/2/3 and R/A labels are helpful but not enough to define operating authority. The handbook should avoid assuming that every institution has the same Deal Lead, Advisor, Risk function, IC, or Regional Director structure.

Define role archetypes and require local mapping to the firm's approved delegation-of-authority matrix. There should be one accountable decision owner per decision, but the role title must be configurable.

### 3.7 Data and graph design require temporal and evidence semantics

M1 is promising, but ownership and exposure relationships need:
- effective-from/effective-to dates and source/as-of timestamps;
- direct vs. beneficial ownership and confidence/status;
- guarantee scope, cap, currency, ranking, and enforceability status;
- source document and exact evidence location;
- unresolved identity matches and conflicting claims;
- distinction between legal fact, reported claim, and analytical inference.

A graph edge must not imply a verified legal relationship merely because an entity extraction model inferred it.

## 4. Reframe the six reported gaps

The six gaps are credible candidates, but they should be prioritized by dependency and decision impact rather than immediately implemented as six handbook edits.

| Gap | Review judgement | Priority |
|---|---|---|
| GAP-01 Entity & Exposure Graph | Foundational shared data model; define evidence and temporal semantics first. | High |
| GAP-02 Reference-Class Store | High value, but depends on consistent case taxonomy and outcome capture. | High |
| GAP-03 Information-gap / VoI | Important decision workflow; refine conceptual boundaries before adding formula-heavy content. | High |
| GAP-04 Staged commitment & bid lock | Valuable but capability-specific; implement after underwriting and structuring inputs are stable. | Medium |
| GAP-05 Portfolio tail risk & creditor map | Contains two distinct use cases; split portfolio stress protocol from restructuring waterfall/bargaining map. | Medium |
| GAP-06 Decision calibration | Important governance issue; distinguish qualitative analytic confidence from numeric forecast calibration. Do not hard-code N>=30. | Medium |

## 5. Recommended next phase

Do not add more theories or expand all eight capability specifications at once.

The next task should be a **model dependency and MVP prioritization review**:
1. Identify which shared models are foundational, which are analytical services, and which are governance/workflow mechanisms.
2. Map dependencies between the seven models and eight capabilities.
3. Identify the smallest end-to-end pilot that tests real investment decision value.
4. Define the minimum evidence, data, workflow, and human controls needed for that pilot.
5. Rank the six gaps by prerequisite, decision impact, feasibility, and reuse.
6. Recommend a phased implementation sequence without choosing vendors, databases, programming languages, or infrastructure.

A cross-border acquisition case from the prior validation report is a suitable candidate for testing the chain from opportunity screening through diligence, underwriting, bid structuring, and an Investment Committee decision. Keep it as a scenario for model validation, not as a claim that all investment strategies follow the same workflow.

## 6. Final disposition

- **Accept:** as a working operational modelling inventory.
- **Revise before adoption:** model boundaries, calibration language, exception handling, evidence semantics, and configurable governance roles.
- **Do not do yet:** promote all six gaps into canonical chapters, freeze numerical thresholds, or start implementing all seven models in software.
- **Next deliverable:** a concise model dependency map and MVP pilot recommendation.

The governing design principle remains:

**Theory → Business Model → Decision Mechanism → AI-IDSS Capability → Human Authority**

The purpose is not to make the Investment Director perform more mathematics. It is to ensure that every analytical model clarifies an investment decision, exposes its assumptions and evidence, and improves the quality, timing, or defensibility of that decision.
