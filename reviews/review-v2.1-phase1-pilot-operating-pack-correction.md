# Review — Phase 1 Pilot Operating Pack Consistency Correction (Rev 1.2)

- **Date:** 2026-12-23
- **Reviewed artifact:** `reviews/v2.1-phase1-pilot-operating-pack.md` (Rev 1.2)
- **Reviewed commits:** `c175ad324d2b5fd5f27f882e37a6bb9b2d0de966`, `300d71dafce4d9c6e343d4c59dc1641e6ec4d0ad`
- **Disposition:** Accept as the Phase 1 design baseline, subject to one minor role-label consistency edit and sponsor decisions before technical design.
- **Scope:** Document review and arithmetic spot-check of the disclosed synthetic fixtures. No software execution or independent system test was performed.

## 1. Overall Assessment

Rev 1.2 materially resolves the prior R1–R8 review findings. The operating pack is now a coherent vendor-neutral design baseline for a tightly bounded Phase 1 pilot. It preserves the AI-IDSS Strategy & Intelligence Advisor identity, the 3-layer architecture, the 11-chapter handbook structure, deterministic underwriting, evidence provenance, human investment authority, and the restriction to retrospective replay and non-binding shadow mode.

The document should be treated as a design baseline, not as evidence that the pilot is authorized, technically implemented, legally cleared, or operationally ready.

## 2. Verification of Prior Findings

| Finding | Assessment | Review observation |
|---|---|---|
| R1 — RACI accountability | Substantially resolved; minor wording inconsistency remains | Approval gates have one A each and investment vs. legal authority are separated. However, §1.1 describes the Strategy Advisor as `R / Gatekeeper`, while Gate 5 in §1.2 assigns `A / R`. Standardize the role description to make clear that the Advisor is accountable only for the epistemic/editorial release-control gate, not investment approval. |
| R2 — Pilot modes | Resolved | Phase 1 is limited to Retrospective Replay and Non-Binding Shadow. Live binding use is explicitly future scope. |
| R3 — CFADS/NWC | Resolved | `ΔNWC = Closing NWC − Opening NWC`; an increase reduces CFADS. Purchase-price NWC peg adjustment is separately defined. |
| R4 — Fixture reproducibility | Resolved at document level | FX-01 to FX-03 now disclose enough synthetic inputs and calculation bridges to reproduce the stated outputs. Arithmetic spot-checks below are consistent. Actual execution verification remains a Stage A test, not something established by this review. |
| R5 — Financial definitions | Substantially resolved for the stated pilot scope | EBITDA, lease treatment, maintenance capex, NWC, entity-level CFADS, debt service, DSCR/ICR and equity cash-flow conventions are materially clearer. Deal-specific accounting and facility definitions still require source-backed validation. |
| R6 — Evidence vs. claims | Resolved | Extracted_Claim is first-class and supports multiple source links, source locations, support/contradiction relations and downstream model lineage. |
| R7 — NDA purge and retention | Resolved as a design policy | Earliest applicable trigger, backup handling, permitted minimal retention, Legal/Compliance approval and verification-backed purge certificate are addressed. Actual retention windows remain sponsor/legal decisions. |
| R8 — External AI permission | Resolved as a design control | Permission is scoped, evidenced, time-bounded and default-deny rather than a Boolean flag. |

## 3. Synthetic Fixture Arithmetic Spot-Check

Calculations below use the figures published in §6. They are arithmetic checks of the written examples, not execution tests of a calculation engine.

- **FX-01:** CFADS = 1,400 − 220 − 180 − 50 = LCY 950M = USD 9.50M. Structure A debt service = 513/100 + 3.06 = USD 8.19M; DSCR = 9.50/8.19 = 1.16x. Interest = 2.43 + 1.26 = USD 3.69M; ICR = 14/3.69 = 3.79x. Structure B DSCR = 9.50/7.65 = 1.24x and ICR = 14/3.15 = 4.44x.
- **FX-02:** USD CFADS = 950/120 = USD 7.9167M. Structure A debt service = 513/120 + (18 × 9% + 1.80) = USD 7.695M; DSCR = 1.03x. Structure B debt service = 45 × 9% + 4.50 = USD 8.55M; DSCR = 0.93x.
- **FX-03:** CFADS = 1,120 − 220 − 130 = LCY 770M = USD 7.70M. Structure A DSCR = 7.70/8.19 = 0.94x. EV at 6.5x EBITDA moves from USD 91.00M to USD 72.80M, a decrease of USD 18.20M.

The published rounded outputs are consistent with these calculations.

## 4. Remaining Refinement

### R1-MINOR — Align Strategy Advisor Role Label

In §1.1, change the Strategy Advisor description from `Epistemic Release Control (R / Gatekeeper)` to wording consistent with Gate 5's RACI assignment, for example:

> **Epistemic Release Control (A for Gate 5; operational gatekeeper):** Accountable for the epistemic/editorial release-control decision—claim typing, provenance, contradiction closure and memo completeness before IC distribution. This authority is limited to release control and does not confer investment approval authority.

Keep Gate 5's single A owner and the explicit separation from Gate 6 investment authority. Do not broaden the Advisor's authority.

## 5. Sponsor Decisions Still Outstanding

OD-01 through OD-07 remain open. In particular, DAM mapping, IPS hard rules, external-AI policy, freshness limits, numeric tolerances, replay case selection, and NDA purge/retention standards cannot be inferred from this document. Their presence as `[Sponsor Decision]` is correct; they must be resolved by the appropriate firm authorities before technical design is treated as approved.

## 6. Readiness and Next Step

**Disposition: Accept as design baseline, with the minor R1 wording edit above.**

The next task should be **Task 9 — Technical Design Readiness Review**. It should:
1. Check the status and evidence for OD-01–OD-07; distinguish approved, pending, not applicable and blocked.
2. Confirm actual NDA/legal clearance and permitted data-access boundaries for candidate replay cases.
3. Validate the deterministic calculation contracts and independently execute FX-01–FX-03 and NF-01–NF-09 test specifications.
4. Confirm that the proposed technical design can preserve the 3-layer architecture, evidence lineage, ACL/purge boundaries, reproducibility and human approval gates.
5. Produce a readiness decision with explicit blockers and evidence—not choose vendors or start implementation.

Do not begin implementation or select LLM, database, framework or hosting technology until the readiness review passes and the relevant sponsor decisions are evidenced.

## 7. Limitations

- This review inspected repository document content and performed manual arithmetic checks only.
- No code, calculation engine, access-control implementation, purge mechanism, or workflow was executed.
- Fixture arithmetic consistency does not establish data validity, model correctness for a real transaction, or predictive performance.
