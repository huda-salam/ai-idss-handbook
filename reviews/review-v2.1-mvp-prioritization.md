# Review: v2.1 AI-IDSS Model Dependency & MVP Prioritization

- **Reviewed:** 2026-12-23
- **Source:** `reviews/v2.1-ai-idss-mvp-prioritization.md`
- **Review type:** Investment-model and MVP design review; not a technical implementation audit or independent validation of cited sources.

## 1. Overall assessment

**Accept the single-deal MVP direction, with material refinements before treating it as an implementation baseline.**

Task 5 is a meaningful step forward. It moves the project from a broad catalogue of investment capabilities toward a bounded pilot with a plausible executive use case. The decision to defer a full entity graph, reference-class database, automated macro monitoring, and push EWS is sensible.

The proposed MVP combination—deterministic underwriting/stress support (M3), evidence and information-gap triage (M5), and decision memo/record (M7-Lite), supported by manual M1/M2 inputs—is a credible starting hypothesis.

However, the report currently describes a fairly ambitious transaction advisory workflow as a 30–60 day MVP without sufficiently defining the pilot's exact boundaries, baseline, input contract, and acceptance evidence. It should be treated as a pilot hypothesis, not a committed delivery estimate or proof of feasibility.

## 2. What should be preserved

1. **Single-deal focus:** prove usefulness on one bounded investment case before scaling to portfolio intelligence.
2. **Manual M1-Lite and M2-Lite:** avoid premature graph and macro-platform development.
3. **M7-Lite before push EWS:** decision framing, memo provenance, and decision records are more foundational than automated alerts.
4. **VDR evidence discipline:** deal-level access control, exact document/page citations, signed-vs-draft distinction, and explicit Unknowns are essential.
5. **Deterministic calculations:** LLMs should not calculate or silently alter financial outputs.
6. **Human authority:** the Investment Director/IC remains accountable for bid, price, structure, and capital decisions.
7. **Phased expansion:** portfolio monitoring and institutional learning should follow evidence of value from the initial pilot.

## 3. Corrections and risks

### 3.1 The MVP is a workflow, not merely three models

M3 + M5 + M7-Lite is a useful shorthand, but it omits several essential operating capabilities:
- deal intake and scope definition;
- source/document registration and version control;
- data extraction review and correction;
- calculation input approval and reconciliation;
- user/role access control;
- decision memo assembly and sign-off;
- audit trail and export.

These should be explicitly included as minimum workflow capabilities, even if they are not separate reusable models.

### 3.2 M3 complexity is understated

DCF, CFADS, DSCR, currency conversion, debt schedules, working capital, terminal value, Tornado analysis, and joint stress scenarios are not a trivial low-medium task.

Before claiming M3 is ready, define a minimum supported calculation scope:
- one base currency and explicit FX conversion policy;
- historical period and forecast period conventions;
- financial statement mapping and reconciliation;
- debt schedule and covenant definitions from executed documents;
- approved assumptions and scenario inputs;
- formula/version control and reproducible outputs;
- input validation, unit checks, rounding, and independent test cases.

Do not implement every M3 capability in the first pilot. Select only calculations that materially support the pilot decision. For example, a validated cash-flow bridge, debt service/coverage analysis, and a small set of decision-relevant stress cases may be sufficient. Valuation complexity should be added only where it changes the bid decision.

### 3.3 Define the actual pilot decision and success baseline

The report uses a cross-border acquisition scenario, but it does not specify:
- the precise decision to be supported at the end of the pilot;
- who supplies and approves the source data;
- which historical deal process provides the baseline;
- what “reduced memo rework” or “faster verified brief” means operationally;
- how many deals or IC cycles are realistically available.

A 30–60 day period may be possible for a controlled prototype using a prepared case, but should not be presented as a live-deal delivery commitment without confirming VDR access, data readiness, legal permissions, and IC calendar.

Use a two-stage pilot:
1. **Retrospective case replay:** test against a completed or safely anonymized deal with known decision documents and outcomes.
2. **Prospective shadow mode:** run alongside the existing deal team process without influencing the binding decision until accuracy, access controls, and usefulness are accepted.

This reduces the risk of testing immature AI outputs on a live transaction.

### 3.4 M5 must not be reduced to document contradiction detection

M5 has at least two distinct responsibilities:
- evidence operations: document inventory, extraction, provenance, version comparison, contradiction and omission detection;
- decision-oriented information-gap triage: determine which unresolved items may affect price, sizing, structure, timing, or the decision itself.

The first can operate before M3. The second depends on a sufficiently validated underwriting model and explicit decision dimensions.

The report should not imply that AI can reliably rank diligence priorities from document gaps alone. The analyst must validate whether the alleged contradiction is real, material, and relevant to the decision.

### 3.5 The dependency matrix needs a more precise interpretation

Some dependencies are data/service dependencies, not strict build prerequisites:
- M3 can run with manually supplied and approved macro assumptions; it does not require a full M2 service.
- M5 document inventory and contradiction detection can begin before M3; quantitative decision-impact prioritization needs M3 outputs.
- M1-lite is a deal register and entity relationship worksheet, not a miniature knowledge graph.
- M4 should not be shown as a direct prerequisite to M3; it is an outside-view enhancement when valid comparable data exists.
- M7 decision records can begin immediately, but calibration and automated EWS require historical outcomes and defined monitoring contracts.

Represent these as **minimum input dependencies**, **optional enrichment**, and **feedback loops**, not a single binary dependency graph.

### 3.6 Acceptance criteria are not yet testable

Examples such as “100% deterministic calculation and numeric input-validation compliance” need operational definitions and test evidence. Citation accuracy also needs a defined denominator and severity model.

For the pilot, specify tests such as:
- all displayed financial outputs trace to an approved input set and calculation version;
- independent benchmark cases reproduce expected results within an explicitly approved tolerance;
- missing, stale, conflicting, or unapproved inputs are visibly marked and cannot silently enter an approved result;
- every material factual claim in the memo links to a source location or is labelled as assumption/inference;
- access tests demonstrate that users cannot retrieve documents outside their deal permissions;
- every human override records owner, reason, timestamp, and affected decision;
- reviewers assess whether the memo changes or clarifies a real decision, not merely whether it looks polished.

Do not invent universal numerical targets. Establish baseline and thresholds with the pilot sponsor.

### 3.7 Separate pilot scope from the full investment lifecycle

The cross-border case is useful, but the pilot should not attempt to prove screening, country intelligence, full underwriting, legal due diligence, auction strategy, and IC governance equally.

Select one primary decision outcome: **whether to submit a bid, at what ceiling, and subject to which conditions—or walk away.**

Everything else should be supporting workflow or explicitly out of scope. Legal enforceability, tax structuring, and local regulatory interpretation remain counsel responsibilities.

### 3.8 Phase roadmap should use capability gates, not calendar alone

Days 1–60 and months 3–12 are planning estimates, not evidence of readiness. Each phase should advance only after measurable acceptance gates are met.

A Phase 1 scale-or-kill gate should test:
- data and document access feasibility;
- calculation reproducibility;
- evidence citation quality;
- access-control and confidentiality;
- analyst time saved or decision quality improved;
- user trust and willingness to use the workflow.

If these fail, revise or stop before expanding to automated graph/EWS capabilities.

## 4. Revised MVP recommendation

Retain the proposed M3 + M5 + M7-Lite combination, but define it as one **Single-Deal Decision Support Workflow** with four minimum work packages:

| Work package | Minimum responsibility | Initial implementation |
|---|---|---|
| A. Deal Context & Evidence Register | Deal scope, entities, source inventory, document versions, access boundary, Fact/Assumption/Unknown register | Manual structured register + controlled document repository |
| B. Verified Underwriting Slice | Selected cash-flow, debt-service, and decision-relevant stress calculations | Deterministic spreadsheet/script or existing approved model, independently checked |
| C. Diligence & Decision-Impact Triage | Evidence contradiction/omission review and impact of unresolved items on price, structure, timing, or bid decision | AI-assisted evidence review + analyst-approved prioritization |
| D. Decision Memo & Record | Options, trade-offs, unresolved risks, source lineage, approvals, overrides, final human decision | Standard memo template + controlled decision record |

This is more useful than treating M3/M5/M7 as software modules that must all be built before a workflow can be tested.

## 5. Recommended next step

The next task should be a **Phase 1 Pilot Definition & Acceptance Test Specification**, not software implementation.

It should:
1. Choose one precise bid/no-bid and bid-ceiling decision.
2. Define the minimum data and documents needed, and classify mandatory vs. optional evidence.
3. Select only the financial calculations required for that decision.
4. Define the workflow, human checkpoints, and exception paths.
5. Create test cases for calculation correctness, source traceability, access control, and decision usefulness.
6. Define retrospective replay and prospective shadow-mode evaluation.
7. Specify scale-or-kill criteria using pilot baselines, without universal thresholds.
8. Identify legal/NDA constraints for using and retaining transaction documents.

## 6. Final disposition

- **Accept:** single-deal MVP direction and deferral of full M1/M4/EWS.
- **Refine:** MVP as a complete workflow with four work packages, not just three model labels.
- **Correct:** M3 complexity, M5's two responsibilities, and the interpretation of dependencies.
- **Do not claim yet:** a guaranteed 30–60 day live deployment or proven decision-quality improvement.
- **Next deliverable:** `reviews/v2.1-phase1-pilot-definition-and-acceptance-tests.md`.

The success criterion is not whether the AI produces an impressive investment memo. It is whether the workflow produces a more traceable, reproducible, timely, and decision-relevant assessment—while keeping the Investment Director in control.
