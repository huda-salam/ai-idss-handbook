# Review — Phase 1 Pilot Operating Pack

- **Date:** 2026-12-23
- **Reviewed artifact:** `reviews/v2.1-phase1-pilot-operating-pack.md`
- **Disposition:** Accept as a strong design baseline, subject to consistency corrections before technical design.
- **Scope:** Design review only; no canonical handbook or architecture files modified.

## 1. Overall Assessment

The Operating Pack is a substantial improvement over the earlier pilot specification. It consolidates roles, data dictionary, evidence lifecycle, underwriting contract, decision record, synthetic fixtures, runbook and sponsor decisions into one usable operational design.

It correctly preserves the AI-IDSS identity, human investment authority, deterministic calculation boundary, NDA-aware evidence handling, and staged retrospective/shadow evaluation. Retain it as the working baseline rather than expanding it with additional theories or models.

It is not yet implementation-ready. Several internal inconsistencies and under-specified calculation/test contracts should be resolved first.

## 2. Strengths

1. **Operational completeness:** The document describes who does what, what information is required, how evidence changes state, and what artifacts each workflow stage produces.
2. **Evidence discipline:** Received, extracted, reviewed, verified and approved-for-use are distinct; contradictions, stale records and unknowns remain visible.
3. **Human authority:** Bid ceiling and final verdict are explicitly approved by the Investment Director, not generated as binding AI outputs.
4. **Security boundary:** The design includes raw documents, embeddings, caches, summaries, logs, exports and backups, with explicit external-model and purge controls.
5. **Testability:** Synthetic normal, stress, invalid, stale, contradictory, prompt-injection and ACL/purge fixtures give a useful starting test catalogue.
6. **Bounded pilot:** A small number of replay/shadow cases tests workflow operability and defect discovery, not broad predictive accuracy.

## 3. Required Consistency Corrections

### R1 — Resolve RACI Accountability

The RACI matrix assigns multiple A roles in some stages (for example Intake & NDA Gate and Decision Record & NDA Purge), while the document states that each binding decision has exactly one named human accountable owner.

Separate distinct approval objects and gates:
- Investment Director: accountable for investment scope, usable bid ceiling, conditions and final investment verdict.
- Legal/Compliance: accountable for legal/NDA clearance and purge certification within their mandate.
- Process owners: responsible for operational completion and evidence capture.

A stage may contain multiple approval gates, but each gate must have one named accountable human. Do not represent unrelated legal and investment authorities as multiple A owners for one decision. Also resolve whether the Strategy Advisor's epistemic release gate is a control/check or a separate accountable approval.

### R2 — Align Pilot Modes with Approved Scope

The pilot definition authorizes Stage A Retrospective Replay and Stage B Prospective Shadow Mode. The data dictionary and Decision Record schema also include Live_Binding / Live modes. Remove or clearly mark live binding as a future-state extension requiring separate approval, change control and a production-readiness gate. Phase 1 must not imply authorization for live operational use.

### R3 — Make CFADS and NWC Sign Conventions Explicit

The formula CFADS = Adjusted EBITDA - Maintenance CapEx - Cash Taxes ± ΔNormalized NWC is ambiguous. Define ΔNWC = Closing NWC - Opening NWC; an increase in NWC is a cash outflow and must reduce CFADS, while a decrease releases cash. State the sign convention in the formula and fixtures. Clarify that a change in NWC investment and a purchase-price NWC peg adjustment are related but distinct calculations.

### R4 — Make Synthetic Stress Fixtures Reproducible

FX-02 gives stressed DSCR outputs (0.94x and 1.28x) without enough debt schedule, currency exposure, cash-flow translation and hedge-cost inputs to independently reproduce them. Add a compact synthetic input table and calculation bridge for each published output, or label the figures as illustrative expected outcomes rather than validated fixture outputs. Every expected numeric result must be derivable from disclosed fixture inputs.

### R5 — Tighten Financial Definitions and Edge Cases

Clarify only the definitions needed for this pilot:
- Adjusted EBITDA bridge and treatment of recurring lease costs / accounting presentation.
- Maintenance versus growth capex and source of maintenance-capex assumptions.
- Normalized NWC period selection, seasonality and purchase-price peg mechanics.
- CFADS available at the actual debt-service entity level, including structural subordination and cash leakage.
- DSCR denominator, fees, hedging costs, lease debt service and bullet maturity treatment.
- Equity cash-flow timing, transaction fees, partial exits and distributions used for IRR/MOIC.

Avoid introducing a broad valuation methodology. The objective is unambiguous model inputs and outputs for the chosen bid decision.

### R6 — Distinguish Evidence, Claims and Derived Data

The dictionary has an Evidence entity but should explicitly represent extracted claims/observations as first-class records or clearly define their schema. A single document may support many claims, and one claim may be supported or contradicted by multiple sources. Store source page/clause, extraction version, reviewer decision, applicable entity/period, and relationship to downstream model inputs.

### R7 — Clarify Purge Timing and Retained Decision Records

The runbook places purge after the Decision Record, but NDA obligations may require earlier or different retention handling. Define a lifecycle policy: preserve only what the NDA and firm policy permit; purge source documents, derivatives and caches on the applicable trigger; and retain a minimal decision/audit record only where legally permitted. Legal/Compliance must approve retention exceptions. A purge certificate must describe scope and verification evidence, not merely assert success.

### R8 — Clarify Role of external_ai_permitted

A Boolean field is insufficient as a durable permission record. Define the permission's source, approver, scope, permitted data classification, provider/runtime scope, effective date, expiry/revocation and evidence reference. Default to denied when permission is missing, stale or ambiguous.

## 4. Additional Improvements

- Define controlled vocabularies for evidence lifecycle, IPS outcomes and underwriting run states; do not mix them.
- Ensure scenario outputs reference immutable input-set and model versions, and memo claims link to exact evidence or calculation outputs.
- Clarify the Strategy Advisor's epistemic gate as a release control without displacing the Investment Director's investment authority.
- Add negative tests for shadow-output contamination of formal IC materials.
- Keep thresholds, freshness limits, tolerances and materiality levels sponsor-calibrated.
- Do not describe a fixture as passing until its expected result has been independently calculated and verified.

## 5. Recommended Disposition

**Accept as the Phase 1 design baseline with targeted corrections.** Do not add more models, chapters or theory. Resolve R1–R8 in a focused consistency pass, then freeze the pilot design baseline.

The next step after correction should be a **Technical Design Readiness Review**, not immediate production coding. Check whether sponsor decisions are available, data access and NDA permissions are confirmed, calculation definitions are deterministic, test fixtures are reproducible, and the technical design can preserve the three-layer architecture and human approval boundaries.

## 6. Guardrails

- No vendor, LLM, database or framework selection in this review.
- No software implementation.
- No autonomous investment decision or live binding pilot authorization.
- No invented firm policies, thresholds, legal permissions or SLAs.
- Preserve the 3-layer architecture and 11-chapter handbook structure.
- Keep investment decision and business modelling central; mathematics remains a supporting deterministic capability.