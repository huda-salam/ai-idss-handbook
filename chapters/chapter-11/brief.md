# Chapter Brief — Chapter 11: Human-in-the-Loop & Decision Accountability

## Identity

- **Chapter:** 11 (Part V — Governance, Accountability & Capability Rollout | Class: **CORE**; migrated from Legacy Ch. 9 per ADR 0004)
- **Purpose:** Define clear authority boundaries between AI-IDSS and human leaders via *HITL Gates*, *Decision Rights* (RACI), override protocols, and auditable *Decision Records*.
- **Reader capability improved:** Design accountability mechanisms ensuring every material capital decision has a named human owner, evidence trail, and logged override rationale.
- **Primary question:** Where must human control gates sit inside an AI-IDSS workflow, and how should approvals or overrides be documented?
- **Related questions:** What distinguishes effective HITL from rubber-stamping? What belongs inside a Decision Record?

## Knowledge

### Canonical concepts
- HITL Gate (Human-in-the-Loop vs. Human-on-the-Loop)
- Decision Rights Matrix (RACI for AI-IDSS)
- Override Protocol & Decision Record

### Claims
| Claim | Type | Evidence required | Canonical source |
|---|---|---|---|
| Rubber-stamp HITL (rapid approval without evidence verification) creates an illusion of safety without lowering risk | Governance Inference | Human-factors & AI governance literature | `research/evidence/chapter-09-evidence.md` (`E-CH09-01`..`E-CH09-03`) |
| Logging override rationale and market context at decision time is essential for portfolio learning and auditability | Governance Principle | Decision-journaling & risk-governance literature | `research/evidence/chapter-09-evidence.md` (`E-CH09-01`..`E-CH09-03`) |

### Mechanism
Human oversight scales with materiality and irreversibility: the higher the capital stake and the harder a decision is to unwind, the stricter the HITL gate and independent review requirement.

### Requirements / constraints
- Align the *Decision Record* structure with `templates/decision-record.md` in Book OS.

### Alternatives
- Full automation with no human gate, or manual sign-off on every trivial signal.

### Trade-offs
- Strict HITL gates slow execution speed, so reserve them for decisions with material risk or irreversibility.

### Failure modes
- *Accountability vacuum:* blaming "the AI recommendation" after a bad outcome.
- *Silent override:* ignoring system warnings without documenting why.

### Counterexamples
- Low-risk public-news tagging can run under *Human-on-the-Loop* periodic sampling.

### Practical implications
- Advisors maintain a 3-tier gate model: Gate Tier 1 Monitored Automation, Gate Tier 2 Advisor Review, Gate Tier 3 Investment Director / IC Sign-Off.

## Evidence boundary
- **Established:** Governance principles and decision-rights separation.
- **Not established:** Transaction-level legal sign-off rules (general supervisory expectations across Indonesia OJK, MAS FEAT, HKMA ART, and Japan METI/FSA are logged in `research/evidence/regulatory-and-standards-landscape.md`, while binding legal sign-off remains with local counsel).

## Cross-references
- **Depends on:** Ch. 1, Ch. 10, Ch. 4, Ch. 5, Ch. 6
- **Used by:** Ch. 7, Ch. 12
- **Related chapters:** Ch. 6 (decision memos), Ch. 7 (automation bias)

## Retrieval metadata
- **Questions:** Who owns an AI-assisted decision? How do we avoid rubber-stamp HITL? What goes into a Decision Record?
- **Concepts:** HITL Gate, Decision Rights (RACI), Override Protocol, Decision Record
- **Cases:** Documenting an Investment Director's override of an AI risk flag
- **Red flags:** Missing named human decision owner

## v2.0 Additions (ADR 0003)

- **Official Federal Reserve SR 11-7 Reference:** Replaces third-party mirror (`REF-04`) with the official `federalreserve.gov` URL.
- **Calibrated Decision Record & Override Value-Add:** Adds structured *Probabilistic Forecast Band*, *Reference Class Benchmark*, *W3C PROV-DM Lineage ID*, and *Outcome Resolution / Brier Score* fields (Brier, 1950; Mellers et al., 2015) plus quarterly tracking of whether human overrides added or destroyed value relative to Layer 2 baselines.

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
