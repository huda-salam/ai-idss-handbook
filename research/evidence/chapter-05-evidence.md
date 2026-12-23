# Evidence Review — Chapter 5: Country Macroeconomics, Sector Microeconomics & AI-IDSS Signal Transmission

> **ADR 0004 Chapter Mapping:** Backs **Chapter 3** (Part II — *CORE*; migrated from Legacy Ch. 5). Preserved filename & `E-CH05-xx` IDs per ADR 0004.

- **Target chapter:** Chapter 5 (Part III — Core Business: Macro-Micro Economics & Investment Mechanics in Asia)
- **Reviewer:** Book OS Research & Evidence Pass
- **Verification date:** December 22, 2026
- **Scope:** Primary economic, valuation, and competitive-strategy sources governing how country macro indicators, sovereign risk premiums, and sector microeconomics transmit into investment risk and AI-IDSS design.

---

## 1. Evidence Registry

### `E-CH05-01` — Leading Indicators of Currency Crises & Noise-to-Signal Ratio (IMF)
- **Citation:** Kaminsky, G., Lizondo, S., & Reinhart, C. M. (March 1998). *Leading Indicators of Currency Crises*. IMF Staff Papers, Vol. 45, No. 1 (earlier version: IMF Working Paper WP/97/79, July 1997).
- **Primary URLs:**
  - `https://www.imf.org/external/pubs/ft/staffp/1998/03-98/pdf/kaminsky.pdf`
  - `https://www.imf.org/external/pubs/ft/wp/wp9779.pdf`
- **Key Verified Findings:**
  - Develops a nonparametric **"signals approach"** early warning system (EWS) that monitors deviations of macroeconomic variables beyond threshold values to flag potential currency crises within a **24-month window**; explicitly motivated by the severity of the Asian crises.
  - Defines the **noise-to-signal ratio** as the core EWS calibration trade-off: catching a high proportion of crises at the cost of false alarms vs. missing crises to avoid false alarms.
  - **Best-performing leading indicators** in their empirical evaluation: **exports**, **deviations of the real exchange rate from trend**, the **ratio of broad money (M2) to gross international reserves**, **output** (real GDP / industrial production), and **equity prices** (with additional supporting evidence for international reserves, credit growth, credit to the public sector, domestic inflation, and fiscal deficits). External debt profile variables fared less well in their sample.
  - **Core conclusion:** Crises are usually preceded by **multiple** economic (and sometimes political) problems—an effective EWS must track a broad composite of indicators rather than any single metric.
- **Evidence Boundary:** Empirical sample spans historical currency crises; exact optimal threshold percentiles vary by country regime and exchange-rate arrangement (fixed/pegged vs. floating).
- **Used in Chapter 5 for:** Macro leading-indicator architecture, rejecting single-metric or lagging-GDP triggers, and grounding EWS threshold calibration in the noise-to-signal trade-off.

### `E-CH05-02` — Country Risk Premium (CRP), Sovereign Spreads & Company-Specific Exposure ($\lambda$)
- **Citation:** Damodaran, A. (NYU Stern School of Business). *Country Risk: Determinants, Measures and Implications* / Valuation Lecture Series (Session 5: Country Risk Premiums & Lambda Approach).
- **Primary URL:** `https://pages.stern.nyu.edu/~adamodar/podcasts/valspr22/session5slides.pdf`
- **Key Verified Findings:**
  - **Estimating Sovereign Default Spread:** Three primary market-based methods—(1) USD-denominated sovereign bond spread over a risk-free benchmark, (2) 10-year sovereign CDS spread adjusted for US CDS, or (3) local-currency sovereign rating default spread.
  - **Volatility-Adjusted Country Equity Risk Premium:**
    $$\text{CRP} = \text{Sovereign Default Spread} \times \frac{\sigma_{\text{Country Equity} } }{\sigma_{\text{Country Bond} } }$$
    Total Equity Risk Premium = Mature Market ERP + CRP.
  - **Company-Level Exposure ($\lambda$ — Operation-Based, Not Headquarters-Based):**
    $$E(\text{Return}) = R_f + \beta(\text{Mature Market ERP}) + \lambda(\text{CRP})$$
    A revenue-based proxy is $\lambda = (\% \text{ domestic revenue}_{\text{firm} }) / (\% \text{ domestic revenue}_{\text{average firm} })$.
  - **Empirical Illustration from Source:** Both headquartered in India, Tata Motors (91% domestic revenue $\rightarrow \lambda = 1.14$) carries vastly higher Indian country-risk exposure than Tata Consultancy Services (TCS, 7.62% domestic revenue $\rightarrow \lambda = 0.09$).
  - **Physical Production Nuance:** Even when revenues are exported, immovable physical production facilities (mines, factories, regulated concessions) located inside a country still expose the firm to domestic sovereign, tax, and operational risk.
- **Evidence Boundary:** Revenue-based $\lambda$ is a tractable first-order approximation; advisors must adjust it for physical asset immobility, FX-denominated debt mismatch, and local regulatory/licensing dependency.
- **Used in Chapter 5 for:** Translating country macro risk into Layer 2 deterministic WACC/CRP valuation parameters and refuting the "headquarters fallacy."

### `E-CH05-03` — Industry Structure, Competitive Forces & Pricing Power
- **Citation:** Porter, M. E. (January 2008, updating 1979). *The Five Competitive Forces That Shape Strategy*. Harvard Business Review, pp. 78–93.
- **Primary URLs:**
  - `https://public.dhe.ibm.com/software/data/sw-library/cognos/pdfs/articles/art_the_five_competitive_forces_that_shape_strategy.pdf`
  - `https://www.isc.hbs.edu/strategy/business-strategy/Pages/the-five-forces.aspx`
- **Key Verified Findings:**
  - Industry profitability and pricing power are governed by **five structural forces**: (1) **Threat of New Entrants** (shaped by scale economies, switching costs, distribution access, and government/regulatory restrictions), (2) **Bargaining Power of Suppliers**, (3) **Bargaining Power of Buyers**, (4) **Threat of Substitutes**, and (5) **Rivalry Among Existing Competitors**.
  - **Rivalry Dynamics:** Competition is fiercest when fixed costs are high, industry growth is slow, products are undifferentiated, and exit barriers are high; **price rivalry** is zero-sum (transferring value to buyers), whereas non-price differentiation can be positive-sum.
  - **Dynamic Structure:** Industry structure is not static—regulatory shifts, technology, and new entrants alter force intensity over time; high industry growth alone does not guarantee profitability if entry barriers are low or buyer power is high.
- **Evidence Boundary:** Qualitative structural framework; must be translated into measurable microeconomic proxies (gross margin stability, input-cost pass-through lag, customer concentration, switching costs) before entering Layer 2 quantitative stress tests.
- **Used in Chapter 5 for:** Explaining why identical macro shocks (e.g., FX depreciation or input inflation) expand margins for some firms while crushing others, and mapping microeconomic variables into AI-IDSS.

### `E-CH05-04` — Cross-Chapter Architecture & Data Foundations (Reused)
- **Citations:**
  - BCBS 239 (Jan 2013) — Timeliness, accuracy, and lineage for risk-data aggregation (`research/evidence/chapter-04-evidence.md`, `E-CH04-01`).
  - Gao et al. (2023) PAL (`arXiv:2211.10435`) — Offloading arithmetic and quantitative valuation shocks to deterministic code rather than LLM token prediction (`research/evidence/chapter-03-evidence.md`, `E-CH03-02`).
- **Used in Chapter 5 for:** Grounding the **Macro-Micro Signal Transmission Matrix** across Layer 1 (freshness SLAs), Layer 2 (deterministic CRP/WACC/margin shock engine), and Layer 3 (calibrated EWS alerts).

### `E-CH05-05` — Priority Intelligence Requirements (PIRs) & Scenario Planning
- **Citations:**
  - Joint Chiefs of Staff, *Joint Publication (JP) 2-0: Joint Intelligence* (2013 / 2022) — defines Priority Intelligence Requirements (PIRs) tied directly to executive decision points so scarce collection focuses on decision-changing indicators.
  - Schoemaker, P. J. H. (1995). *Scenario Planning: A Tool for Strategic Thinking*. *Sloan Management Review*, 36(2):25–40 (Semantic Scholar Corpus ID `53976967`).
- **Key Verified Findings:** Effective scenario planning separates *predetermined elements* (e.g., debt maturity walls, demographics) from *critical uncertainties* (e.g., FX regime stability, tariff policy) to construct 3–4 internally consistent, bounded futures rather than naive single-variable variations.
- **Evidence Boundary:** Scenarios map structural coherence, not exact forecast probabilities; pair with Layer 2 break-point stress testing.
- **Used in Chapter 5 for:** Structuring macro-micro intelligence collection (PIRs) and regional scenario axes before underwriting.

### `E-CH05-06` — System Dynamics Feedback Loops & Strategic Interaction
- **Citations:**
  - Sterman, J. D. (2000). *Business Dynamics: Systems Thinking and Modeling for a Complex World*. McGraw-Hill.
  - Meadows, D. H. (2008). *Thinking in Systems: A Primer*. Chelsea Green Publishing.
  - Schelling, T. C. (1960). *The Strategy of Conflict*. Harvard University Press (ISBN `978-0674840317`).
- **Key Verified Findings:** Complex economic systems exhibit **reinforcing and balancing feedback loops**, **stock-and-flow accumulations**, **information/perception delays**, and **policy resistance**; strategic actors (rivals, regulators, sovereigns) adjust behavior in response to credible commitments and incentives rather than remaining passive.
- **Evidence Boundary:** Used strictly as a qualitative causal-loop and incentive-mapping lens to parameterize Layer 2 joint stress cases—not as uncalibrated differential-equation simulations.
- **Used in Chapter 5 for:** Mapping reinforcing FX–rate–credit–demand spirals and rival/regulatory strategic responses.

---

## 2. Explicit Unknowns & Boundaries

1. **Optimal EWS Threshold Percentiles by Asian Country (`Unknown`):** No universal percentile threshold fits every Asian economy (e.g., managed-float SGD, floating JPY/KRW, managed IDR/PHP/VND, pegged HKD). *How your office can know it:* backtest candidate composite thresholds against 10–15 years of historical local drawdowns and calibrate acceptable false-alarm rates with the Regional Director.
2. **Exact Pass-Through Elasticity for Private Unlisted Portfolio Companies (`Unknown`):** Public sector averages rarely capture private-company pricing power or informal rebate structures. *How your office can know it:* track quarterly realized ASP vs. unit COGS changes over the last 8 quarters in portfolio reporting (Ch. 7) to estimate empirical pass-through lag.
3. **Real-Time Policy & Regulatory Intervention Timing (`Unknown`):** Central-bank FX interventions, export bans, or capital controls are discrete political-economy events that cannot be predicted deterministically from historical macro series alone; AI-IDSS should monitor policy-signal indicators (reserves drawdowns, regulatory draft notices) as triggers for human review rather than automated forecasts.
