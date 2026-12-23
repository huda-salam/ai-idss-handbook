# Task 20 — Whole-Book Strategic Coherence & Usability Audit

- **Date:** 2026-12-24
- **Repository:** `huda-salam/ai-idss-handbook` (`main`, audited at commit `f1b522e`)
- **Architecture Audited:** [ADR-0004 Executive-First 12-Chapter / 5-Part Architecture](../decisions/0004-executive-first-12-chapter-architecture.md) + 5-Card Executive Pocket Playbook + 13 Evidence Logs + Supporting Technical Handover Index
- **Audit Mode:** **Read-Only End-to-End Evaluation** *(Zero substantive chapter edits made in Task 20)*
- **Controlled Pilot Readiness Verdict:** **CONDITIONALLY READY FOR CONTROLLED PILOT** *(Do not release to pilot readers until the 2 **Critical** navigation/cross-reference defects—which currently skip Chapter 8 in sequential reading and point 6 Chapter 12 references to wrong chapters—are fixed; High-priority reader-journey, math-simplification, and ENABLER-trimming refinements are strongly recommended before broad rollout.)*

---

## 1. Executive Summary & Whole-Book Telemetry

The **AI-IDSS Handbook** (`36,394` words across 12 canonical chapters, paired with 5 Pocket Playbook field cards, 1 reusable W5H1 template, and 13 primary-source evidence logs) has achieved strong strategic identity alignment under ADR-0004. Its core thesis—*teaching the Investment Director and AI-IDSS Strategy & Intelligence Advisor how to define, evaluate, and govern AI-enabled intelligence without writing software code*—is genuinely differentiated, commercially grounded, and backed by disciplined epistemic standards.

However, reading all 12 chapters end-to-end exposes **three structural friction clusters** inherited from the recent 11→12 migration and v2.0 academic deepening:

1. **Post-Migration Navigation & Cross-Reference Breakage (Critical):** Six chapters retain pre-ADR-0004 `Next in Learning Path` / `Previous Chapter` footer links that send sequential readers in a broken loop (`Ch. 2 → Ch. 9 → Ch. 10 → Ch. 3 → ... → Ch. 6 → Ch. 11 → Ch. 7 → Ch. 12`), **completely skipping Chapter 8 (W5H1)**. In addition, six comma-separated chapter citations in Chapter 12 (e.g., `Ch. 2, 8, 9`, `Ch. 3, 10`) were not remapped in Task 16 and now point to the wrong chapters.
2. **Forward-Dependency & Jargon Drag (High):** Moving Core Business (Ch. 3–5) and Advisory (Ch. 6–7) ahead of Technical Enablers (Ch. 9–10) was the right executive-first decision, but prose inside Ch. 3–7 still assumes the reader already read Ch. 9–10—invoking `Layer 1 / Layer 2 / Layer 3` **96 times** before Layer 1–3 is defined, and opening Ch. 3 with a stale claim that *"Parts I and II established... the 3-layer architecture and data governance."* Meanwhile, Ch. 9–10 retain low-level software plumbing (`BM25`, `CDC/webhooks`, `ReBAC`, `Vec2Text`, `W3C PROV-DM`, typed JSON orchestrators) that belongs in **HANDOVER**.
3. **Quantitative Density & Ch. 12 / RACI Integration Gaps (High):** Chapters 3–6 carry **79 LaTeX math expressions** (out of 86 book-wide), occasionally drifting from executive interpretation into textbook formulas (e.g., exact Altman EMS regression weights, Fisher inflation conversion, Bayes' rule fractions). Finally, Chapter 12 (90-Day Roadmap) predates Chapter 8 and omits the W5H1 Solution Brief from its Days 1–30 commissioning checklist.

### Quantitative Whole-Book Telemetry (Verified on Disk)

| Ch. | Part & Class | Words | Lines | LaTeX Math | Code Blocks | Tech-Term Hits* | Primary Audit Signal |
|---|---|---:|---:|---:|---:|---:|---|
| **Ch. 1** | Part I — CORE | 2,749 | 174 | 0 | 1 | 18 | Strong anchor; minor stale "five-stage" text on L161 |
| **Ch. 2** | Part I — CORE | 3,258 | 209 | 1 | 0 | 7 | Strong epistemic core; broken Next link (→Ch. 9); medical VQA preprint (`E-CH02-05`) |
| **Ch. 3** | Part II — CORE | 4,090 | 234 | **28** | 1 | 23 | Highest math density; stale L21 transition; 28× `Layer 1/2/3` forward refs |
| **Ch. 4** | Part II — CORE | 3,558 | 199 | **22** | 1 | 37 | High commercial value; heavy math & 19× `Layer 1/2/3` forward refs |
| **Ch. 5** | Part II — CORE | 2,850 | 173 | **17** | 1 | 51 | Strong portfolio mechanics; exact Altman EMS formula & CVaR/Kelly density |
| **Ch. 6** | Part III — CORE | 2,595 | 158 | **12** | 1 | 13 | High practical utility; broken Next link (→Ch. 11); explicit Bayes fraction |
| **Ch. 7** | Part III — CORE | 2,358 | 149 | 3 | 1 | 8 | Crisp red-team playbook; broken Next link (→Ch. 12, skipping Ch. 8) |
| **Ch. 8** | Part IV — CORE | **4,505** | 203 | 0 | 1 | 37 | Newly hardened (Tasks 17–19); longest chapter; clean zero-math executive tone |
| **Ch. 9** | Part IV — ENABLER | 2,825 | 189 | 2 | 1 | **56** | Strong 10-Q audit, but heavy engineering minutiae; broken Prev link (→Ch. 2) |
| **Ch. 10** | Part IV — ENABLER | 2,337 | 161 | 0 | 1 | **78** | Highest technical-jargon density (`ACL`, `vector`, `BM25`, `Vec2Text`); broken Next link (→Ch. 3) |
| **Ch. 11** | Part V — CORE | 2,253 | 162 | 1 | 2 | 16 | Strong HITL/Decision Record; RACI slightly unaligned with Ch. 8; broken Next link (→Ch. 7) |
| **Ch. 12** | Part V — CORE | 3,016 | 184 | 0 | 1 | 13 | Strong 90-day structure; **6 stale comma-list refs**, misses Ch. 8 W5H1, stale v1.0 footer |
| **Total** | **12 Chapters** | **36,394** | **2,195** | **86** | **12** | **357** | **ADR-0004 12-chapter structure is sound; targeted polish needed** |

*\*Tech-term scan counts occurrences of 25 engineering terms (`BM25`, `CDC`, `webhook`, `Vec2Text`, `PROV-DM`, `JSON`, `YAML`, `API`, `SQL`, `vector`, `embedding`, `chunking`, `RBAC`, `ACL`, `Kubernetes`, `VPC`, `Docker`, `Python`, `REST`, `graph`, `ontology`, `latency`, `token`, `fine-tun`, `LoRA`).*

---

## 2. Evaluation Across All Eight Audit Dimensions

### 2.1 Strategic Coherence (Seven Capability Domains)
- **Verdict:** **Strong (PASS with minor rebalancing).**
- All seven North Star capability domains map cleanly onto the 12-chapter ADR-0004 architecture with zero orphaned domains:
  1. *Strategic Intelligence* → Ch. 3
  2. *Investment Intelligence* → Ch. 4 (Pre-Investment) & Ch. 5 (Post-Investment)
  3. *Decision Intelligence* → Ch. 1 (Stage 0 Framing), Ch. 2 (VoI & Uncertainty), Ch. 6 (Options & Trade-Offs)
  4. *Risk Intelligence & Foresight* → Ch. 3 (Scenarios/Loops), Ch. 5 (Tail Correlation), Ch. 6 (EWS), Ch. 7 (Red-Teaming)
  5. *Intelligent Advisory* → Ch. 1 (Mandate), Ch. 6 (Decision Memos), Ch. 8 (W5H1 Solution Briefs) + 5 Pocket Cards
  6. *Knowledge & Evidence Management* → Ch. 2 (Epistemic Discipline) & Ch. 10 (Data Governance & Confidentiality — ENABLER)
  7. *Governance, Accountability & Human Oversight* → Ch. 9 (Architectural Boundaries — ENABLER), Ch. 11 (HITL & Accountability), Ch. 12 (90-Day Rollout)
- **Nuance:** Domain 6 (*Institutional Memory*) is well covered via Decision Records (Ch. 11) and the Reference-Class Store (Ch. 10), but Ch. 10 still reads predominantly like a RAG/InfoSec manual rather than an executive *Knowledge & Institutional Memory* chapter.

### 2.2 Reader Journey (Investment Director & Strategy Advisor)
- **Verdict:** **Structurally Right, Transitionally Broken (HIGH/CRITICAL fixes needed).**
- The ADR-0004 macro sequence (*North Star & Truth → Macro/Deal/Portfolio Intelligence → Memos & Red-Teaming → W5H1 & Technical Enablers → Human Governance & 90-Day Rollout*) is vastly superior for an Investment Director.
- **Two Concrete Breaks:**
  1. **Broken Sequential Footer Navigation:** Following `Next in Learning Path` links from Ch. 1 skips Ch. 8 entirely and routes through the old v2.0 order (`Ch. 2 → Ch. 9 → Ch. 10 → Ch. 3`).
  2. **Unintroduced Technical Shorthand in Part II–III:** Ch. 3–7 assume prior knowledge of `Layer 1 / Layer 2 / Layer 3`, `RAG`, `ACL`, `Entity Knowledge Graph`, and `Reference-Class Store`—all formally defined later in Ch. 9–10. Adding a 1-paragraph **"3-Layer Executive Mental Model"** callout in Ch. 1 (and softening technical shorthand in Ch. 3–7) resolves this without reverting ADR-0004.

### 2.3 Practical Usability
- **Verdict:** **High (Strongest Asset of the Handbook).**
- Every chapter includes an **Evergreen Radar**, a **Composite Illustrative Scenario**, a **Strong Counterargument**, and a **6–10 Step Advisor Action Protocol**.
- The **5-Card Executive Pocket Playbook** (`2–4 min` prep cards) + **W5H1 Solution Brief Template** + **Canonical Decision Record Template** + **1–2 Page Decision Memo Template** give an Investment Director and Advisor immediate boardroom tools.
- **Usability Gap:** Chapter 12's 90-Day Launch Checklist does not yet integrate Chapter 8's W5H1 Solution Brief or `OD-01`–`OD-07` sign-off into Phase 1 (Days 1–30), breaking the operational handoff between *commissioning* (Ch. 8) and *rollout* (Ch. 12).

### 2.4 Mathematical Complexity
- **Verdict:** **Over-Parameterized in Chapters 3–6 (Simplify, Do Not Delete Concepts).**
- Chapters 1, 8, 10, and 12 are cleanly zero-math. However, Chapters 2–6 contain **80 LaTeX expressions**, several of which teach formula mechanics rather than executive interpretation and verification:
  - **Ch. 2 (§3.1):** Explicit Brier Score summation ($\text{BS} = \frac{1}{N}\sum_{t=1}^{N}(p_t - o_t)^2$) and EVPI/EVSI acronyms. *Keep:* plain-English interpretation ("mean squared forecast error; closer to 0 is better") and Decision-Flip VoI.
  - **Ch. 3 (§4.1–4.3):** Four stacked equations (CRP volatility scaling, $E(\text{Return})$ CAPM+$\lambda$, $\lambda$ domestic-revenue ratio, and Fisher differential-inflation formula $(1+r_{\text{local}}) = (1+r_{\text{USD}})\frac{1+\pi_{\text{local}}}{1+\pi_{\text{USD}}}$). *Keep:* the **headquarters fallacy** (Tata Motors vs. TCS) and **currency-matching audit rule**; delegate formulas to Layer 2 deterministic models / optional formula callout.
  - **Ch. 4 (§4.1, §4.4):** Damodaran Terminal Value fraction and DSCR formula. *Keep:* the audit rule (*"Terminal value is not an ATM; growth requires reinvestment"* and *"DSCR includes principal amortization"*); keep equations compact and explicitly labeled as **Layer 2 Model Audit Checks**, not hand-calculation tutorials.
  - **Ch. 5 (§3.1, §4.1, §4.3):** Exact **Altman EMS regression coefficients** ($\text{EMS} = 3.25 + 6.56X_1 + 3.26X_2 + 6.72X_3 + 1.05X_4$) plus rapid-fire mentions of **Markowitz, Black-Litterman, CVaR, and Kelly sizing**. *Simplify:* an Investment Director never computes $6.56X_1 + 3.26X_2$ by hand—they need the **Safe/Gray/Distress zone cutoffs**, the **scale-mixing guardrail** (`+3.25` shifted vs. unshifted), and plain-English **tail-risk & fractional position-cap discipline**.
  - **Ch. 6 (§4.1):** Explicit Bayes' rule fraction ($\text{PPV} = \frac{0.80 \times 0.05}{0.80 \times 0.05 + 0.10 \times 0.95} \approx 29.6\%$). *Simplify:* state the intuitive base-rate lesson in plain prose (*"When crises are rare, even a good single indicator produces ~70% false alarms—requiring composite confirmation"*).

### 2.5 Technical Depth (CORE vs. ENABLER vs. HANDOVER Boundary)
- **Verdict:** **CORE Chapters Mostly Clean; ENABLER Chapters 9–10 Leak HANDOVER Plumbing.**
- **CORE Chapters (1–8, 11–12):** Generally respect the executive boundary, except for occasional `W3C PROV-DM`, `ACL`, and `RAG` jargon in Ch. 3–5 and Ch. 11.
- **ENABLER Chapters (9–10):** Contain substantial software-engineering implementation detail that violates ADR-0004 Directive #3 (*summarize at executive level and link minutiae to `references/technical-reference-index.md`*):
  - **Ch. 9:** *Hybrid Vector + BM25 + GraphRAG*, *State-Machine Orchestrator with typed JSON handoffs*, *Python/SQL interpreter benchmarks*, *OAuth/RBAC identity plumbing*.
  - **Ch. 10:** *Vec2Text embedding inversion*, *webhooks / change-data-capture (CDC) / ReBAC revocation sync*, *semantic cache ACL predicates*, *W3C PROV-DM Entity/Activity/Agent graph primitives*.
- **Recommendation:** Preserve Ch. 9–10 as **ENABLER** (their 10-Question Architecture Audit, 8-Point Data Readiness Checklist, 4-Tier Confidentiality Matrix, and Zero-LLM-Arithmetic rule are essential for executives), but condense software plumbing into executive-level risk concepts and cross-link technical details to `references/technical-reference-index.md` (**HANDOVER**).

### 2.6 Duplication & Gaps
- **Duplication (Tighten to Canonical Home + Cross-Link):**
  1. *Automation Bias & Algorithm Aversion* explained at length in Ch. 1, Ch. 2, Ch. 7, and Ch. 11.
  2. *Zero-LLM-Arithmetic* restated in full across Ch. 1, Ch. 4, Ch. 8, Ch. 9, and Playbook.
  3. *Asia Regulatory Lists* duplicated across Ch. 1 (§5), Ch. 8 (§4–5), Ch. 10 (§4), and Ch. 12 (§2, §4) — creating drift where Ch. 8 has the hardened 4-tier split while Ch. 1, 10, and 12 still use looser legacy summaries.
  4. *Composite EWS / Alert Fatigue* duplicated across Ch. 3, Ch. 6, and Ch. 8.
- **Conflicting Instructions:**
  1. **RACI Divergence (Ch. 8 vs. Ch. 11):** Ch. 8 enforces strictly **one `A` per specific gate** (Investment Director = `A` for commercial/capital/portfolio-intervention; Legal/Compliance = separate `A` for privacy/external-AI/NDA purge; Advisor = `R`). Ch. 11 §4 still assigns combined `R / A` cells to Deal Lead (`Analysis`) and Advisor (`Epistemic Gate`) and lists Legal/Compliance only as `C` on capital/override rows without explicitly mirroring the separate Legal/Compliance privacy/external-AI/NDA purge gate.
  2. **Lifecycle Stage Count (Ch. 1):** Ch. 1 §3 teaches a **6-Stage** Decision Lifecycle (Stages 0–5), while Ch. 1 §8 (line 161) still states *"The five-stage Investment Decision Lifecycle."*
- **Gaps:**
  1. **Ch. 12 omits Ch. 8 (W5H1):** Days 1–30 launch checklist never tells the Advisor to author a W5H1 Solution Brief or close `OD-01`–`OD-07` before launching the pilot.
  2. **Part II–III Transition Bridge:** No concise Part II opener introducing how macro/deal/portfolio workflows connect to the executive's 3-layer mental model before Ch. 9–10.

### 2.7 Evidence Quality
- **Verdict:** **High Overall Integrity, with Four Targeted Precision Fixes Needed.**
- All 13 evidence logs (`12` preserved legacy + `1` non-colliding `w5h1-solution-translation-evidence.md`) are intact with zero invented references and zero broken IDs (`92` legacy ID refs + `6` new `E-W5H1` IDs).
- **Four Specific Evidence Refinements Identified:**
  1. **Medical VQA Preprint in Ch. 2 (`E-CH02-05`, `arXiv:2604.02543v1`):** Relying on a non-peer-reviewed medical VQA preprint for financial LLM overconfidence is a weak primary anchor (even with the inference boundary noted). Supplement or replace with peer-reviewed LLM calibration studies and NIST AI 600-1.
  2. **Pre-Task-19 Regulatory Precision Drift (Ch. 1, Ch. 10, Ch. 12):** Older chapters still group Indonesia's *POJK 11/2022* (commercial-bank IT governance, not AI-specific), *OJK April 2025 AI Governance* (regulator-issued banking guidance, not standalone AI regulation), and *South Korea AI Basic Act* (Act No. 20676, effective 22 Jan 2026) without the 4-tier legal/sectoral/supervisory/voluntary precision established in Task 19 (`E-W5H1-06`).
  3. **Premortem "30%" Claim in Ch. 7 (`E-CH10-02`):** Ch. 7 §5 states Klein (2007) *"boosts failure-cause identification by 30%"* as a flat headline fact; explicitly bound this as deriving from earlier laboratory prospective-hindsight experiments (Mitchell, Russo & Pennington, 1989) cited by Klein—not empirical private-equity IC data.
  4. **Stale Release Link in Ch. 12:** Ch. 12 L184 links to `Release v1.0` instead of `Release v2.0` / ADR-0004.

### 2.8 Executive Usability (Operating Handbook vs. AI Encyclopedia)
- **Verdict:** **7.5 / 10 — Operable Today via Pocket Playbook, Needs Light Trimming in Full Text.**
- **What Works Like an Operating Handbook:** The **5 Pocket Playbook Cards**, **W5H1 Solution Brief Template**, **1–2 Page Decision Memo Template**, **Decision Record Template**, **10-Q Architecture Audit**, **8-Point Data Readiness Checklist**, and **15-Q Red-Team Checklist** are immediately usable in live IC workflows.
- **Where It Drifts Toward an Encyclopedia:** At `36,394` words (`~3,000+` words/chapter average, peaking at `4,505` words in Ch. 8 and `4,090` words in Ch. 3), dense academic citations and repeated conceptual explanations slow down a busy Investment Director reading sequentially. Trimming cross-chapter duplication, moving raw equations into optional audit callouts, and moving Ch. 9–10 software plumbing to HANDOVER will tighten readability by ~15–20% without losing a single operational control.

---

## 3. Chapter-by-Chapter Assessment & Disposition Recommendations

| Ch. | Title & Class | Strengths | Key Issues Found | Disposition |
|---|---|---|---|---|
| **Ch. 1** | *The Advisor Mandate & Investment Decision Architecture* (**CORE**) | Crisp taxonomy (BI/ML/GenAI/AI-IDSS), Stage 0 Decision Framing Charter, strong 5-Q Gate. | Stale "five-stage" text (L161) vs. 6-Stage model (§3); regulatory table (§5) lacks Task 19 4-tier precision; needs a 1-paragraph 3-Layer executive mental-model box to unblock Part II–III. | **KEEP** *(minor precision edits + mental-model box)* |
| **Ch. 2** | *Epistemic Discipline, Probabilistic Reasoning & Evidence Boundaries* (**CORE**) | Best-in-class 8-type epistemic taxonomy, ICD 203 Likelihood vs. Confidence, VoI Decision-Flip, ACH, Knightian boundary. | **Critical:** `Next in Learning Path` points to Ch. 9 instead of Ch. 3 (L207). **Medium:** Brier summation formula (§3.1) & medical VQA preprint (`E-CH02-05`). | **KEEP & SIMPLIFY** *(fix Next link; soften Brier formula; strengthen `E-CH02-05`)* |
| **Ch. 3** | *Country Macroeconomics, Sector Microeconomics & AI-IDSS Signal Transmission* (**CORE**) | High-value KLR leading indicators, Tata Motors vs. TCS $\lambda$ illustration, Porter Five Forces, Macro-Micro matrix. | **High:** Stale L21 prose (*"Parts I and II established... 3-layer architecture"*); 28× `Layer 1/2/3` forward refs; 28 math expressions (4 stacked formulas in §4). | **KEEP & SIMPLIFY** *(fix L21 transition; move equations to audit callouts; replace `Layer 1/2/3` shorthand)* |
| **Ch. 4** | *Investment Economics, Deal Sourcing & Underwriting (Pre-Investment)* (**CORE**) | Excellent screening-vs-underwriting split, ILPA return triangulation, Winner's Curse, Adverse Selection, 28% IRR Trap scenario. | **High:** 22 math expressions & 19× `Layer 1/2/3` forward refs; `RAG`/`ACL` jargon ahead of Ch. 9–10. | **KEEP & SIMPLIFY** *(keep audit rules; lighten formula notation & forward-ref jargon)* |
| **Ch. 5** | *Portfolio Management, Value Creation, Restructuring & Exit (Post-Investment)* (**CORE**) | Strong 3-pillar value creation, working-capital telemetry, Longin & Solnik correlation blindness, restructuring triage. | **High:** Exact Altman EMS regression formula ($\text{EMS} = 3.25 + 6.56X_1\dots$) & dense Markowitz/Black-Litterman/CVaR/Kelly jargon (§4.3); 21× `Layer 1/2/3` forward refs. | **KEEP & SIMPLIFY** *(move EMS coefficients to Layer 2 audit box; simplify §4.3 to executive risk-budgeting rules)* |
| **Ch. 6** | *Decision Memos & Early Warning Systems* (**CORE**) | Immediately usable 1–2 page Decision Memo template, Strategy Generation Table, anti-scoring-theater rule, 3-Bullet Flash Alert. | **Critical:** `Next in Learning Path` points to Ch. 11 instead of Ch. 7 (L157). **Medium:** Explicit Bayes PPV fraction (§4.1); 12× `Layer 1/2/3` forward refs. | **KEEP & SIMPLIFY** *(fix Next link; convert Bayes fraction to plain-English base-rate table)* |
| **Ch. 7** | *Red-Teaming, Failure Modes & Cognitive Bias* (**CORE**) | Sharp 15-Q Red-Team Checklist, Bansal et al. explanation-induced over-reliance, Decision Noise hygiene, Drift vs. Regime Shift. | **Critical:** `Next in Learning Path` says `(Final Chapter): Ch. 12` instead of Ch. 8 (L149). **Medium:** Bound Klein "30%" claim to lab prospective-hindsight studies; deduplicate automation-bias prose from Ch. 1–2. | **KEEP** *(fix Next link; bound 30% citation; trim bias duplication)* |
| **Ch. 8** | *Translating Advisory Needs into Solution Briefs (The W5H1 Framework)* (**CORE**) | Newly authored & hardened (Tasks 17–19): zero math, crystal-clear 3-tier separation, 2 worked briefs, 6-pt scorecard, 4-tier regulatory precision, gate-separated RACI. | **Low:** Longest chapter (`4,505` words); minor tightening of repeated W5H1 summary lines possible later, but already pilot-ready. | **KEEP** *(pilot-ready baseline)* |
| **Ch. 9** | *Anatomy of an AI-IDSS* (**ENABLER**) | Essential 3-layer stack, Zero-LLM-Arithmetic rule, OWASP indirect prompt injection/excessive agency, 10-Q Vendor Audit. | **Critical:** `Previous Chapter` points to Ch. 2 instead of Ch. 8 (L186). **High:** Heavy engineering minutiae (`BM25`, `GraphRAG`, `typed JSON state-machine orchestrator`, `Python/SQL`) leaks HANDOVER detail. | **SIMPLIFY & MOVE PLUMBING TO HANDOVER** *(fix Prev link; keep ENABLER audit; offload plumbing to Technical Ref Index)* |
| **Ch. 10** | *Data Governance, Signal Quality & Security* (**ENABLER**) | Essential BCBS 239 baseline, 4 Signal Traps, 4-Tier Confidentiality Matrix, 8-Point Data Readiness Checklist. | **Critical:** `Next in Learning Path` points to Ch. 3 instead of Ch. 11 (L159). **High:** Highest tech-jargon density (`78` hits: `Vec2Text`, `CDC/webhooks`, `ReBAC`, `PROV-DM`, `semantic caches`); regulatory §4 lags Task 19 4-tier precision. | **SIMPLIFY & MOVE PLUMBING TO HANDOVER** *(fix Next link; elevate Institutional Memory; offload RAG/ACL plumbing to Technical Ref Index)* |
| **Ch. 11** | *Human-in-the-Loop & Decision Accountability* (**CORE**) | Strong Parasuraman 4-stage model, Green rubber-stamping critique, 3-Tier HITL gates, Override Protocol, Decision Record template. | **Critical:** `Next in Learning Path` points to Ch. 7 instead of Ch. 12 (L161). **High:** RACI matrix (§4) needs alignment with Ch. 8's gate-separated `A` rule (strictly 1 `A` per gate, explicit Legal/Compliance privacy/external-AI/NDA purge gate). | **KEEP & ALIGN** *(fix Next link; harmonize RACI with Ch. 8)* |
| **Ch. 12** | *The 90-Day Roadmap, Evaluation & Maintenance* (**CORE**) | Practical STARS diagnosis, 3-phase 90-day sequence, Goodhart anti-gaming table, Balanced Outcome KPIs, Living Playbook triggers. | **Critical:** **6 stale comma-list chapter refs** (L35, L59, L118–120, L161) pointing to wrong chapters. **High:** Omits Ch. 8 W5H1 Brief & `OD-01`–`OD-07` from Days 1–30; stale `Release v1.0` link (L184). | **KEEP & FIX** *(fix 6 stale refs + v1.0 link; wire Ch. 8 W5H1 into Phase 1)* |

*Architecture Recommendation:* **Preserve the ADR-0004 12-chapter / 5-part structure intact.** Zero chapters should be merged or removed; all findings are remediable via targeted editorial polish and ENABLER→HANDOVER trimming.

---

## 4. Prioritized Issue Register

| ID | Severity | Dimension | Exact Location | Issue Description | Recommended Action |
|---|---|---|---|---|---|
| **A-01** | **CRITICAL** | Reader Journey / Navigation | `Ch. 2 L207`, `Ch. 6 L157`, `Ch. 7 L149`, `Ch. 9 L186`, `Ch. 10 L159`, `Ch. 11 L161` | Six `Previous Chapter` / `Next in Learning Path` footer links still follow the legacy v2.0 sequence, looping readers through `Ch. 2 → 9 → 10 → 3` and **skipping Ch. 8 completely**. | Rewire all 12 chapter Previous/Next footers strictly to sequential ADR-0004 order (`1 → 2 → ... → 12`). |
| **A-02** | **CRITICAL** | Reference Integrity | `Ch. 12` (`L35`, `L59`, `L118`, `L119`, `L120`, `L161`, `L184`) | Six comma-separated chapter refs (`Ch. 2, 4`, `Ch. 2, 8, 9`, `Ch. 3, 10`, `Ch. 10, 9`, `Ch. 11, 10`, `Ch. 2, 8`) were missed by single-token remapping and now point to wrong chapters; L184 links to `Release v1.0`. | Remap all 6 comma-list references to ADR-0004 numbers and update L184 to `Release v2.0` / ADR-0004. |
| **A-03** | **HIGH** | Reader Journey / Forward Refs | `Ch. 3 L21` + `Ch. 2–7` (96× `Layer 1/2/3`, 12× `RAG`, 9× `ACL`) | `Ch. 3 L21` falsely claims Parts I–II already taught the 3-layer stack; Part II–III chapters heavily invoke `Layer 1/2/3`, `RAG`, and `ACL` before Ch. 9–10 define them. | Fix `Ch. 3 L21`; add a 1-paragraph **3-Layer Executive Mental Model** box in Ch. 1; replace unnecessary `Layer 1/2/3` shorthand in Ch. 3–7 with plain executive terms. |
| **A-04** | **HIGH** | Technical Depth / Boundary | `Ch. 9` (56 tech hits) & `Ch. 10` (78 tech hits) | ENABLER chapters contain software-engineering minutiae (`BM25`, `CDC/webhooks`, `ReBAC`, `Vec2Text`, `W3C PROV-DM` primitives, typed JSON orchestrators) belonging in **HANDOVER**. | Trim low-level engineering mechanics in Ch. 9–10 to executive risk concepts and link deep specs cleanly to `references/technical-reference-index.md`. |
| **A-05** | **HIGH** | Practical Usability / Gap | `Ch. 12 §2 & §7` (Phase 1 Days 1–30) | 90-Day Roadmap predates Ch. 8 and omits authoring a signed **W5H1 Solution Brief** and closing `OD-01`–`OD-07` before starting the Days 31–60 pilot. | Insert W5H1 Solution Brief sign-off (Ch. 8 / Template / Pocket Card 5) and `OD-01`–`OD-07` gate into Ch. 12 Phase 1 checklist. |
| **A-06** | **HIGH** | RACI Consistency | `Ch. 11 §4` vs. `Ch. 8 §2–4` | Ch. 11 RACI uses combined `R / A` cells and does not explicitly mirror Ch. 8's separate Legal/Compliance `A` gate (privacy, external-AI permission, NDA purge) vs. Investment Director `A` (commercial/capital/portfolio-intervention). | Harmonize Ch. 11 §4 RACI table with Ch. 8's gate-separated RACI discipline (strictly 1 human `A` per gate). |
| **A-07** | **HIGH** | Mathematical Complexity | `Ch. 3` (28), `Ch. 4` (22), `Ch. 5` (17), `Ch. 6` (12), `Ch. 2` (1) | Textbook formulas (Altman EMS regression weights, Fisher inflation conversion, Bayes PPV fraction, Brier summation, Markowitz/Black-Litterman/Kelly density) distract from executive interpretation and verification. | Keep all conceptual audit rules; move explicit equations into optional *Deterministic Model Audit* callouts and rewrite primary prose around executive interpretation. |
| **A-08** | **MEDIUM** | Evidence / Regulatory Precision | `Ch. 1 §5`, `Ch. 10 §4`, `Ch. 12 §2 & §4` | Older chapters still summarize OJK 2025, POJK 11/2022, and South Korea AI Basic Act without Task 19's 4-tier legal/sectoral/supervisory/voluntary precision and `22 Jan 2026` effective date. | Harmonize regulatory summaries in Ch. 1, 10, and 12 with `E-W5H1-06` and link to `regulatory-and-standards-landscape.md` instead of repeating full tables. |
| **A-09** | **MEDIUM** | Evidence Quality | `Ch. 2` (`E-CH02-05`: `arXiv:2604.02543v1`) & `Ch. 7` (`E-CH10-02`: "30%") | Ch. 2 relies on a non-peer-reviewed medical VQA preprint for LLM overconfidence; Ch. 7 states Klein's "30%" premortem lift without noting its lab-experiment origin. | Supplement `E-CH02-05` with peer-reviewed calibration sources / NIST AI 600-1; add explicit lab-origin boundary to Ch. 7's 30% citation. |
| **A-10** | **MEDIUM** | Consistency / Duplication | `Ch. 1 L161` ("five-stage"); cross-book repetition | Ch. 1 L161 says "five-stage" while §3 teaches 6 stages (0–5); Automation Bias, Zero-LLM-Arithmetic, and EWS rules are re-explained in full across 3–5 chapters. | Fix `Ch. 1 L161` to "six-stage"; tighten repeated prose to canonical home + crisp cross-links. |
| **A-11** | **LOW** | Executive Usability / Length | `Ch. 8` (4,505 words), `Ch. 3` (4,090 words) | Slightly verbose relative to target executive chapter length (~2,500–3,200 words). | Light copy-editing pass after P0/P1 fixes; keep both worked examples in Ch. 8 intact. |

---

## 5. Final Verdict: Controlled Pilot Readiness

**Verdict: CONDITIONALLY READY FOR CONTROLLED PILOT** *(Target Audience: Investment Directors & Strategy & Intelligence Advisors)*.

- **Why NOT "Unconditionally Ready Today":** Sending the current build to pilot readers with **A-01** (broken sequential footer links that skip Chapter 8) and **A-02** (6 mispointed chapter references in Chapter 12) would immediately undermine executive trust during sequential reading.
- **Why Conditionally Ready (High Confidence, Low Remediation Effort):** The **ADR-0004 12-chapter / 5-part architecture**, **5-Card Executive Pocket Playbook**, **W5H1 Solution Brief Framework**, **13 evidence logs**, and **Task 10/11 Handover Index** are conceptually coherent, commercially grounded, and technically sound.
- **Minimum Gate to Open Controlled Pilot (Recommended Next Sprint — Task 21):**
  1. **Mandatory Before Pilot (P0 — Critical):** Fix **A-01** (all 12 Previous/Next footer links) and **A-02** (6 stale comma-list refs + v1.0 link in Ch. 12), plus the 1-line **A-10** fix (`Ch. 1 L161` "five-stage" → "six-stage").
  2. **Strongly Recommended Before Pilot (P1 — High):** Execute **A-03** (fix `Ch. 3 L21` + add 3-Layer executive mental-model box in Ch. 1), **A-05** (wire Ch. 8 W5H1 Brief into Ch. 12 Days 1–30), **A-06** (harmonize Ch. 11 RACI with Ch. 8), and **A-04 / A-07** (targeted ENABLER plumbing trimming in Ch. 9–10 + math-notation simplification in Ch. 3–6).
  3. **Post-Pilot Polish (P2 — Medium/Low):** Execute **A-08**, **A-09**, and **A-11** prior to cutting the next formal release (`v3.0`).
