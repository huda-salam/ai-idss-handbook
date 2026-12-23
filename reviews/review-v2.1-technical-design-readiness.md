# Review — Phase 1 Technical Design Readiness Review (v2.1)

- **Date:** 2026-12-23
- **Reviewed artifact:** reviews/v2.1-technical-design-readiness-review.md
- **Artifact commit:** 7ca2fa83835a6b6abe47ac871ad2eec660525860
- **Disposition:** Accept the CONDITIONALLY READY verdict and the two-track next-step recommendation, subject to the clarifications below.
- **Review scope:** Document-level review against the Operating Pack Rev 1.2, the prior Operating Pack correction review, and the cited canonical architecture/governance files. No software execution, legal review, sponsor interview, or live data-room inspection was performed.

## 1. Executive Assessment

The readiness review is directionally sound and preserves the intended project identity: **AI-IDSS Strategy & Intelligence Advisor for the Investment Director**. It correctly distinguishes a stable business/architecture baseline from authorization to freeze detailed technical architecture or implement software.

The most appropriate disposition is **CONDITIONALLY READY**:
- Vendor-neutral domain and interface contract drafting can proceed as provisional design work.
- Detailed security topology, runtime/data routing, retention/backup purge mechanics, and implementation must remain gated on the relevant sponsor/legal decisions and evidence.
- No LLM, database, framework, cloud, or vendor selection is justified at this stage.

The review's distinction between paper-verified fixture arithmetic and actual software execution tests is particularly important and correctly stated.

## 2. Findings

### F1 — Sponsor Decisions Must Be Reported as Repository Evidence, Not Assumed Real-World Non-Existence

The report states that 0 of 7 sponsor decisions are approved and that no retrospective cases or legal clearances exist. The repository review supports the narrower conclusion that **no approval artifacts, selected/cleared cases, or signed policies were found in the reviewed repository materials**.

It cannot establish that no such decisions or permissions exist outside the repository (for example, in signed internal documents, email, legal systems, or sponsor records). Keep the current Pending / Blocked classifications as *repository-evidence status*, and explicitly request confirmation from the named owner before treating them as actual organizational status.

**Required wording:** “No approval evidence was located in the reviewed repository; status must be confirmed with the accountable sponsor/legal owner.” Apply this qualification to OD-01–OD-07 and CB-01–CB-04 where relevant.

### F2 — Entity Count in the Operating Pack Is Ambiguous

The readiness review refers to an “11-entity Data Dictionary.” In Operating Pack §2.2, the final row combines **Scenario & Decision** but defines two distinct records, Scenario and Decision. Counting the named record types yields 12, not 11, unless the authors intend them to be one composite entity.

Resolve the inconsistency before treating the domain model as a formal contract:
- either call it “11 dictionary rows, representing 12 logical record types”; or
- separate Scenario and Decision and update the count to 12 logical entities.

Do not silently collapse Scenario and Decision: their lifecycle, immutability, authority, and relationships differ.

### F3 — Previously Identified Strategy Advisor RACI Label Still Needs Closure

The readiness review correctly carries MI-01 forward. Operating Pack Rev 1.2 §1.1 still needs to align the Strategy Advisor role description with Gate 5's A / R assignment. Keep this narrowly scoped to epistemic/editorial release control and never extend it to Gate 6 investment authority.

### F4 — Multi-Period Underwriting Gap Is Valid and Material

The current synthetic fixtures demonstrate single-period CFADS/DSCR/ICR and a multiple-based EV comparison. They do not demonstrate a complete dated equity cash-flow schedule for IRR/MOIC, multi-period debt amortization, or exit proceeds. HG-01 and the proposed synthetic FX-04 are therefore justified, provided the pilot actually needs IRR/MOIC outputs for its defined decision.

Before adding complexity, explicitly decide whether IRR/MOIC are mandatory pilot outputs or optional enrichment. If optional, defer FX-04 rather than expanding the MVP unnecessarily.

### F5 — ACL, Revocation, State-Machine and Citation Contracts Are Appropriate Design Work

HG-02 and HG-03 are consistent with the canonical architecture:
- Chapter 3 separates deterministic engines, grounded retrieval/synthesis, and action behind governed boundaries.
- Chapter 4 requires pre-retrieval ACL filtering, consistent controls across hybrid retrieval/cache paths, timely revocation, and governance of embeddings.
- Chapter 9 preserves human accountability and decision records.

These are legitimate vendor-neutral contract topics. Do not turn them into premature selection of a particular identity provider, database, search engine, workflow engine, or runtime.

### F6 — Readiness Review Correctly Avoids Claiming Executed Tests

The report states that fixture arithmetic was paper-verified and zero software execution tests have been run. This is appropriately cautious. The test fixtures and expected dispositions should be treated as specifications until an implementation is independently exercised.

## 3. Disposition by Area

| Area | Assessment |
|---|---|
| Overall readiness verdict | Accept: **CONDITIONALLY READY** |
| OD-01–OD-07 status | Accept provisionally as repository-evidence status; sponsor/legal confirmation required |
| Critical blockers CB-01–CB-04 | Accept; preserve gates before detailed architecture freeze and implementation |
| High-priority gaps HG-01–HG-03 | Accept, with IRR/MOIC scope decision before FX-04 |
| Minor improvements MI-01–MI-03 | Accept; MI-01 remains open |
| Canonical 3-layer architecture and 11-chapter structure | Preserved; no canonical file changes required by this review |
| Vendor/technology selection | Correctly deferred |

## 4. Recommended Next Step

Proceed with the proposed two-track sequence, but make the evidence boundary explicit.

### Track 1 — Sponsor & Legal Decision Pack
Prepare an owner-led decision register for OD-01–OD-07. For each item, record:
- named accountable decision owner;
- decision and effective date;
- approval evidence/reference;
- scope, conditions, expiry and review trigger;
- unresolved dependencies.

Do not mark any item approved solely because the Operating Pack contains a proposed schema or policy.

### Track 2 — Provisional Vendor-Neutral Domain & Interface Contracts
Proceed only with contracts that remain valid regardless of the eventual technology:
- logical domain record definitions and relationships (resolve the 11/12 count);
- typed input/output contracts and versioning;
- state-transition tables;
- deterministic calculation boundaries;
- ACL and permission-check ports;
- evidence/citation lineage contracts;
- audit and purge interfaces as abstract ports, not infrastructure topology.

Decide whether IRR/MOIC are in the MVP before building FX-04. Keep infrastructure topology and runtime routing provisional until OD-03 and OD-07 are approved.

## 5. Suggested Task 10 Scope

**Task 10 should be titled “Phase 1 Vendor-Neutral Domain & Interface Contract Specification”**, not yet a complete deployable technical architecture.

Its deliverables should include:
1. Domain model and entity relationship definitions.
2. Typed contracts for Deal, Evidence, Extracted Claim, Input Set, Scenario Output, Decision Record and Reproducibility Manifest.
3. State-machine transition tables and invalid-transition handling.
4. Ports for persistence, retrieval, deterministic calculations, LLM extraction/synthesis, authorization and audit/purge.
5. Security boundary requirements expressed as contracts, with unresolved policy-dependent behavior marked [Sponsor Decision].
6. Test vectors and acceptance criteria, including FX-01–FX-03 and the negative fixtures.
7. Open design decisions and explicit non-goals.

Do not select vendors or implementation technologies, do not modify canonical handbook chapters, and do not authorize software implementation.

## 6. Limitations

This was a repository/document review. The review did not verify internal sponsor decisions, legal permissions, candidate deal availability, NDA clauses, data-room access, or operational procedures outside the repository. It did not execute software tests or validate a live security architecture.
