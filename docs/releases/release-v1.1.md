# Release Record — v1.1 (Executive Pocket Playbook Expansion)

## Release

- **Book OS / book version:** AI-IDSS Handbook v1.1 (Executive Pocket Playbook Expansion, built on Book OS)
- **Date:** 2026-12-23
- **Status:** Complete & Build-Verified (v1.0 11-Chapter Handbook + v1.1 Executive Pocket Playbook Companion)

## Changes

### 1. New Canonical & Mirrored Playbook Files (`playbook/` & `docs/playbook/`)
- **`playbook/index.md` & `docs/playbook/index.md`:** Created the **Executive Pocket Playbook (v1.1)** landing page for the Special Assistant to the Regional Director / AI-IDSS Strategy & Intelligence Advisor, including the 2–4 minute Quick-Routing Table and the 4 Non-Negotiable Ground Rules (*Zero LLM Arithmetic*, *Fluency ≠ Evidence*, *Always Pair Likelihood & Confidence*, and *Always Name the Kill Trigger*).
- **`playbook/ic-question-bank.md` & `docs/playbook/ic-question-bank.md`:** Added **Pocket Card 1: IC & Due Diligence Question Bank** with 15 non-technical, high-signal challenge questions across 5 sections (Country Macro & FX Exposure, Sector Micro & Pricing Power, Pre-Investment Underwriting & LP/GP Terms, Post-Investment Credit & Exit, and AI-IDSS Governance & Premortem), formatted with `# | Sharp Question to Ask | What It Tests | Red-Flag Non-Answer`.
- **`playbook/one-page-executive-brief.md` & `docs/playbook/one-page-executive-brief.md`:** Added **Pocket Card 2: 1-Page Executive Brief Template** enforcing the 300–450 word ceiling, ICD-203 Likelihood/Confidence pairing, epistemic tagging, and a complete `[ILLUSTRATIVE ONLY]` composite example (**Indonesia Cold-Chain Expansion — Tranche 1**, `DR-DRY-001`).
- **`playbook/anti-hallucination-prompt-cheatsheet.md` & `docs/playbook/anti-hallucination-prompt-cheatsheet.md`:** Added **Pocket Card 3: Anti-Hallucination Prompting Cheatsheet** with a mandatory Asian & international data-safety gate (*UU PDP*, OJK *Tata Kelola Kecerdasan Artifisial Perbankan Indonesia*, PDPA, MAS FEAT, HKMA) and 6 copy-paste operational prompts (15-Minute Company Triage, Citation & Confabulation Audit, Macro-Micro Transmission Scan, Contract / Covenant Version Check, 5-Minute Devil's Advocate / Premortem, and Executive Brief Compression).
- **`releases/release-v1.1.md` & `docs/releases/release-v1.1.md`:** Recorded this v1.1 release log across both canonical and published paths.

### 2. VitePress Navigation & Homepage Updates
- **`docs/.vitepress/config.mts`:** Added `Pocket Playbook` immediately after `Chapters` in the top navigation bar, updated the release nav entry to `Release v1.1` (`/releases/release-v1.1`), added the `'/playbook/'` sidebar group (Overview, Question Bank, 1-Page Executive Brief, Anti-Hallucination Prompts), and placed `Release v1.1 — Executive Pocket Playbook` at the top of the `'/releases/'` sidebar group.
- **`docs/index.md`:** Updated the secondary hero action button to `Open Pocket Playbook (v1.1)` (`/playbook/`) and added a `**v1.1 Companion**` row to the homepage status table linking to `/playbook/` and `/releases/release-v1.1`.

### 3. Build Verification & GitHub Pages Readiness Audit
- Verified `docs/.vitepress/theme/index.ts` formatting (clean newline before `import './styles/sky.css'`, no escaped `\n` literal).
- Verified `workflow/repository-contribution-guide.md` and `docs/workflow/repository-contribution-guide.md` contain zero escaped backticks.
- Audited all `docs/**/*.md` files outside code fences for Vue double-brace template interpolation conflicts, unclosed HTML-like tags, and broken internal `/...` links; resolved 10 adjacent LaTeX closing-brace conflicts across Chapters 5–7 and Chapters 5–6 evidence reviews (both canonical and `docs/` mirrors).
- Verified `.gitignore` excludes dependencies, VitePress cache/dist, build outputs, logs, and editor junk while keeping `docs/.vitepress/config.mts`, `docs/.vitepress/theme/`, and `package-lock.json` tracked for deterministic GitHub Actions (`npm ci && npm run docs:build`) deployment.
- Executed `npm run docs:build` and confirmed a clean exit with zero errors.

## Quality gates completed

- [x] Structural
- [x] Conceptual
- [x] Evidence
- [x] Terminology
- [x] Cross-Chapter
- [x] Red-Team
- [x] Retrieval
- [x] Editorial (English-only policy verified; official Indonesian statute/document titles preserved as permitted)

## Known limitations

- **Illustrative Composite Figures (`[ILLUSTRATIVE ONLY]`):** All numerical values in Pocket Card 2's **Indonesia Cold-Chain Expansion (Tranche 1)** example (`DR-DRY-001`—including stressed DSCR `0.94x` / `1.28x`, `+15% FX / +200 bps` shock, `-110 bps` spread trade-off, `1.15x` DSCR trigger, and `8%` tenant churn trigger) are synthetic `[ILLUSTRATIVE ONLY]` figures created solely to demonstrate executive brief discipline. They are never live market quotes, sovereign curves, or transaction terms.
- **Local Institutional Calibration:** Firm-specific materiality thresholds (`Tier 1` / `Tier 2` / `Tier 3` monetary cut-offs), approved enterprise LLM endpoints, and binding local legal covenants remain `Unknown` until calibrated against each organization's Delegated Authority Matrix and legal counsel (Ch. 4, Ch. 9, Ch. 11).

## Compatibility / migration notes

- **Additive Companion Release:** Release v1.1 is strictly additive and preserves all v1.0 chapter URLs (`/chapters/chapter-01/` through `/chapters/chapter-11/`), decision records, research reviews, and `Release v1.0` documentation without breaking existing links.

## Maintenance follow-up

- Keep `playbook/` and `docs/playbook/` strictly synchronized whenever prompts, question banks, or brief templates evolve following quarterly Decision Record post-mortems (Ch. 9, Ch. 11) or updates to Asian supervisory AI guidance (OJK, MAS, HKMA, PDPA, *UU PDP*).
