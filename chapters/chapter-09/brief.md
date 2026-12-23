# Chapter Brief — Chapter 9: Anatomy of an AI-IDSS

## Identity

- **Chapter:** 9 (Part IV — Translating Advisory Needs into Solutions (W5H1 & Technical Enablers) | Class: **ENABLER**; migrated from Legacy Ch. 3 per ADR 0004)
- **Purpose:** Give advisors a vendor-agnostic, high-level technical blueprint of AI-IDSS so they can critically evaluate engineering designs and vendor proposals.
- **Reader capability improved:** Read AI-IDSS architecture diagrams, separate retrieval from deterministic math, reasoning, and action, and run a 10-question technical architecture audit.
- **Primary question:** How should data, deterministic scenario engines, RAG, and executive decision interfaces be layered so an AI-IDSS remains auditable and secure?
- **Related questions:** Why must financial math run in deterministic engines rather than LLMs? What architectural guardrails prevent prompt injection and excessive agency in agentic workflows?

## Knowledge

### Canonical concepts
- AI-IDSS Layered Stack (Layer 1: Data & Evidence → Layer 2: Analytic, Deterministic & Reasoning → Layer 3: Advisory, Guardrail & Interface)
- RAG vs. Deterministic Math vs. Reasoning vs. Action Separation
- Scenario & Sensitivity Engine

### Claims
| Claim | Type | Evidence required | Canonical source |
|---|---|---|---|
| RAG systems fail at distinct engineering points (chunking, retrieval misses, incomplete extraction FP7) and require continuous evaluation | Empirical Engineering | Multi-case RAG engineering study | `research/evidence/chapter-03-evidence.md` (E-CH03-01) |
| Hybrid designs offloading numerical calculation to deterministic code outperform pure-LLM arithmetic on complex/large numbers | Empirical / Architectural | Program-aided LLM benchmark (PAL) | `research/evidence/chapter-03-evidence.md` (E-CH03-02) |
| Prompt-only defenses cannot reliably stop indirect prompt injection or excessive agency; controls must live in architecture (least privilege, HITL, untrusted-input isolation) | Security Standard | OWASP Top 10 for LLM Apps v2025 & HKMA ART (2026) | `research/evidence/chapter-03-evidence.md` (E-CH03-03, E-CH03-04); `research/evidence/regulatory-and-standards-landscape.md` (E-REG-07) |

### Mechanism
Processing flows through verifiable stages: (1) governed ingestion & metadata tagging, (2) hybrid structured + semantic retrieval, (3) deterministic quantitative computation & scenario modeling, (4) evidence-grounded narrative synthesis, and (5) guardrail-checked presentation with human-in-the-loop gates for any consequential action.

### Requirements / constraints
- Keep architecture vendor-agnostic—no tutorials tied to one commercial LLM or vector database.

### Alternatives
- *Pure LLM wrapper:* dumping raw PDFs into prompts with no deterministic calculation layer.
- *Monolithic BI platform:* zero capacity for unstructured text or scenario synthesis.

### Trade-offs
- Layered architectures require more upfront engineering discipline, but reduce vendor lock-in, isolate failures, and make audits defensible before Asian financial regulators.

### Failure modes
- *Arithmetic hallucination:* letting LLMs compute financial ratios directly.
- *Context pollution / FP7 incomplete extraction:* mixing outdated drafts with signed docs or dropping critical clauses.
- *Excessive agency:* granting an LLM agent write/execution permissions without least-privilege scoping or HITL gates.

### Counterexamples
- Low-risk, read-only internal classification or public-news tagging can safely use lightweight single-stage pipelines.

### Practical implications
- Provides a 10-question Technical Architecture Audit Checklist for evaluating internal builds or vendor demos.

## Evidence boundary
- **Established:** Separation-of-concerns principles, RAG engineering failure modes (Barnett et al., 2024), deterministic math offloading (Gao et al., 2023), and OWASP LLM v2025 architectural security controls.
- **Not established:** Static rankings of commercial LLM or vector-DB vendors (*Unknown / Dynamic* — evaluate internally via quarterly golden-set benchmarks).

## Cross-references
- **Depends on:** Ch. 1, Ch. 2
- **Used by:** Ch. 10, Ch. 3, Ch. 4, Ch. 5, Ch. 6, Ch. 11, Ch. 7, Ch. 12
- **Related chapters:** Ch. 10 (data governance & ACLs), Ch. 3 (macro-micro signal wiring), Ch. 11 (HITL at the action layer)

## Retrieval metadata
- **Questions:** What does a healthy AI-IDSS architecture look like? How do RAG, deterministic math, and reasoning differ? What is excessive agency in AI agents?
- **Concepts:** Layered Stack, RAG vs Reasoning vs Action, Scenario Engine, Excessive Agency, Indirect Prompt Injection
- **Cases:** Technical audit of a vendor AI-IDSS proposal
- **Red flags:** Black-box demos lacking source traceability, LLMs doing financial math, agents with broad write permissions

## v2.0 Additions (ADR 0003)

- **3-Layer Stack × 6 Advisory Functions Matrix:** Preserves the canonical 3-layer execution stack while explicitly mapping *(A) Strategic Intelligence, (B) Investment Intelligence, (C) Decision Science, (D) Knowledge & Evidence, (E) AI Reasoning & Orchestration,* and *(F) Governance & Human Oversight*.
- **Deterministic Decision-Science Engine (Layer 2):** Adds Tornado/global sensitivity analysis (Borgonovo & Plischke, 2016), VoI Decision-Flip calculation, and banded Bayesian updating inside deterministic Layer 2 code.
- **Hybrid Entity Knowledge Graph (GraphRAG) & Orchestrator Contract:** Introduces scoped entity graphs (Gruber, 1993; Edge et al., 2024) for multi-hop corporate/SPV/guarantor queries alongside a typed JSON state-machine orchestrator and automated citation-verification gate.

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
