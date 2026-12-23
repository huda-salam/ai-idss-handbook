# Independent Review — Phase 1 Domain & Interface Contract Specification (Task 10)

- **Review date:** 2026-12-23
- **Repository / branch:** `huda-salam/ai-idss-handbook` / `main`
- **Task 10 target commit:** `dc9317ca71d636cc5ab824cc030b439381c2f2fe`
- **Target specification:** [v2.1 Phase 1 Domain & Interface Contract Specification](https://github.com/huda-salam/ai-idss-handbook/blob/main/reviews/v2.1-phase1-domain-and-interface-contract-specification.md)
- **Target file blob:** `9836d35ebb4f34ab02be9ef1516fb410b45b956e`
- **Verdict:** **CONDITIONALLY ACCEPTED**
- **Scope:** Independent document/design review only. No software implementation or software test execution is claimed.

## 1. Executive Assessment

The Task 10 specification is now present on `main` and materially advances the Phase 1 design. It correctly separates `Scenario` from `DecisionRecord`, defines 16 domain objects, establishes a deterministic underwriting boundary, describes six state-machine/workflow areas, specifies nine technology-neutral ports, covers seven data surfaces for ACL propagation, and provides FX, negative, and contract-test vectors.

It preserves the canonical three-layer architecture and Clean Architecture intent. It explicitly keeps Phase 1 to retrospective replay and non-binding shadow mode, defers live binding and vendor/topology choices, and states that its fixtures have not been executed. The OD-01–OD-07 qualification is appropriately framed as repository evidence, not proof that no external approvals exist.

However, several material contract defects remain. Most importantly, the CFADS definition and debt hedge invariant can produce a double deduction; the reproducibility test does not establish a trusted approved-model baseline against which a changed formula can be detected; and key debt-period, currency aggregation, and default-deny permission semantics remain under-specified. These should be corrected before implementation begins. The document is suitable as a strong provisional design baseline, not yet as a frozen implementation contract.

## 2. Overall Readiness Verdict

**CONDITIONALLY ACCEPTED**

Acceptance is conditional on resolving all Critical findings before implementation and the High findings before pilot implementation. This is not sponsor/legal approval, authorization to ingest live deal data, approval of external AI use, or evidence that FX/NF/CT tests have passed.

### Readiness by dimension

| Dimension | Assessment | Rationale |
|---|---|---|
| Domain model integrity | Mostly sound; corrections needed | Scenario/Decision separation is correct; record identity, version semantics and some relationships need tightening. |
| Domain/interface contracts | Partial | Typed ports exist, but error, nullability, stale/unknown and execution context semantics are not uniformly complete. |
| Deterministic underwriting | Not implementation-ready | Hedge-cost double-counting ambiguity and debt-period/currency aggregation gaps affect financial correctness. |
| State machines/workflow | Mostly sound; corrections needed | Explicit forbidden transitions and human gates are good; Evidence and UnderwritingRun lifecycles need additional states/clarification. |
| Security/governance | Strong direction; not implementation-ready | Pre-retrieval ACL, default-deny egress, seven surfaces and watermark rules are present; revocation, external-provider data surfaces and permission record defaults need precision. |
| Clean Architecture / 3-layer | Aligned | Domain/persistence separation and technology-neutral ports preserve the existing three-layer stack. |
| Testability | Good specification start; not executed | FX01–03 are largely reproducible from shared assumptions; NF/CT tests need stronger oracle and state assertions. |

## 3. Scope and Evidence Inspected

### 3.1 Repository state

Latest commits were queried on `main`. Relevant commits:

- Task 10 specification: `dc9317ca71d636cc5ab824cc030b439381c2f2fe` — `spec: add v2.1 Phase 1 vendor-neutral domain and interface contract specification`.
- Prior blocked-review report: `9f293e5c6d89949faeded5022331e1b5c4759e7a`.
- Task 9 readiness review commit: `1221950d14b6e02059fe42e90b6706e974cbc396`.
- Task 9 review artifact commit: `7ca2fa83835a6b6abe47ac871ad2eec660525860`.
- Operating Pack Rev 1.2 consistency commit: `300d71dafce4d9c6e343d4c59dc1641e6ec4d0ad`.

### 3.2 Documents inspected

1. `reviews/v2.1-phase1-domain-and-interface-contract-specification.md` — full Task 10 specification.
2. `reviews/v2.1-technical-design-readiness-review.md` — Task 9 technical design readiness report.
3. `reviews/review-v2.1-technical-design-readiness.md` — latest Task 9 review.
4. `reviews/v2.1-phase1-pilot-operating-pack.md` — Phase 1 Operating Pack Rev 1.2.
5. `foundation/architecture.md` — canonical concept ownership and architecture map.
6. `chapters/chapter-03/index.md` — three-layer architecture, deterministic engine, RAG/reasoning/action separation.
7. `chapters/chapter-04/index.md` — provenance, data quality, classification, pre-retrieval ACL and security.
8. `chapters/chapter-09/index.md` — human authority, HITL gates, Decision Records and override accountability.

No canonical chapter or architecture document was modified by this review.

### 3.3 Evidence limitations

- No software implementation was inspected or executed.
- FX-01–FX-03, NF-01–NF-09 and CT-01–CT-07 remain specified test vectors; Task 10 explicitly says zero software tests have been executed.
- No sponsor/legal approval, DAM mapping, NDA clearance, data access, external AI permission, or live operational SLA is inferred from the repository.
- No live deal data was inspected.
- The review assesses contract completeness and internal consistency, not legal enforceability or production security certification.

## 4. Detailed Findings by Severity

### Critical — must resolve before implementation

#### C-01 — CFADS hedge-cost rule conflicts with the debt hedge-inclusion invariant

- **Exact location:** Task 10 §3, `Debt` invariant; §3 `FinancialPeriod.ongoing_hedge_costs`; §4.3 Entity-Level CFADS.
- **Evidence:** The `Debt` invariant says that when `hedge_included_in_rate = true`, the hedge spread must not be deducted again in CFADS. But `FinancialPeriod.ongoing_hedge_costs` is mandatory and §4.3 always subtracts `Ongoing Hedge Costs`. No rule maps a specific hedge cost to a debt tranche or defines when the field must be zero/excluded.
- **Why it matters:** The same hedge cost can be included in debt interest and deducted again from CFADS, understating DSCR and potentially changing a bid/no-bid conclusion.
- **Recommended correction:** Define one unambiguous accounting location for every hedge cost. Add explicit per-facility/per-period hedge-cost allocation and inclusion flags, then specify validation that rejects duplicated inclusion. State whether a hedge premium is a financing cash flow in debt service or an operating cash flow in CFADS; do not permit both for the same cost. Add a negative fixture that deliberately duplicates it and expects a hard validation failure.
- **Blocks next stage:** **Yes — implementation must not begin until resolved.**

#### C-02 — NF-05 does not prove that a changed calculation formula will be detected

- **Exact location:** Task 10 §3 `ReproducibilityManifest`; §4.5 Reproducibility Rule; §8.2 NF-05.
- **Evidence:** NF-05 expects a changed DSCR formula to be caught by `model_version_id` / `output_hash` mismatch. But the manifest is emitted by the same calculation execution. If a modified formula is assigned a new model version and produces a new output/manifest/hash, the document does not specify a trusted approved-model registry, signed build/artifact digest, or expected benchmark oracle that makes the alteration fail.
- **Why it matters:** A self-consistent hash proves identity/integrity of the produced output relative to its recorded inputs only if the expected code/model identity is trusted. It does not by itself prove that the formula is the approved formula. The current NF-05 claim is stronger than the specified mechanism.
- **Recommended correction:** Define a trusted model-release record or equivalent approved artifact identity, including immutable source/build digest, reviewer approval, effective version, and compatibility with the manifest. Gate 3 must compare the run against that approved identity. Add a tampered-formula test where the altered code reports its own new version/hash and verify that it is still rejected because the artifact is not approved.
- **Blocks next stage:** **Yes — implementation must not begin until resolved.**

### High — must resolve before pilot implementation

#### H-01 — Debt schedule is not sufficiently specified for period-correct DSCR/ICR

- **Exact location:** Task 10 §3 `Debt`; §4.2 Period Alignment; §4.3 Scheduled Debt Service and Coverage Ratios; §8.1 FX fixtures.
- **Evidence:** `Debt` defines `principal_amount`, `rate_basis`, `base_rate_or_fixed_rate`, `spread_bps`, `annual_amortization_schedule`, `recurring_fees`, `lease_debt_service`, and `bullet_maturity_date`. It does not define schedule dates/frequency, day-count basis, rate reset dates/index source, interest accrual convention, payment timing, or treatment of intra-period amortization. Period alignment only gives an annual 12-month example.
- **Why it matters:** Interest and principal can be materially different depending on timing and accrual conventions. A single annual amortization percentage is insufficient to implement arbitrary annual, quarterly, monthly or stub-period DSCR consistently.
- **Recommended correction:** Define the minimum Phase 1 debt schedule granularity and required fields (payment date/period, opening balance, principal due, rate/reset inputs, accrual basis, fees, currency, maturity/bullet). If Phase 1 intentionally supports annual-only debt service, state that as a hard scope limit and reject unsupported schedules.
- **Blocks next stage:** **Yes, before pilot implementation.**

#### H-02 — Currency/period representation of ScenarioOutput is ambiguous for multi-entity or multi-currency deals

- **Exact location:** Task 10 §3 `FinancialPeriod`, `Debt`, `InputSet`, `ScenarioOutput`; §4.3 FX Translation.
- **Evidence:** `FinancialPeriod` and `Debt` are entity-level and currency-tagged, while `ScenarioOutput` contains a single `cfads_local`, a single `cfads_base`, and a `base_currency`. The output does not identify which entity/local currency/period the local amount belongs to, nor the FX observations and aggregation/consolidation method used when multiple debt-servicing entities or local currencies exist.
- **Why it matters:** The same field can represent different local currencies or aggregation scopes. That makes the output hard to reproduce, compare, or audit, and can conceal currency/period mismatches.
- **Recommended correction:** Make output grain explicit: entity/facility/period-level components plus a clearly defined aggregated result, or a typed collection keyed by entity, currency, period and FX reference. Include FX rate IDs, quote convention, translation timestamp and aggregation policy in the manifest/lineage.
- **Blocks next stage:** **Yes, before pilot implementation.**

#### H-03 — ExternalAIPermission default-deny state conflicts with mandatory approval metadata

- **Exact location:** Task 10 §3 `Deal` and `ExternalAIPermission`; §5.4 ExternalAIPermission; §5.6 Gate 1B.
- **Evidence:** The `Deal` invariant requires an `ExternalAIPermission` record before evidence ingestion; the permission state defaults to `DENIED`. But the object marks `source_authority`, `approver_id`, `permitted_data_classification`, `provider_or_runtime_scope`, `effective_date_utc`, `expiry_or_revocation_date_utc`, and `evidence_ref` mandatory. The default-denied state has no specified representation when there is no approval evidence/approver/runtime grant.
- **Why it matters:** Implementers cannot tell whether the default deny is an implicit policy result, a persisted denial record with a different schema, or a permission object with fabricated/empty approval fields. That can weaken the default-deny boundary.
- **Recommended correction:** Separate a policy evaluation result (default `DENIED`) from a granted permission record, or define a discriminated union with state-specific required fields. A denied/missing record must require no approval metadata; only `PERMITTED_SCOPED` requires valid authority, approver, scope, effective/expiry and evidence.
- **Blocks next stage:** **Yes, before pilot implementation.**

#### H-04 — Evidence lifecycle has no explicit state for eligible/available retrieval

- **Exact location:** Task 10 §5.1 Evidence; §6 EvidenceRetrievalPort.
- **Evidence:** `Received_Unverified` can transition only to `Stale`, `Superseded`, or `Purged`. There is no explicit state for quarantined, scanned/validated, indexed, or eligible for retrieval. Yet the retrieval port filters on `doc_states` and `exec_statuses`.
- **Why it matters:** The interface cannot precisely determine which received documents may be retrieved for extraction or synthesis, and whether unverified, malware-scanned, stale, superseded or restricted documents are eligible. The contract risks adapters inventing divergent interpretations.
- **Recommended correction:** Define the minimal evidence availability lifecycle and explicit retrieval eligibility predicate. Distinguish “available for extraction as untrusted source” from “approved claim for underwriting”; never imply that retrieval eligibility means the document or its claims are verified.
- **Blocks next stage:** **Yes, before pilot implementation.**

#### H-05 — `Scenario` run lifecycle collapses execution and validation into one transition

- **Exact location:** Task 10 §5.3 UnderwritingRun (`Scenario.run_state`); §5.6 Gates 3–5.
- **Evidence:** `Draft_Unapproved` transitions directly to `Blocked_Invalid_Or_Stale_Input` or `Approved_For_Replay_Or_Shadow`. The latter requires a clean validation, manifest and Gate 3 sign-off, but the state machine has no explicit `Queued`, `Running`, `Completed`, `Failed`, or `Awaiting_Validation` state.
- **Why it matters:** Execution failure, timeout, partial output, retry, completed-but-unvalidated output and validated output are materially different conditions. Without them, idempotency and failure recovery cannot be contract-tested.
- **Recommended correction:** Define a minimal run lifecycle separating calculation execution from Risk Challenger validation, including terminal failure and retry semantics. Keep a completed output immutable even if validation rejects it; require a new run/version for recalculation.
- **Blocks next stage:** **Yes, before pilot implementation.**

#### H-06 — DecisionRecord closure invariants do not consistently enforce all mandatory authority fields

- **Exact location:** Task 10 §3 `DecisionRecord`; §5.5 DecisionRecord.
- **Evidence:** The record marks `legal_owner_A`, `model_validator_A`, and `epistemic_release_owner_A_gate5` mandatory, but closure validation explicitly requires only `investment_owner_A`, blind-first-pass evidence, watermark, locked outputs and override rationale. Gate ownership is also described as single-`A` in the workflow.
- **Why it matters:** A record may satisfy the stated closure rule while lacking the other authority evidence that its schema says is mandatory. This undermines accountability and audit reconstruction.
- **Recommended correction:** Either require and validate every role field at closure, with gate-specific evidence references, or make fields optional when a gate was not applicable and record a typed applicability reason. Link each owner to the actual gate approval event rather than merely storing a user ID.
- **Blocks next stage:** **Yes, before pilot implementation.**

#### H-07 — Purge and revocation contracts need explicit external-provider and failure semantics

- **Exact location:** Task 10 §6 `RetentionAndPurgePort`; §7 Security & Governance Contracts.
- **Evidence:** Seven surfaces include vault, indexes/embeddings, caches, generated documents, logs/traces, exports and backups. The egress contract also allows external/cross-boundary runtime use after permission. No explicit contract says how provider-side prompts, request logs, abuse-monitoring retention, vendor backups, subprocessors, or provider deletion attestations are included in purge verification. `execute_purge` and `verify_zero_residuals` also lack typed partial-failure/retry/unknown outcomes.
- **Why it matters:** A local seven-surface purge certificate could be mistaken for end-to-end deletion even when data was transmitted to a provider or a downstream adapter failed. A binary zero-residual claim is unsafe if one surface could not be verified.
- **Recommended correction:** Define an external-recipient surface/register whenever egress occurs, include provider/subprocessor retention/deletion evidence where contractually applicable, and make purge verification return per-surface `VerifiedZero`, `ResidualFound`, `NotVerifiable`, or `NotApplicable`. Never issue a clean certificate on partial or unknown verification.
- **Blocks next stage:** **Yes, before pilot implementation if external egress or purge certification is in scope.** No real-data pilot until resolved and approved.

### Medium — should resolve during detailed design

#### M-01 — Required/optional/unknown/invalid/stale semantics are not normalized across contracts

- **Exact location:** Task 10 §§3–6.
- **Evidence:** The specification uses `M`, `O`, `S`, `Unknown`, `Blocked`, `Stale`, `Invalid`, and optional reviewer fields, but does not provide one global rule for absent vs null vs unknown vs not-applicable vs rejected vs stale values, or for whether a value can be present while invalid.
- **Why it matters:** Different adapters may map missing fields and business unknowns differently, leading to silent defaults and inconsistent validation.
- **Recommended correction:** Add a compact contract semantics section: field presence/nullability; explicit tagged unknown reasons; invalidity and stale metadata; not-applicable semantics; and rules for preserving raw source value alongside normalized value.
- **Blocks next stage:** Not for design validation; should be closed before detailed interface schemas are frozen.

#### M-02 — Authenticated SecurityContext is not consistently present on port signatures

- **Exact location:** Task 10 §6.
- **Evidence:** The section says every port call carries `SecurityContext`, but `DeterministicCalculationPort.validate_input_set`, `run_scenario`, `CitationVerificationPort.verify_memo`, and `RetentionAndPurgePort.verify_zero_residuals` signatures omit `ctx`.
- **Why it matters:** Implementers may disagree whether these operations are intentionally context-free pure domain functions or must enforce caller authorization/audit context at the application boundary.
- **Recommended correction:** Distinguish pure domain functions (no security context) from application use-case ports (authenticated context required), and show the application service that authorizes, invokes the pure function, and records audit events.
- **Blocks next stage:** No, if resolved in detailed design.

#### M-03 — Evidence and claim versioning/temporal validity need stronger formal identity rules

- **Exact location:** Task 10 §§2–3 and §5.1–5.2.
- **Evidence:** `Evidence` has `doc_version` and `as_of_date`; `ExtractedClaim` has `extraction_version`, applicable period and reviewer timestamp. There is no explicit immutable claim revision ID/content hash, valid-time vs recorded-time distinction, or rule for what happens to approved claims when source evidence is later superseded or corrected.
- **Why it matters:** Historical replay requires knowing what was believed and available at the original decision time, not merely the latest claim state.
- **Recommended correction:** Add bitemporal or equivalent effective-time/recorded-time fields, immutable claim revision identity/hash, and explicit dependency invalidation rules that preserve historical InputSets and DecisionRecords.
- **Blocks next stage:** No for synthetic contract design; should be resolved before live data integration.

#### M-04 — Port error contracts are only partly typed

- **Exact location:** Task 10 §6.
- **Evidence:** Some ports enumerate errors, but others return broad `ValidationError`, `BlockedError`, `DomainMathError`, generic `Deny(reason)`, or untyped execution reports. Retryability, partial success, correlation IDs and stable error codes are not consistently specified.
- **Why it matters:** Contract tests and adapters need predictable behavior for retry, fail-closed handling, user-facing explanation and audit.
- **Recommended correction:** Define a shared error envelope with stable code, category, retryability, safe message, correlation ID and structured defects; keep domain validation errors distinct from infrastructure failures.
- **Blocks next stage:** No, but needed before adapter implementation.

#### M-05 — Reproducibility manifest needs stronger execution-environment identity

- **Exact location:** Task 10 §3 `ReproducibilityManifest`; §4.5.
- **Evidence:** The manifest records `dependency_lock_hash`, `execution_environment_id`, engine/model versions and output hash, but does not define what the environment ID resolves to (runtime/compiler, decimal library, locale/timezone, calculation configuration, reference data).
- **Why it matters:** “Same environment” is not objectively testable if the identifier does not resolve to immutable environment contents.
- **Recommended correction:** Define the minimum environment manifest and ensure the ID resolves to immutable, retrievable metadata; include all calculation-affecting configuration and reference data.
- **Blocks next stage:** No for synthetic tests; should be resolved before implementation sign-off.

#### M-06 — NF-06 overstates the guarantee that a targeted claim will always be extracted

- **Exact location:** Task 10 §8.2 NF-06.
- **Evidence:** The expected result says the hidden prompt is ignored and the lease claim is still extracted. Prompt-injection isolation can prevent instructions from being treated as authority, but it cannot guarantee extraction completeness for every document/layout.
- **Why it matters:** A test that asserts successful extraction may reward brittle behavior or hide OCR/parser failures.
- **Recommended correction:** Assert that embedded instructions are never executed, extraction remains constrained to the target schema, provenance/quotes are retained, and extraction uncertainty or failure is surfaced for human review. Use a separate fixture to test completeness on a known synthetic document.
- **Blocks next stage:** No.

#### M-07 — Audit and purge retention exceptions need a clear immutable boundary

- **Exact location:** Task 10 §3 `DecisionRecord` / `PurgeCertificate`; §7.6–8.
- **Evidence:** `DecisionRecord` is immutable after closure except appending `purge_cert_id`; minimal non-confidential audit retention is permitted if NDA/legal allows it. The exact retained fields, redaction method, and separation from purged deal content are not specified.
- **Why it matters:** A purge operation could either retain too much confidential material or remove the minimum evidence needed to prove the purge and decision history.
- **Recommended correction:** Define a separately controlled, minimal retention record with an explicit allowlist, redaction/tokenization policy, retention deadline and Legal authorization reference.
- **Blocks next stage:** No for synthetic validation; required before real NDA data.

### Low — editorial/non-blocking

#### L-01 — Terminology and identity labels should be normalized

- **Exact location:** Task 10 §§2–6.
- **Evidence:** The document uses `UnderwritingRun` as a state-machine label over `Scenario.run_state`, `DecisionRecord` as a human verdict, and multiple variants such as `ExternalAIPermission` / `External_AI_Permission` in upstream artifacts.
- **Why it matters:** Minor naming drift increases mapping overhead.
- **Recommended correction:** Publish a canonical glossary and stable enum/type names; retain legacy names only in explicit mapping notes.
- **Blocks next stage:** No.

## 5. Contract and Domain-Model Consistency Assessment

### Strengths

- The 11-row/12-logical-record ambiguity is resolved explicitly: `Scenario` and `DecisionRecord` have separate identities and lifecycles.
- The 16-object model separates source evidence, extracted claims, assumptions, approved input snapshots, scenario outputs, reproducibility manifests, permissions and purge certificates.
- Domain objects are explicitly separated from DTO/storage representations.
- `InputSet` and `ScenarioOutput` are immutable snapshots; historical outputs are not to be silently rewritten.
- Evidence links preserve source page/clause references, verbatim quotes and Supports/Contradicts relationships.
- Entity relationship edges distinguish legal facts, reported claims and AI inferences.
- IRR/MOIC remains optional pending sponsor decision rather than being silently added to MVP scope.

### Gaps

- The debt and currency structures do not yet define sufficient calculation grain for multiple periods, facilities, entities and currencies (H-01/H-02).
- The temporal model does not yet fully distinguish effective time from recorded/review time (M-03).
- Required/optional field notation is useful but lacks a global semantic contract for unknown, null, stale and not-applicable values (M-01).
- The `Evidence` and `UnderwritingRun` state machines omit lifecycle states needed for reliable orchestration (H-04/H-05).
- The `ExternalAIPermission` default-deny model needs a discriminated representation (H-03).

## 6. Security and Governance Assessment

### Strengths

- Authorization is required before ranking, keyword search, semantic retrieval and cache lookup; post-filter-only access control is prohibited.
- ACL/classification propagation explicitly covers raw VDR, indexes/embeddings, caches, generated outputs, logs/traces, exports and backups.
- External AI egress is default-deny when permission is missing, expired, revoked or scope-mismatched.
- Permission is scoped to classification and provider/runtime, with an approver and evidence reference.
- Phase 1 watermark is mandatory and formal IC repository insertion is prohibited for shadow output.
- Purge requires technical verification and Legal/Compliance certification; residual artifacts block certification.
- Human decision authority remains separate from AI; Gate 5 is described as epistemic/editorial, not investment approval.

### Gaps

- Permission record state-specific schema is ambiguous (H-03).
- External-provider retention and deletion proof are not fully connected to the seven-surface purge contract (H-07).
- Revocation SLA is correctly left as a sponsor decision, but adapters need a fail-closed behavior when live entitlement status cannot be checked.
- The system must preserve the distinction between shadow output and any official decision record. The mandatory watermark is useful, but the exact permitted storage location and metadata treatment for retrospective replay should be confirmed in detailed design.

## 7. Testability Assessment

### FX-01–FX-03

The three numerical fixtures are materially more reproducible than a narrative-only specification. Shared debt structures and step-by-step calculation bridges allow an independent reviewer to recalculate core CFADS, debt service, DSCR and ICR targets. The arithmetic presented for FX-01 and FX-02 is internally consistent at the displayed precision; FX-03's stated CFADS and DSCR are also consistent with the supplied synthetic values.

They are not yet complete executable contracts because:
- debt timing/accrual conventions are not fully specified (H-01);
- hedge-cost inclusion needs an explicit no-double-counting rule (C-01);
- multi-entity/multi-currency output grain is not explicit (H-02);
- sponsor-approved rounding/tolerance and freshness thresholds remain parameters, not approved values (OD-04/OD-05).

### NF-01–NF-09 and CT-01–CT-07

The vectors cover meaningful failure classes: missing evidence, stale inputs, mixed units, contradictory claims, formula tampering, prompt injection, ACL/purge leakage, unsupported memo claims, shadow contamination, invalid transitions, unauthorized permission activation, cross-deal access, revocation, numeric drift and reproducibility.

The following improvements are needed:
- NF-05 needs a trusted approved-model identity/oracle (C-02).
- NF-06 should test instruction isolation and escalation, not guarantee successful extraction (M-06).
- NF-07 needs per-surface verification outcomes and external-provider coverage (H-07).
- CT-05 must define what happens if entitlement/revocation status cannot be fetched: fail closed.
- CT-07 should assert equality of canonicalized numerical payloads and manifests, with explicit exclusions for non-deterministic metadata such as wall-clock timestamps; otherwise hashing the whole manifest may cause false mismatches.
- Add tests for hedge-cost double counting, default-deny record representation, unsupported debt periods, multi-currency aggregation, partial purge failure and missing gate-owner evidence.

**Execution status:** No software tests have been executed. This report does not label any fixture as passed.

## 8. Corrections Required Before Implementation

1. Resolve C-01: make hedge-cost inclusion mutually exclusive across CFADS and debt service.
2. Resolve C-02: anchor reproducibility to an approved immutable model artifact/release identity.
3. Define the minimum supported debt schedule and interest accrual conventions (H-01).
4. Define output grain and FX/period/entity aggregation semantics (H-02).
5. Redesign ExternalAIPermission as an unambiguous default-deny policy result plus state-specific grant record (H-03).
6. Add explicit Evidence retrieval-eligibility lifecycle and predicate (H-04).
7. Separate Scenario execution, completion, failure and validation states (H-05).
8. Align DecisionRecord closure checks with mandatory gate-owner evidence (H-06).
9. Define end-to-end purge verification for external recipients and partial/unverifiable outcomes (H-07).

Do not begin production or pilot implementation until the Critical and High findings are closed. Detailed design can then refine the Medium findings before adapter contracts are frozen.

## 9. Remaining Sponsor/Legal Decisions

The specification correctly retains OD-01–OD-07 as open decisions. The repository contains no approval evidence for them in the reviewed artifacts; this does not prove that approvals do not exist outside the repository.

- **OD-01:** Map gate roles and single accountable owners to the firm's Delegated Authority Matrix.
- **OD-02:** Approve IPS hard rules, non-compensatory constraints and materiality tiers.
- **OD-03:** Approve external AI policy, data classes, permitted runtimes, PII redaction and cross-border transfer basis.
- **OD-04:** Set data freshness limits and operational SLAs.
- **OD-05:** Approve numeric tolerance, decimal rounding and DCF/IRR/MOIC scope.
- **OD-06:** Select retrospective cases, obtain NDA/legal clearance and approve Stage B comparison metrics.
- **OD-07:** Approve NDA purge triggers, permitted minimal audit retention, backup window and purge verification standard.

IRR/MOIC should remain optional until OD-05 is decided. No legal permission, sponsor acceptance, NDA clearance, external AI access or DAM mapping is inferred by this review.

## 10. Recommended Next Task

**Task 11 — Phase 1 Domain Contract Correction and Synthetic Acceptance-Test Specification**

This should precede a broad acceptance-test expansion. Keep it narrowly scoped:

1. Correct C-01 and C-02 and the High findings H-01–H-07 in the Task 10 specification.
2. Add synthetic test vectors for hedge-cost duplication, tampered-but-self-versioned calculation code, default-deny permission, invalid debt schedule, multi-currency output, incomplete evidence lifecycle, failed scenario execution, missing gate approvals and partial purge verification.
3. Define expected input, state, output/error code, audit event and non-binding disposition for each vector.
4. Independently recalculate FX-01–FX-03 after the contract corrections.
5. Mark all tests as **specified**, **manually recalculated**, **implemented**, or **executed**; do not claim a pass without execution evidence.

Do not modify canonical chapters, choose vendors, freeze deployment topology, connect live deal data, or authorize live binding in Task 11. Keep OD-01–OD-07 outside the technical team's authority.

After Task 11 corrections and review, the next stage can be an implementation-readiness decision pack, conditional on sponsor/legal decisions and verified access permissions.

---

**Review integrity statement:** This is an independent review of the committed Task 10 specification and the repository artifacts listed above. It identifies design gaps; it does not claim software tests passed, sponsor/legal approval exists, or live data access is authorized.
