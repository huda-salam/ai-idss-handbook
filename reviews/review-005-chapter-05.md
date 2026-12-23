# Review Record 005 — Architecture Expansion (ADR 0002) & Chapter 5 QA

- **Date:** 2026-12-22
- **Scope:**
  - `decisions/0002-core-business-and-macro-micro-expansion.md`
  - `foundation/book-foundation.md`, `foundation/architecture.md`
  - Renumbered briefs `chapters/chapter-08..11/brief.md`, new briefs `chapters/chapter-05..07/brief.md`, and cross-reference updates in `chapters/chapter-01..04`
  - `research/evidence/chapter-05-evidence.md`
  - `chapters/chapter-05/index.md` (v1.0 → v2.0)
- **QA Modes Executed:** Mode A (Structural), Mode B (Conceptual / Mechanism), Mode C (Evidence), Mode D (Terminology & Cross-Chapter Consistency), Mode E (Red-Team / Adversarial), Mode F (Retrieval & Navigation)
- **Final Gate Status:** **PASS (v2.0)**

---

## 1. Loop 1 — Architecture Refactor & Cross-Reference Audit

| Check | Result | Findings & Resolution |
|---|---|---|
| **Canonical Ownership Integrity** | Pass | Domains **D7 (Macro-Micro Economics)** and **D8 (Investment Value Chain)** integrated into `book-foundation.md` and `architecture.md` with zero ownership collisions against Ch. 1–4. |
| **Renumbering Consistency** | Pass | All downstream references in `chapters/chapter-01..04` (`index.md` and `brief.md`) migrated cleanly (`Ch. 5→8`, `Ch. 6→9`, `Ch. 7→10`, `Ch. 8→11`), and Ch. 4 Learning Path routes directly to `/chapters/chapter-05/`. |
| **Evidence Discipline** | Pass | All Chapter 5 primary sources (`E-CH05-01` IMF KLR 1998, `E-CH05-02` Damodaran CRP/$\lambda$, `E-CH05-03` Porter 2008) verified with verbatim URLs and explicit evidence boundaries. |

---

## 2. Loop 2 — Red-Team Defects Caught & Fixed in Chapter 5 (v1.0 → v2.0)

| # | Severity | Red-Team Defect Identified in v1.0 | Remediation Applied in v2.0 |
|---|---|---|---|
| 1 | **High** | §4.3 warned against currency-mismatched DCF models without specifying the exact mathematical consistency check an advisor uses. | Added explicit **USD Basis vs. Local-Currency Basis** rules, including the Fisher inflation-differential formula and warning against double-counting sovereign default risk in both $R_f$ and $\text{CRP}$. |
| 2 | **High** | §3 mentioned Asia's diverse FX regimes (floating, managed-float, pegged) without explaining how KLR leading-indicator weights change across regimes. | Added **§3.3 Asian Exchange-Rate Regime Nuance**, contrasting reserve-burn / M2-to-reserves / interbank-rate signals under pegged/managed regimes against immediate spot-FX transmission under floating regimes. |
| 3 | **Medium** | §6 Transmission Matrix did not explicitly re-anchor private CFO telemetry to Ch. 4 ACL/MNPI isolation or link the regulatory row to `regulatory-and-standards-landscape.md`. | Added explicit Ch. 4 ACL/MNPI constraint on CFO telemetry and direct link to `/research/regulatory-and-standards-landscape`. |
| 4 | **Low** | §7 Composite Illustrative Scenario table contained synthetic margin figures (`+180 bps`) without inline `(Illustrative)` qualifier inside the table cells. | Added explicit `(Illustrative)` labels inside the scenario table so synthetic examples cannot be mistaken for empirical benchmarks. |

---

## 3. Loop 3 — Automated Verification
- **Internal Markdown Link Audit:** Passed (verified across all authored `docs/` files after sync).
- **Language Policy Audit:** Passed (strict English-only enforcement; 0 Indonesian prose leaks).
- **Outcome:** Chapter 5 promoted to **v2.0 (QA Pass)** and cleared for VitePress packaging.
