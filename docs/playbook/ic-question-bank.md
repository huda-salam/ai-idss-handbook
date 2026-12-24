# Pocket Card 1: IC & Due Diligence Question Bank

> **Use Case:** 2–3 minute pre-meeting scan before an Investment Committee vote, underwriting challenge, or quarterly portfolio review | **Backbone:** Ch. 3, Ch. 4, Ch. 5, Ch. 11, Ch. 7

---

## How to Use This Card

Pick **3 to 5 questions** matching the live decision stage—never read all 15 like a mechanical checklist. Every question is phrased in plain executive language so you can challenge deal teams, risk officers, or external advisors without needing to debate code. Listen specifically for the **Red-Flag Non-Answer**: if a presenter dodges the question with narrative polish or an unverified model score, pause the gate (`Gate Tier 2` / `Gate Tier 3`) until primary evidence or Layer 2 deterministic math is produced.

---

## 1. Country Macro & FX Exposure (Chapter 3)

| # | Sharp Question to Ask | What It Tests | Red-Flag Non-Answer |
|---|---|---|---|
| **1** | **"If local currency weakens 15% and interest rates rise 200 bps at the same time, at what exact point does our Layer 2 DSCR fall below 1.0x?"** | Deterministic joint FX + floating-rate debt-service break-point (`Layer 2` math, currency mismatch). | *"Our base case assumes FX stays broadly stable and the AI sensitivity summary looks comfortable."* |
| **2** | **"How is Country Risk Premium scaled to this company's actual revenue and supply-chain exposure (`λ`), rather than just applying a flat country discount rate?"** | Damodaran's company-specific `λ` discipline vs. the headquarters fallacy; currency-consistent WACC. | *"We used the standard sovereign country hurdle rate because the company is headquartered in Jakarta/Bangkok."* |
| **3** | **"Which leading macro indicators—such as real FX deviation, reserve cover, exports, or credit spreads—are wired into our Early Warning System instead of waiting for quarterly GDP?"** | Leading-indicator telemetry and noise-to-signal calibration per Kaminsky, Lizondo & Reinhart (KLR, 1998) vs. lagging GDP traps. | *"Macro risk is monitored via quarterly national GDP forecasts and annual IMF country reports."* |

---

## 2. Sector Micro & Pricing Power (Chapter 3)

| # | Sharp Question to Ask | What It Tests | Red-Flag Non-Answer |
|---|---|---|---|
| **4** | **"If key input, energy, or freight costs jump 15%, how many quarters of margin compression do we absorb before buyer power allows full price pass-through?"** | Industry structure and buyer/supplier bargaining power per Porter (2008) translated into margin lag. | *"Management has a strong track record and says they will pass cost inflation straight through to customers."* |
| **5** | **"What concrete switching cost stops a funded competitor from triggering a price war and eroding our unit economics?"** | Substitutes, barriers to entry, and rivalry intensity behind terminal margin assumptions. | *"The total addressable market is growing 18% a year, so there is plenty of room for everyone."* |
| **6** | **"What pending tariffs, local-content mandates, licensing renewals, or price caps could alter unit economics overnight—and are they tracked outside the historical model?"** | Discrete regulatory and policy shocks invisible to backward-looking financial time series. | *"Regulatory risk is low because the industry has operated smoothly over the last five years."* |

---

## 3. Pre-Investment Underwriting & LP/GP Terms (Chapter 4)

| # | Sharp Question to Ask | What It Tests | Red-Flag Non-Answer |
|---|---|---|---|
| **7** | **"What share of Enterprise Value sits in Terminal Value, and does the terminal growth rate satisfy the reinvestment constraint (`RR = g / ROIC`)?"** | Damodaran terminal-value integrity—preventing fabricated perpetual growth without funded capex/working capital. | *"We used a standard 4% perpetuity growth rate and market exit multiple—same as our previous deals."* |
| **8** | **"Bridge Adjusted EBITDA to real Cash Available for Debt Service (CFADS): what add-backs, unfinanced maintenance capex, or working-capital stretches disappear under scrutiny?"** | Earnings quality, normalized Net Working Capital (NWC) peg, and seller pre-close cash engineering. | *"Adjusted EBITDA is the industry convention; the add-backs are mostly one-off growth investments."* |
| **9** | **"For this fund or track record, what are Net IRR and Net TVPI/DPI both *with* and *without* subscription credit lines—and are Gross and Net figures clearly separated?"** | LP/GP alignment and subscription-line IRR distortion per ILPA Principles 3.0. | *"Top-quartile Gross IRR speaks for itself; subscription-line impact is immaterial to the strategy."* |

---

## 4. Post-Investment, Credit & Exit (Chapter 5)

| # | Sharp Question to Ask | What It Tests | Red-Flag Non-Answer |
|---|---|---|---|
| **10** | **"Why did receivables days (DSO) or payables stretch (DPO) spike this quarter—is this seasonal growth or early liquidity distress hidden behind accrual profit?"** | Working-capital early warning telemetry surfacing liquidity stress months before audited financials. | *"Revenue is on budget and EBITDA is positive, so working capital will normalize next quarter."* |
| **11** | **"Were these covenant headroom thresholds verified directly against the *final signed* facility agreement and latest amendments, or pulled from an indexed draft?"** | RAG version-collision risk, chunk truncation, and exact legal carve-out verification (Ch. 9–10, Ch. 5). | *"Our AI data-room assistant extracted the covenant summary from the loan folder and flagged no issues."* |
| **12** | **"If Asian risk markets enter a bear regime simultaneously, how does this asset's downside correlate with our existing portfolio holdings and exit window?"** | Tail-correlation spikes during market stress per Longin & Solnik (2001) and exit-window realism. | *"Historical correlation across our portfolio countries is low, so diversification protects our exit plan."* |

---

## 5. AI-IDSS Governance & Premortem (Chapters 7 & 11)

| # | Sharp Question to Ask | What It Tests | Red-Flag Non-Answer |
|---|---|---|---|
| **13** | **"Did the deal team and risk reviewers record their independent risk views *before* seeing the AI-IDSS score or summary?"** | Anchoring amplification and automation bias safeguards (Tversky & Kahneman, 1974; Parasuraman & Manzey, 2010). | *"Everyone read the AI executive brief first so we could align quickly ahead of the meeting."* |
| **14** | **"What is the *oldest* data timestamp feeding this recommendation, and has every material figure been verified in its primary source document?"** | Silent staleness, citation laundering, and freshness SLA enforcement (Ch. 2, Ch. 10, Ch. 7). | *"The dashboard shows Green and was refreshed this morning, so all underlying feeds are current."* |
| **15** | **"Assume 24 months from now this decision loses 40% of capital: what caused the failure, what measurable kill trigger stops the bleeding early, and who is the single named Accountable (`A`) human owner?"** | Prospective hindsight premortem per Klein (2007), pre-committed kill triggers (Ch. 6), and non-transferable `A` accountability (Ch. 11). | *"If downside hits we will form a task force; the IC collectively and the risk model own monitoring."* |

---

## Quick Cross-Links
- [Executive Pocket Playbook Overview](/playbook/)
- [Pocket Card 2: 1-Page Executive Brief Template](/playbook/one-page-executive-brief)
- [Pocket Card 3: Anti-Hallucination Prompting Cheatsheet](/playbook/anti-hallucination-prompt-cheatsheet)
- [Pocket Card 4: Strategic Framing, VoI & Bayesian Calibration](/playbook/framing-voi-bayesian-card)
- [Pocket Card 5: W5H1 Solution Brief & Vendor Evaluation](/playbook/w5h1-solution-brief-card)
