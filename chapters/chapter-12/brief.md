# Chapter Brief — Chapter 12: The 90-Day Roadmap, Evaluation & Maintenance

## Identity

- **Chapter:** 12 (Part V — Governance, Accountability & Capability Rollout | Class: **CORE**; migrated from Legacy Ch. 11 per ADR 0004)
- **Purpose:** Integrate the entire handbook into an actionable execution plan: a first 90-day advisor roadmap, outcome-based evaluation metrics, and a living playbook maintenance cycle.
- **Reader capability improved:** Sequence high-signal AI-IDSS initiatives from day one and measure success by decision quality rather than tool adoption vanity metrics.
- **Primary question:** How should an advisor launch, evaluate, and sustain an AI-IDSS capability incrementally without stalling in pilot purgatory?
- **Related questions:** Which metrics prove AI-IDSS actually works? What triggers a handbook or protocol update?

## Knowledge

### Canonical concepts
- 90-Day Advisor Execution Roadmap (Days 1–30 Audit & Alignment → Days 31–60 Pilot & Guardrails → Days 61–90 Operational Cadence)
- Outcome-Based Evaluation Metrics (vs. Activity/Model Metrics)
- Living Playbook Maintenance Cycle

### Claims
| Claim | Type | Evidence required | Canonical source |
|---|---|---|---|
| Measuring AI-IDSS purely by prompt counts or dashboard logins produces vanity metrics disconnected from decision outcomes | Inference / Principle | Performance-management & AI metric-gaming literature | `research/evidence/chapter-11-evidence.md` (`E-CH11-01`, `E-CH11-02`) |
| Phased 90-day sequencing grounded in institutional maturity diagnosis and narrow early wins outperforms big-bang rollouts | Operational Principle | Executive transition & change-management literature | `research/evidence/chapter-11-evidence.md` (`E-CH11-03`) |
| Event-driven maintenance (triggered by drift, regulatory change, or decision-record reviews) keeps playbooks from going stale | Operational Principle | AI Management System standards & Book OS Governance | `research/evidence/chapter-11-evidence.md` (`E-CH11-04`), `core/governance.md` |

### Mechanism
Start with one medium-frequency, bounded-risk decision workflow (*narrow high-signal pilot*), wire in a Decision Record and before/after metrics, and expand to adjacent regional portfolios only after the pilot clears committee review against pre-agreed scale or kill criteria.

### Requirements / constraints
- Avoid universal cost-savings or timeline guarantees; frame metrics as adaptable templates.

### Alternatives
- *Big-bang transformation:* replacing every reporting system and executive workflow at once.

### Trade-offs
- Incremental rollouts feel slower to impatient sponsors, but dramatically cut operational risk and boost leadership adoption.

### Failure modes
- *Pilot purgatory:* running endless demos that never enter the actual executive decision cadence.
- *Unmaintained guardrails:* leaving access or freshness rules unchanged after models or data feeds shift.

### Counterexamples
- Organizations with mature data lineage and existing decision journals can compress the initial 30-day audit phase.

### Practical implications
- Provides a *90-Day Launch Checklist* and an *Outcome KPI Template* (risk-detection lead time, memo rework rate, Decision Record completeness).

## Evidence boundary
- **Established:** Phased rollout logic, Goodhart metric-gaming dynamics, Balanced Scorecard leading/lagging pairing, and continuous PDCA governance.
- **Not established:** Universal industry implementation cost/time benchmarks (`Unknown`).

## Cross-references
- **Depends on:** Ch. 1–11
- **Used by:** —
- **Related chapters:** Ch. 1 (mandate), Ch. 11 (decision record), Ch. 7 (red-team)

## Retrieval metadata
- **Questions:** What should an AI-IDSS Advisor do in the first 90 days? How do we measure AI-IDSS ROI and impact?
- **Concepts:** 90-Day Roadmap, Outcome Metrics, Living Playbook
- **Cases:** Onboarding a new advisor or launching a regional AI-IDSS function
- **Red flags:** KPIs limited to active-user counts or feature releases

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
