# Chapter Brief — Chapter 6: Decision Memos & Early Warning Systems

## Identity

- **Chapter:** 6 (Part III — Intelligent Advisory & Decision Resilience | Class: **CORE**; migrated from Legacy Ch. 8 per ADR 0004)
- **Purpose:** Turn complex technical, macroeconomic, and investment outputs into high-density executive decision instruments: the *Decision Memo* and the *Early Warning System (EWS)*.
- **Reader capability improved:** Draft 1–2 page decision briefs that executives can act on immediately while preserving transparency around assumptions, trade-offs, and red flags.
- **Primary question:** How do we package AI-IDSS signals and uncertainty into executive decision memos and early warning indicators that scan rapidly?
- **Related questions:** How do we avoid alert fatigue? Which elements are mandatory in every decision memo?

## Knowledge

### Canonical concepts
- Executive Decision Memo Structure (Context → Recommendation → Evidence/Assumptions → Trade-offs → Unknowns → Decision Needed)
- Early Warning Indicator (EWI) & Threshold Design
- Red Flag Escalation Signal

### Claims
| Claim | Type | Evidence required | Canonical source |
|---|---|---|---|
| Executives require decision framing (options, opportunity cost, reversal triggers) rather than raw model metric dumps | Advisory Practice | Executive communication & decision-science literature | `research/evidence/chapter-08-evidence.md` (`E-CH08-01`) |
| EWIs without pre-agreed action triggers create alert fatigue rather than risk reduction | Operational Inference | Early-warning system design principles & Ch. 3 KLR noise-to-signal framing | `research/evidence/chapter-08-evidence.md` (`E-CH08-02`) + Ch. 3 KLR |

### Mechanism
Executive communication runs in two modes: *pull* (decision memos ahead of committee reviews) and *push* (EWIs when macro, micro, or portfolio signals breach thresholds). Both must link every material claim back to traceable evidence.

### Requirements / constraints
- Every memo example must explicitly separate *Fact*, *Inference*, and *Unknown* (referencing Ch. 2) and connect to investment economics (Ch. 3–5).

### Alternatives
- Sending 40-slide raw dashboard exports before committee meetings.

### Trade-offs
- Short memos force disciplined pruning, which requires linking technical appendices so depth remains available on demand.

### Failure modes
- *Alert fatigue:* flooding leadership with unprioritized amber warnings.
- *Buried decision:* forcing readers to scan five pages to discover what action is requested.

### Counterexamples
- During acute market shocks, a 3-bullet flash alert outperforms a full 2-page memo.

### Practical implications
- Provides a reusable *1-Page Executive Decision Memo* template and an *EWI Trigger → Owner → Action* matrix.

## Evidence boundary
- **Established:** Executive information-design principles consistent with Ch. 2 epistemic rules and Ch. 3 EWS signal calibration.
- **Not established:** Specific tooling integrations (e.g., Slack, email, BI connectors).

## Cross-references
- **Depends on:** Ch. 2, Ch. 9, Ch. 3, Ch. 4, Ch. 5
- **Used by:** Ch. 11, Ch. 7, Ch. 12
- **Related chapters:** Ch. 2 (claim typing), Ch. 3 (macro EWS signals), Ch. 11 (escalation protocols)

## Retrieval metadata
- **Questions:** How should I format an AI-assisted decision memo? How do I design EWIs without creating alert spam?
- **Concepts:** Decision Memo, Early Warning Indicator, Red Flag, Alert Fatigue
- **Cases:** Preparing a regional Investment Committee brief
- **Red flags:** Memos missing *what would change our mind* triggers

## v2.0 Additions (ADR 0003)

- **Strategy Generation Table:** Adds Howard's (1988) structured method to generate genuinely distinct multi-lever alternatives (closing Advisory Workflow Step 6).
- **Non-False-Precision MCDA Trade-Off & Dominance Protocol:** Operationalizes Keeney & Raiffa (1976) to eliminate dominated options and compare financial vs. non-financial trade-offs without arbitrary weighted-sum theater (closing Step 11).
- **Bayesian Base-Rate Fallacy & VoI Memo Gate:** Connects KLR noise-to-signal directly to Bayesian Positive Predictive Value (PPV) in §4.1 and surfaces VoI decision-flip status inside the Decision Memo template.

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
