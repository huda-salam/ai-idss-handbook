# Release Record — v1.0 (Complete Handbook)

## Release

- **Book OS / book version:** AI-IDSS Handbook v1.0 (Asia & International Edition, built on Book OS)
- **Date:** 2026-12-22
- **Status:** Complete & QA-Passed (All 11 Chapters across 5 Parts)

## Changes

- **Foundation & Architecture:** Locked English-only authoring policy, Asia Regional + International regulatory scope (10 regimes), and expanded 11-chapter / 5-part architecture integrating core investment mechanics and evergreen macro-micro economics (`ADR 0001`, `ADR 0002`).
- **Part I — Mandate & Reasoning Discipline (Ch. 1–2):** Established the Special Assistant / Executive Advisor mandate, epistemic bridge, decision-making tiers, and strict separation of Fact, Assumption, Evidence, Inference, Interpretation, Judgment, Recommendation, and Unknown.
- **Part II — Technical Architecture & Data (Ch. 3–4):** Mapped the layered AI-IDSS architecture (Data/Evidence, Analytic/Reasoning, Advisory/HITL Gate), RAG/provenance controls, data classification, RBAC, and cross-border Asian data-governance boundaries.
- **Part III — Core Business: Macro-Micro Economics & Investment Mechanics in Asia (Ch. 5–7):** Built evergreen macro-micro signal transmission (IMF KLR, Damodaran CRP/$\lambda$, Porter Five Forces), pre-investment deal underwriting & LP/GP alignment (ILPA Principles 3.0, Damodaran reinvestment/terminal value, DSCR), and post-investment portfolio monitoring, restructuring, and exit mechanics (Kaplan & Strömberg, Altman EM Z''-Score, Longin & Solnik).
- **Part IV — Executive Operations & Governance (Ch. 8–9):** Delivered Decision Quality memos, cry-wolf-resistant Early Warning Systems (Breznitz, Bliss-Gilson-Deaton), Human-in-the-Loop automation levels (Parasuraman-Sheridan-Wickens, Ben Green), SR 11-7 / MAS FEAT / OJK accountability RACI, and Decision Records.
- **Part V — Risk Resilience & Execution (Ch. 10–11):** Completed cognitive-bias & concept-drift red-teaming (Tversky & Kahneman, Gary Klein premortems, Gama et al., Hamilton regime switching), plus the 90-Day Advisor Execution Roadmap, Goodhart-resistant Balanced Outcome KPIs (Watkins, Goodhart/Strathern/Thomas & Uminsky, Kaplan & Norton), and Living Playbook Maintenance Cycle (ISO/IEC 42001 PDCA, NIST AI RMF).
- **Evidence & QA Corpus:** Completed 11 chapter evidence reviews (`research/evidence/chapter-01-evidence.md` through `chapter-11-evidence.md`), 1 regulatory landscape (`regulatory-and-standards-landscape.md`), and 11 QA review records (`reviews/review-001-*.md` through `review-011-*.md`).

## Quality gates completed

- [x] Structural
- [x] Conceptual
- [x] Evidence
- [x] Terminology
- [x] Cross-Chapter
- [x] Red-Team
- [x] Retrieval
- [x] Editorial

## Known limitations

- **Static Site Build:** Automated Python audits verified 0 broken internal links, 0 Indonesian prose leaks, and 0 unresolved `*TBD*` placeholders across all synced `docs/` files and `docs/.vitepress/config.mts`, but `npm run docs:build` was not executed in the sandbox environment. Run `npm install && npm run docs:build` locally or in CI before publishing to GitHub Pages.
- **Organization-Specific Unknowns:** Universal implementation costs, exact pilot durations, and realized multi-year IRR attribution remain marked `Unknown` by design; each advisory office must calibrate targets against its own Days 1–30 pre-deployment baseline (Ch. 11).

## Compatibility / migration notes

- **ADR 0002 Renumbering:** Chapters 5–8 from the initial bootstrap outline were expanded into Chapters 5–11 to accommodate Part III (Macro-Micro Economics & Investment Mechanics). All internal cross-references, briefs, evidence logs, and VitePress sidebar links reflect the final 11-chapter numbering.

## Maintenance follow-up

- Trigger event-driven updates per Chapter 11 §4 whenever (1) foundation models or scoring engines drift, (2) a major Asian macro/sector regime shift occurs, (3) OJK, MAS, HKMA, FSA/METI, Korea, China, or EU AI rules change, or (4) a quarterly Decision Record post-mortem surfaces a new failure mode.
