# Review — Phase 1 Pilot Definition & Acceptance Tests

- **Date:** 2026-12-23
- **Reviewed artifact:** `reviews/v2.1-phase1-pilot-definition-and-acceptance-tests.md`
- **Disposition:** Accept with targeted revisions; not implementation-ready.
- **Review posture:** Preserve the AI-IDSS Strategy & Intelligence Advisor identity, human decision authority, the 3-layer architecture, and the 11-chapter handbook structure.

## 1. Overall Assessment

The specification makes a strong transition from model inventory to a testable single-deal decision-support workflow. Its strongest elements are the explicit bid/no-bid and bid-ceiling decision, evidence register, separation of AI reasoning from deterministic calculations, NDA-aware deal isolation, human approval, audit record, and retrospective-to-shadow pilot sequence.

It is suitable as a Phase 1 pilot design baseline after the corrections below. It should not yet be treated as a production implementation specification or evidence that the proposed workflow is operationally feasible in a particular firm.

## 2. What Is Strong

1. **Decision-first scope:** The pilot is anchored to a real investment decision rather than a generic AI document assistant.
2. **Evidence discipline:** Source/version, currency, period, execution status, evidence status, ACL and NDA retention metadata are explicit.
3. **Human authority:** AI does not hold accountable or responsible investment approval roles; human approval and override rationale are preserved.
4. **Separation of responsibilities:** AI interprets and explains; deterministic operations calculate; analysts validate; the Investment Director decides.
5. **Controlled evaluation:** Retrospective replay before prospective shadow mode reduces the risk of premature use in a live binding transaction.
6. **Security and governance:** Cross-deal isolation, revoked-user tests, retention/purge constraints and auditability are correctly treated as core requirements.

## 3. Required Corrections

### R1 — Correct the Growth / Reinvestment Formula

The expression `RR = g / ROIC` is the sustainable-growth relationship for the implied reinvestment rate (assuming the stated ROIC and growth definitions), not a terminal-value formula. Remove the ambiguous phrase that associates it with “full DCF/Terminal Value.” If retained, define the variables, assumptions and purpose explicitly. Terminal value must be calculated using a separately specified valuation method and its assumptions.

### R2 — Define Bid Ceiling as a Governed Decision Boundary

Do not imply that one model output automatically determines the bid ceiling. Define the ceiling as a decision boundary reconciled across:
- investment mandate / non-compensatory constraints;
- return requirements and valuation assumptions;
- cash-flow and debt-service survivability under approved scenarios;
- financing and transaction structure;
- unresolved material evidence and required protections;
- sponsor / Investment Committee authority.

The system may calculate scenario-dependent ceilings and explain binding constraints. The accountable human approves the usable ceiling and its conditions.

### R3 — Make Reproducibility Environment-Aware

Bitwise identity is appropriate only where the calculation engine, dependency versions, precision, rounding, inputs and execution environment are fixed. Specify:
- exact reproducibility within a locked calculation environment;
- documented numeric tolerance for independent benchmark comparison;
- explicit treatment of rounding, decimal precision and any non-deterministic dependency;
- a reproducibility manifest containing engine/version, dependency lock, model version, input-set ID and run metadata.

Do not make cross-platform bitwise identity a universal acceptance condition.

### R4 — Separate Technical Gates from Business-Value Evidence

Keep AT-01 through AT-07 as technical, evidence, security and governance controls, with severity-based blocking rules. Treat AT-08 and shadow-mode outcome measures as business evaluation. A technically correct system can still fail to improve investment work; conversely, perceived usefulness must never waive critical security, calculation or provenance failures.

### R5 — Bound What the Pilot Can Prove

One or two retrospective deals are useful for workflow replay and defect discovery, not broad claims of general reliability, predictive performance or sector-wide validity. State explicitly what the sample can and cannot establish. Add case-selection rationale and safeguards against hindsight leakage, survivorship bias and cherry-picking. Use additional cases only where sponsor access, legal clearance and data quality permit.

### R6 — Clarify Financial Model Scope and Definitions

Before implementation, define the minimum data dictionary and calculation conventions for EBITDA adjustments, maintenance capex, cash taxes, normalized NWC, CFADS, scheduled debt service, DSCR, ICR, equity contribution, exit assumptions, IRR and MOIC. Clarify treatment of leases, cash restrictions, fees, refinancing, bullet maturities, hedging costs and minority interests where material. Do not expand into a full valuation textbook; document only definitions that affect this pilot decision.

### R7 — Clarify Unknown, Blocked and Not Applicable States

The evidence and workflow statuses should distinguish at least:
- not received / unknown;
- received but unverified;
- stale;
- contradictory;
- not applicable with rationale;
- verified / approved for a specified use;
- blocked pending human or counsel review.

A document being present must not imply that its contents are verified or approved for underwriting.

### R8 — Treat Security as an End-to-End Boundary

AT-06 should include not only retrieval and caches but also generated summaries, embeddings, logs, exports, backups, observability traces and any downstream model provider. External model processing must be explicitly permitted by the deal's NDA, information classification and firm policy. Define the test environment and evidence required to demonstrate purge completion.

## 4. Refinements to Acceptance and Pilot Evaluation

- Define severity levels and defect disposition for every test; a single pass/fail label is insufficient for triage.
- Include negative tests for formula changes, stale approved inputs, revoked access, failed purge, prompt injection in source documents and unsupported claims in generated memos.
- Require human verification to be recorded, not merely assumed.
- Measure end-to-end analyst effort including extraction review, correction, reconciliation and memo verification.
- Capture decision usefulness through structured reviewer rationale, not a satisfaction score alone.
- Keep shadow-mode outputs non-binding and prevent accidental insertion into the formal IC record without explicit approval.
- Define stop conditions for critical security, data leakage, calculation and citation defects before any pilot starts.

## 5. Recommended Disposition

**Accept with targeted revisions.** Preserve the overall workflow and do not add more theoretical models at this stage. Correct the formula ambiguity, bid-ceiling governance, reproducibility standard, evidence states and security boundary before treating the document as the Phase 1 baseline.

The next work should not be another broad architecture or theory exercise. It should translate the pilot specification into a vendor-neutral **Pilot Operating Pack**: roles and handoffs, minimum data dictionary, evidence-state lifecycle, decision record schema, test-case fixtures and operational runbook. This remains a design artifact; it must not select vendors or begin implementation.

## 6. Scope Guardrails for the Next Task

- Keep the cross-border acquisition case illustrative unless a real sponsor-approved case is supplied.
- Do not invent firm policies, investment thresholds, SLA values, data access rights or legal permissions.
- Mark sponsor-dependent items as `[Sponsor Decision]`.
- Keep all arithmetic deterministic and explicitly defined; AI does not perform authoritative financial calculations.
- No autonomous bid, pricing, investment approval or external communication.
- Preserve the existing 3-layer architecture and 11-chapter structure.
- Do not modify canonical handbook chapters or architecture files.
