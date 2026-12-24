# Task 30 — Controlled Pilot Preparation & Field-Test Design Verification

- **Date:** 2026-12-24
- **Branch:** `main`
- **Primary Deliverable:** [`pilot/controlled-pilot-guide.md`](../pilot/controlled-pilot-guide.md) (mirrored byte-for-byte to [`docs/pilot/controlled-pilot-guide.md`](../docs/pilot/controlled-pilot-guide.md))
- **Status:** **PASS — READY FOR CONTROLLED PILOT** *(Canonical Ch. 12 Days 1–60 / 61–90 Timeline Reconciled)*

---

## 1. Deliverables & Scope Check

| Deliverable / Requirement | Status | Notes |
|---|---|---|
| **1. Pilot objectives & scope** | PASS | Bounded to one **Gate Tier 2** workflow executing **Days 1–60 of Chapter 12's 90-day roadmap**; prohibits Gate Tier 3 live capital binding, live Gate 5 execution, autonomous investment decisions, and LLM arithmetic. |
| **2. Gate Tier 2 use-case selection criteria** | PASS | 6-criterion mandatory vs. optional rubric, 2 neutral candidate archetypes (`SB-EWI-001` / `SB-DD-002`), cycle-realism rule (3–5 cycles for weekly/event-driven workflows; legally cleared replay pairing or Day-60 `REVISE` → Days 61–90 bounded calibration for slower-cadence workflows without postponing Day-60 Gate 2), and 1 compact `[ILLUSTRATIVE ONLY]` public-data synthetic example with explicit Legal/Compliance (`A`, Gate 1) written clearance. |
| **3. Roles & responsibilities (6 roles + AI boundary)** | PASS | Investment Director, Strategy Advisor, Deal/Portfolio Lead, Independent Risk, Legal/Compliance, IT/External Vendor, and AI-IDSS System aligned verbatim with Ch. 8 & Ch. 11: AI is strictly **never `R` or `A`**; IT/external vendors may hold **`R` for technical delivery/controls** (`Requirement Tier 3` / Gate 1), **never `A`** for governance or investment decisions. |
| **4. Data, evidence, access & confidentiality prerequisites** | PASS | Separates **Mandatory Prerequisites** (W5H1 Brief, `OD-01`–`OD-07`, 4-tier regulatory check, deterministic anchor, Days 1–30 baseline, least-privilege ACLs) vs. **Optional Enhancements** (Wave 2). Defaults to `Data Tier 1` (Public) / synthetic packs with explicit Legal/Compliance Gate 1 sign-off. |
| **5. 60-day pilot plan (canonical Ch. 12 timeline)** | PASS | Uses Chapter 12 as the single canonical timeline: **Days 1–30** (Ch. 12 Phase 1: baseline, readiness, W5H1 & Gate 1) + **Days 31–60** (Ch. 12 Phase 2: Stage A Replay & Premortem Days 31–38, Stage B Non-Binding Shadow Mode Days 39–55, Independent Audit, AT-08 & mandatory Day-60 Gate 2 Verdict Days 56–60) → **Days 61–90** explicitly bifurcated between **Ch. 12 Phase 3 Operationalization** (after `GO`/`SCALE`) vs. **Single Bounded `REVISE` Calibration** (not Phase 3; hard Day-90 binary Go/Kill). |
| **6. Baseline metrics & acceptance criteria** | PASS | 7 mandatory pass/fail acceptance gates with explicit operational definitions aligned to **Ch. 12 §3 Balanced Scorecard**, anchored to the **Days 1–30 pre-deployment baseline**, plus optional stretch metrics. |
| **7. Human review, escalation, override & audit procedures** | PASS | 4-step anti-rubber-stamp review separating **non-binding pilot evaluation** from **live Gate 5 investment authority**, 2-hour incident escalation, out-of-band escalation for genuine live risks, 4-step Override Protocol, scoped **Brier forecast applicability** (forward-looking cycles logged; `N/A` for pure extraction cycles; Day-60 scoring restricted to events resolving within Days 31–60), and post-pilot NDA purge (`OD-07`). |
| **8. Day-60 Go / Scale / Revise / Kill decision** | PASS | Explicit 4-way binding **Gate 2** matrix owned by Investment Director (`A`, Gate 2); caps `Revise` at one 30-day iteration (Days 61–90) to prevent pilot purgatory. |
| **9. Lessons-learned & feedback capture** | PASS | 1-page structured log template feeding directly into Chapter 12's Living Playbook Maintenance Cycle. |
| **VitePress Navigation Update** | PASS | `Controlled Pilot Guide` entry in `More` nav dropdown and `/pilot/` sidebar in [`docs/.vitepress/config.mts`](../docs/.vitepress/config.mts). |

---

## 2. Timeline & Precision Corrections Applied

1. **Canonical Chapter 12 Timeline (`Header`, `§2`, `§4`, `§5`, `§6`, `§7.3`, `§8`, `§9`):** Eliminated the extra 60-day post-baseline clock. The 60-day controlled pilot plan now strictly comprises **Days 1–30 (preparation, 30-day baseline, W5H1 & Gate 1)** plus **Days 31–60 (Stage A Replay, Stage B Shadow Mode, Independent Risk Audit, AT-08 & Day-60 Gate 2 Decision)**, feeding directly into **Days 61–90 (Chapter 12 Phase 3 Operationalization)** on a `Go` or `Scale` verdict.
2. **Mandatory Day-60 Gate 2 & Explicit `REVISE` vs. Phase 3 Bifurcation (`Header`, `§2.1`, `§2.2`, `§3`, `§5`, `§7.3`, `§8`):** Removed all pre-Gate-2 cadence extensions so Chapter 12's **Day-60 Gate 2 decision is strictly mandatory**. Slower-cadence workflows with insufficient live cycles by Day 60 either supplement with legally cleared replay evidence or receive a formal Day-60 **`REVISE`** verdict entering Chapter 12's single bounded **Days 61–90 calibration iteration** (explicitly distinguished from **Chapter 12 Phase 3 operationalization**, which follows only `GO`/`SCALE`).
3. **Neutral Archetype Wording (`§2.2`):** Replaced *"two proven Gate Tier 2 patterns"* with neutral *"two candidate Gate Tier 2 archetypes"* (no unsupported empirical deployment claim).
4. **Prior Precision Fixes Preserved:** RACI boundary (AI never `R`/`A`; IT/vendor may be `R` for technical delivery, never `A`), explicit Legal/Compliance Gate 1 approval (no assumed 3-day clearance), strict Gate 5 vs. non-binding pilot evaluation / Gate 2 Day-60 separation, Ch. 12 §3 baseline metric definitions, and scoped Brier forecast applicability.

---

## 3. Constraint Compliance

- **Zero Competing Roadmaps or Frameworks:** Single canonical timeline anchored directly to Chapter 12 (Days 1–30 / 31–60 / 61–90); reuses ADR-0004, 3-Layer Stack, W5H1, Gate-Separated RACI, `OD-01`–`OD-07`, and `AT-01`–`AT-08`.
- **No Unrelated Canonical Changes:** Zero modifications to `chapters/chapter-01..12/`, `decisions/0004-*`, `playbook/`, `research/evidence/`, or `templates/`.

---

## 4. QA Verification Results

| Check | Result | Output Summary |
|---|---|---|
| **Canonical ↔ `docs/` Mirror Parity (SHA-256)** | **PASS** | `53 / 53` mirrored files identical (`0` diffs), including `pilot/controlled-pilot-guide.md` ↔ `docs/pilot/controlled-pilot-guide.md`. |
| **Internal Link Validation** | **PASS** | `32` files checked (`pilot/`, `chapters/`, `playbook/`, `templates/w5h1-solution-brief.md`), `0` broken links. |
| **VitePress Production Build (`npm run docs:build`)** | **PASS** | `vitepress v1.6.4` built cleanly in `7.63s`, `0` errors, `0` dead links. |

---

## 5. Residual Items

- **None for Task 30.** The pre-existing Task 28 `F-01` item (direct official JDIH gazette PDF verification for Indonesia `PP No. 33/2026`, kept honestly as `secondary-reported`) remains unchanged outside Task 30's scope.
