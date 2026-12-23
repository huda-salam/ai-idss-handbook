# Decision Record 0002 — Core Business & Macro-Micro Expansion (11 Chapters / 5 Parts)

- **Date:** 2026-12-22
- **Status:** Accepted
- **Scope:** Book Foundation, Knowledge Architecture, Chapter Numbering (Ch. 5–11), Navigation

## 1. Context & Problem

During review after completing Parts I and II (Chapters 1–4), the author identified a structural omission in the original 8-chapter / 4-part layout (`decisions/0001-bootstrap-decisions.md`):
- While the handbook covered the advisor mandate, epistemic discipline, AI-IDSS technical stack, and data governance, it moved straight from technical architecture (Ch. 4) to executive operations (old Ch. 5–6) without explaining the **core business mechanics of regional investment and capital deployment**.
- Specifically, an AI-IDSS Strategy & Intelligence Advisor must understand both:
  1. **Country macroeconomics and sector microeconomics**—how sovereign spreads, FX regimes, monetary policy, and industry pricing power translate directly into AI-IDSS data feeds, valuation parameters, and early warning signals.
  2. **The full investment value chain**—pre-investment deal sourcing, screening, and underwriting/valuation, as well as post-investment portfolio monitoring, value creation, covenant restructuring, and exit execution.

## 2. Decision

Expand the handbook from **8 chapters / 4 parts** to **11 chapters / 5 parts** by inserting a new **Part III — Core Business: Macro-Micro Economics & Investment Mechanics in Asia** directly after Part II (Technical Architecture & Data):

| Part | Chapters | Status / Mapping |
|---|---|---|
| **Part I — Mandate & Reasoning Discipline** | Ch. 1, Ch. 2 | Unchanged (v2.0 Complete) |
| **Part II — Technical Architecture & Data** | Ch. 3, Ch. 4 | Unchanged (v2.0 Complete) |
| **Part III — Core Business: Macro-Micro Economics & Investment Mechanics in Asia** | **Ch. 5 (NEW):** Country Macroeconomics, Sector Microeconomics & AI-IDSS Signal Transmission<br>**Ch. 6 (NEW):** Investment Economics, Deal Sourcing & Underwriting (Pre-Investment)<br>**Ch. 7 (NEW):** Portfolio Management, Value Creation, Restructuring & Exit (Post-Investment) | New core business domains (D7 & D8) |
| **Part IV — Executive Operations & Governance** | **Ch. 8 (formerly Ch. 5):** Decision Memos & Early Warning Systems<br>**Ch. 9 (formerly Ch. 6):** Human-in-the-Loop & Decision Accountability | Renumbered from Ch. 5–6 |
| **Part V — Risk Resilience & Execution** | **Ch. 10 (formerly Ch. 7):** Red-Teaming, Failure Modes & Cognitive Bias<br>**Ch. 11 (formerly Ch. 8):** The 90-Day Roadmap, Evaluation & Maintenance | Renumbered from Ch. 7–8 |

## 3. Rationale

- **Prevents "technically sound, commercially blind" advisory:** An advisor who masters RAG, data lineage, and epistemic tagging without mastering WACC, sovereign risk premiums, unit economics, deal funnels, and covenant mechanics cannot challenge flawed investment theses.
- **Logical causal progression:** Part I defines *how to reason*; Part II defines *how the AI-IDSS stack works*; Part III defines *what business and economic reality the stack models*; Part IV defines *how outputs are packaged and governed*; Part V defines *how the system is stress-tested and deployed*.
- **Zero disruption to completed Chapters 1–4:** Only downstream cross-references in Ch. 1–4 require renumbering (`Ch. 5→8`, `Ch. 6→9`, `Ch. 7→10`, `Ch. 8→11`), while Ch. 4's learning path flows directly into the new Ch. 5.

## 4. Consequences & Required Updates

1. Add Knowledge Domains **D7 (Macro-Micro Economics & Signal Transmission)** and **D8 (Investment Value Chain: Pre- & Post-Investment)** plus Core Questions **Q4–Q5** (renumbering former Q4–Q5 to **Q6–Q7**) in `foundation/book-foundation.md`.
2. Update Canonical Ownership Map and Retrieval Entry Points in `foundation/architecture.md`.
3. Migrate existing briefs `chapter-05..08/brief.md` → `chapter-08..11/brief.md` and author new briefs for `chapter-05`, `chapter-06`, and `chapter-07`.
4. Update all downstream chapter cross-references in `chapters/chapter-01..04`, `docs/index.md`, and `docs/.vitepress/config.mts`.
