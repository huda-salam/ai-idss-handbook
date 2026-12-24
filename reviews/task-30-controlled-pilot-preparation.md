# Task 30 — Controlled Pilot Preparation & Field-Test Design Verification

- **Date:** 2026-12-24
- **Branch:** `main`
- **Primary Deliverable:** [`pilot/controlled-pilot-guide.md`](../pilot/controlled-pilot-guide.md) (mirrored byte-for-byte to [`docs/pilot/controlled-pilot-guide.md`](../docs/pilot/controlled-pilot-guide.md))
- **Status:** **PASS — READY FOR CONTROLLED PILOT** *(Updated following Task 30 Precision Review)*

---

## 1. Deliverables & Scope Check

| Deliverable / Requirement | Status | Notes |
|---|---|---|
| **1. Pilot objectives & scope** | PASS | Bounded to one **Gate Tier 2** workflow executed after Chapter 12 Phase 1 readiness; prohibits Gate Tier 3 live capital binding, live Gate 5 execution, autonomous investment decisions, and LLM arithmetic. |
| **2. Gate Tier 2 use-case selection criteria** | PASS | 6-criterion mandatory vs. optional rubric, 2 handbook-aligned archetypes (`SB-EWI-001` / `SB-DD-002`), and 1 compact `[ILLUSTRATIVE ONLY]` public-data synthetic example with explicit Legal/Compliance (`A`, Gate 1) written clearance (no assumed turnaround time). |
| **3. Roles & responsibilities (6 roles + AI boundary)** | PASS | Investment Director, Strategy Advisor, Deal/Portfolio Lead, Independent Risk, Legal/Compliance, IT/External Vendor, and AI-IDSS System aligned verbatim with Ch. 8 & Ch. 11: AI is strictly **never `R` or `A`**; IT/external vendors may hold **`R` for technical delivery/controls** (`Requirement Tier 3` / Gate 1), **never `A`** for governance or investment decisions. |
| **4. Data, evidence, access & confidentiality prerequisites** | PASS | Separates **Mandatory Prerequisites** (W5H1 Brief, `OD-01`–`OD-07`, 4-tier regulatory check, deterministic anchor, 30-day baseline, least-privilege ACLs) vs. **Optional Enhancements** (Wave 2). Defaults to `Data Tier 1` (Public) / synthetic packs with explicit Legal/Compliance Gate 1 sign-off. |
| **5. 60-day pilot execution plan (reconciled with Ch. 12)** | PASS | Anchored cleanly inside **Chapter 12's 90-day roadmap**: Ch. 12 Phase 1 (30-day pre-deployment baseline + Gate 1 readiness) completes *before* Pilot Day 1 → Stage A Replay & Premortem (Days 1–15) → Stage B Non-Binding Shadow Mode (Days 16–50, 3–5 cycles) → Independent Audit & Day-60 Gate 2 Verdict (Days 51–60) → Ch. 12 Phase 3 if Go/Scale. |
| **6. Baseline metrics & acceptance criteria** | PASS | 7 mandatory pass/fail acceptance gates with explicit operational definitions aligned to **Ch. 12 §3 Balanced Scorecard**, anchored to the **30-day pre-deployment baseline**, plus optional stretch metrics. |
| **7. Human review, escalation, override & audit procedures** | PASS | 4-step anti-rubber-stamp review separating **non-binding pilot evaluation** from **live Gate 5 investment authority**, 2-hour incident escalation, out-of-band escalation for genuine live risks, 4-step Override Protocol, scoped **Brier forecast applicability** (forward-looking cycles logged; `N/A` for pure extraction cycles; Day-60 scoring restricted to events resolving within the 60-day window), and post-pilot NDA purge (`OD-07`). |
| **8. Day-60 Go / Scale / Revise / Kill decision** | PASS | Explicit 4-way binding **Gate 2** matrix owned by Investment Director (`A`, Gate 2); caps `Revise` at one 30-day iteration to prevent pilot purgatory. |
| **9. Lessons-learned & feedback capture** | PASS | 1-page structured log template feeding directly into Chapter 12's Living Playbook Maintenance Cycle. |
| **VitePress Navigation Update** | PASS | `Controlled Pilot Guide` entry in `More` nav dropdown and `/pilot/` sidebar in [`docs/.vitepress/config.mts`](../docs/.vitepress/config.mts). |

---

## 2. Task 30 Precision Corrections Applied

1. **RACI Distinction (`§3`):** Removed the overbroad *"or external vendor is never R or A"* phrasing. Clarified that the **AI-IDSS system is never `R` or `A`**, while **IT / External Vendors may be `R` strictly for technical delivery and technical security controls** (`Requirement Tier 3` / Gate 1) and **never `A`** for any governance, legal, risk, or investment decision—matching Ch. 8 and Ch. 11.
2. **Timeline Reconciliation (`Header`, `§4`, `§5`, `§6`):** Removed the parallel 15-day baseline clock. Anchored the 60-day controlled pilot cleanly inside **Chapter 12's 90-day roadmap** so that **Chapter 12 Phase 1 (including the mandatory 30-day pre-deployment baseline)** completes before Pilot Day 1, and a Day-60 `Go`/`Scale` verdict feeds directly into Chapter 12 Phase 3.
3. **Explicit Legal Clearance (`§2.2`, `§3`, `§4.1`):** Removed the assumed *"in 3 days"* public-data clearance in the synthetic example. Made explicit written Legal/Compliance (`A`, Gate 1) approval mandatory before launch even for `Data Tier 1` (Public) or synthetic datasets.
4. **Gate 5 vs. Gate 2 Separation (`§1.2`, `§3`, `§7.1`, `§7.2`, `§8`):** Strictly separated **non-binding pilot evaluation** (`AT-08` usefulness review and simulated shadow feedback) from actual **live Gate 5** investment/intervention authority. Confirmed the Day-60 Go / Scale / Revise / Kill verdict is strictly a **Gate 2** decision owned by the Investment Director (`A`, Gate 2).
5. **Brier Forecast Applicability & Baseline Metric Definitions (`§6.1`, `§7.3`):** Added explicit Ch. 12 §3 operational definitions for all 7 mandatory gates anchored to the 30-day pre-deployment baseline, and bounded Brier scoring so pure extraction cycles log `N/A` while multi-quarter forecasts are logged for long-horizon tracking rather than expected to resolve by Day 60.

---

## 3. Constraint Compliance

- **Zero Competing Frameworks or Roadmaps:** Reuses ADR-0004, 3-Layer Stack, W5H1, Gate-Separated RACI, `OD-01`–`OD-07`, `AT-01`–`AT-08`, and Chapter 12's 90-day roadmap.
- **No Unrelated Canonical Changes:** Zero modifications to `chapters/chapter-01..12/`, `decisions/0004-*`, `playbook/`, `research/evidence/`, or `templates/`.

---

## 4. QA Verification Results

| Check | Result | Output Summary |
|---|---|---|
| **Canonical ↔ `docs/` Mirror Parity (SHA-256)** | **PASS** | `53 / 53` mirrored files identical (`0` diffs), including `pilot/controlled-pilot-guide.md` ↔ `docs/pilot/controlled-pilot-guide.md`. |
| **Internal Link Validation** | **PASS** | `32` files checked (`pilot/`, `chapters/`, `playbook/`, `templates/w5h1-solution-brief.md`), `0` broken links. |
| **VitePress Production Build (`npm run docs:build`)** | **PASS** | `vitepress v1.6.4` built cleanly in `4.77s`, `0` errors, `0` dead links. |

---

## 5. Residual Items

- **None for Task 30.** The pre-existing Task 28 `F-01` item (direct official JDIH gazette PDF verification for Indonesia `PP No. 33/2026`, kept honestly as `secondary-reported`) remains unchanged outside Task 30's scope.
