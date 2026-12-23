# Chapter Brief — Chapter 1: The Advisor Mandate & Investment Decision Architecture

## Identity

- **Chapter:** 1 (Part I — Strategic North Star, Mandate & Epistemic Discipline | Class: **CORE**)
- **Purpose:** Establish the strategic mandate of the *Special Assistant to the Regional Director – AI-IDSS Strategy & Intelligence Advisor* and define a clear taxonomy distinguishing BI dashboards, predictive analytics, generative AI, and AI-IDSS.
- **Reader capability improved:** Map investment decision problems to the right system class and articulate the advisor's boundary clearly to both executives and technical teams.
- **Primary question:** What structurally separates AI-IDSS from BI and generative AI, and how does the advisor turn technology into stronger investment decisions?
- **Related questions:** When should a team *not* build an AI-IDSS? Where does the advisor add irreplaceable value?

## Knowledge

### Canonical concepts
- Advisor Mandate (Epistemic Bridge)
- AI-IDSS Taxonomy (BI vs Predictive Analytics vs GenAI vs AI-IDSS)
- Decision Lifecycle (Signal → Analysis → Option Framing → Executive Decision → Feedback)

### Claims
| Claim | Type | Evidence required | Canonical source |
|---|---|---|---|
| BI dashboards focus on *what happened*, whereas AI-IDSS connects signals, scenario modeling, and option framing for prospective decisions | Definition / Conceptual | DSS & decision-intelligence literature | `research/evidence/chapter-01-evidence.md` (E-CH01-01, E-CH01-02) |
| Automation bias & confabulation affect both novices and experts unless workflows enforce verification gates | Empirical / Standard | Human-factors & NIST GenAI profile | `research/evidence/chapter-01-evidence.md` (E-CH01-03, E-CH01-04, E-CH01-05) |

### Mechanism
Regional investment decisions share three traits: high capital stakes, incomplete information, and medium-to-long time horizons. AI-IDSS does not replace executive judgment; it accelerates evidence gathering, tests scenarios, and forces hidden assumptions into the open.

### Requirements / constraints
- Do not assume every reader has an ML engineering background.
- Keep the AI-IDSS definition stable across all subsequent chapters.

### Alternatives
- Traditional BI reporting centers only.
- General-purpose LLM usage without data integration or governance.

### Trade-offs
- **Traditional BI:** low cost and deterministic, but slow with unstructured signals or novel scenarios.
- **AI-IDSS:** context-rich and adaptive, but demands data governance, epistemic discipline, and higher maintenance effort.

### Failure modes
- *Solution-first syndrome:* launching an AI-IDSS initiative because of hype without defining a target decision.
- *Role drift:* reducing the advisor to a slide producer or tool operator.

### Counterexamples
- Low-risk, repetitive operational decisions governed by stable rules belong in full automation rather than AI-IDSS.

### Practical implications
- Advisors begin every initiative by defining *which decision changes if this system exists*.

## Evidence boundary
- **Established:** Conceptual taxonomy and advisor workflow role defined within the Book OS architecture.
- **Not established:** Specific ROI or time-savings figures (awaiting verified empirical sources).

## Cross-references
- **Depends on:** —
- **Used by:** Ch. 2, Ch. 9, Ch. 4, Ch. 6, Ch. 11, Ch. 12
- **Related chapters:** Ch. 9 (technical anatomy), Ch. 4 (pre-investment underwriting), Ch. 12 (90-day roadmap)

## Retrieval metadata
- **Questions:** What is an AI-IDSS? How does it differ from BI? What does an AI-IDSS Advisor actually do?
- **Concepts:** Advisor Mandate, AI-IDSS Taxonomy, Decision Lifecycle
- **Cases:** Evaluating a vendor pitch for an AI decision tool
- **Red flags:** AI projects without a clearly named target decision

## v2.0 Additions (ADR 0003)

- **6-Stage Decision Lifecycle:** Inserts **Stage 0 — Strategic Framing, Objective Hierarchy & Hard/Soft Constraints** ahead of Signal Ingestion (closing Advisory Workflow Steps 1–2).
- **Decision Framing Charter:** 1-page Stage 0 protocol capturing the strategic question, target objectives, hard constraints, risk budget, reversibility tier, and Priority Intelligence Requirements (PIRs).
- **Evidence & Cross-Reference Hygiene:** Adds Dietvorst, Simmons & Massey (2015) (`E-CH01-06`) for *Algorithm Aversion* and corrects pre-ADR-0002 downstream chapter numbers (`Ch. 2 & 8`, `Ch. 11 & 11`).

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
