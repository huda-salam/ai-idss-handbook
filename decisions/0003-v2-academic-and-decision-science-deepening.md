# Decision Record 0003 — v2.0 Academic & Decision-Science Deepening (11 Chapters Preserved)

- **Date:** 2026-12-23
- **Status:** Accepted (author approval of all `Critical` and `High` recommendations from the Phase 1–4 audit)
- **Scope:** Book Foundation, Knowledge Architecture, Chapter Briefs 1–10, Chapters 1–10, Evidence Logs 1–11 + Regulatory Landscape, Executive Pocket Playbook
- **Supersedes:** Nothing. Extends [Decision Record 0002](/decisions/0002-core-business-and-macro-micro-expansion) without changing chapter numbering or URLs.

## 1. Context & Problem

The Phase 1–4 audit (`reviews/intellectual-foundation-audit.md`, `reviews/academic-discipline-integration.md`, `reviews/advisory-workflow-gap-analysis.md`, `reviews/architecture-strengthening-proposal.md`, `reviews/evidence-and-reference-audit.md`, `reviews/recommended-handbook-structure.md`) found that the v1.1 handbook:

1. Enforced strong claim typing but stopped at verbal probability language—no **Value of Information (VoI)**, no **Bayesian updating**, no **calibration scoring**, and no explicit **risk vs. deep uncertainty** boundary (`0` occurrences across the corpus).
2. Started the Decision Lifecycle at *Signal Ingestion*, skipping **strategic framing, objectives, and constraints**, and demanded alternatives without a method to **generate** or **compare** them.
3. Lacked high-leverage lenses from **systems thinking**, **game theory** (auctions, bargaining), **real options**, **agency/adverse selection**, **reference class forecasting**, **decision noise**, and **knowledge engineering** (provenance graphs, entity ontologies).
4. Contained bibliographic defects: wrong-paper URLs, a commercial blog as a primary credit source, unofficial mirrors for Altman and SR 11-7, summary sites in primary registries, inconsistent evidence IDs, and stale pre-ADR-0002 chapter pointers.

## 2. Decision

Adopt **Option A** from `reviews/recommended-handbook-structure.md`: **preserve the 11-chapter / 5-part architecture and all URLs**, and deepen chapters in place.

| Element | Decision |
|---|---|
| **Structure** | 11 chapters / 5 parts unchanged. Part I renamed *Mandate, Framing & Reasoning Discipline*; Ch. 2 renamed *Epistemic Discipline, Probabilistic Reasoning & Evidence Boundaries*. URLs unchanged. |
| **Architecture** | Keep the canonical **3-Layer Stack** (Ch. 3). Map six advisory functions onto it and add internal modules: Decision-Science Engine, Orchestrator Contract & Citation Verifier, Hybrid Entity Knowledge Graph (Layer 1–2), PROV-DM provenance (Layer 1). |
| **New canonical concepts** | Registered with single owners in `foundation/architecture.md` (§2). |
| **Playbook** | Add **Pocket Card 4: Strategic Framing, VoI & Bayesian Calibration**; add one VoI line to Pocket Card 2. |
| **Evidence hygiene** | Repair `REF-01` to `REF-07`; standardize IDs to zero-padded `E-CH01-01` … `E-CH11-04`; add verified references only. |
| **Deferred (Medium/Low)** | Ch. 11 calibration KPI rows, blind-first-pass UI specification as a separate Layer 3 component, and override-outcome telemetry beyond the Ch. 9 Decision Record fields. |

## 3. Rationale

- **Concepts sit where the Investment Director uses them.** VoI sits next to `Unknown` (Ch. 2); the winner's curse and real options sit inside underwriting (Ch. 6); the strategy table sits inside the decision memo (Ch. 8).
- **No URL or numbering churn** after the large ADR 0002 expansion.
- **No false precision.** Every quantitative addition (Bayesian updates, EVPI, Brier scores, CVaR) is paired with a banding rule, a deterministic-computation rule (Layer 2), and an explicit applicability boundary (Knightian uncertainty, small samples, illiquidity).

## 4. Guardrails

1. **Identity preserved:** the primary user remains the Investment Director, supported by the Strategy & Intelligence Advisor. No repositioning into a generic AI, enterprise-architecture, or LLM-engineering text.
2. **Utility filter:** each added framework must produce an advisor check, an IC question, or a Layer 2/3 specification.
3. **Evergreen lens:** all numeric illustrations are labeled `[ILLUSTRATIVE ONLY]`.
4. **Zero fabricated citations:** unverifiable details carry `[Verification Required]`.

## 5. Consequences

- `foundation/book-foundation.md`, `foundation/architecture.md`, `foundation/book-intake.md` updated.
- Chapter briefs 1–10 receive a *v2.0 Additions (ADR 0003)* section.
- Chapters 1–10 promoted to chapter version v3.0; Chapter 11 remains v2.0 (evidence hygiene only).
- QA recorded in `reviews/review-012-v2-academic-deepening.md`; release recorded in `releases/release-v2.0.md`.
