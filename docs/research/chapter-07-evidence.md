# Evidence Review — Chapter 7: Portfolio Management, Value Creation, Restructuring & Exit (Post-Investment)

> **ADR 0004 Chapter Mapping:** Backs **Chapter 5** (Part II — *CORE*; migrated from Legacy Ch. 7). Preserved filename & `E-CH07-xx` IDs per ADR 0004.

- **Target chapter:** Chapter 7 (Part III — Core Business: Macro-Micro Economics & Investment Mechanics in Asia)
- **Reviewer:** Book OS Research & Evidence Pass
- **Verification date:** December 22, 2026
- **Scope:** Authoritative peer-reviewed finance and corporate-distress scholarship governing post-investment value creation, solvency early warning, downside portfolio correlation, and cyclical exit dynamics.

---

## 1. Evidence Registry

### `E-CH07-01` — Three Pillars of Post-Investment Value Creation & Exit Cyclicality (Kaplan & Strömberg, 2009)
- **Citation:** Kaplan, S. N. (University of Chicago Booth School of Business) & Strömberg, P. (Stockholm School of Economics / SIFR) (Winter 2009). *Leveraged Buyouts and Private Equity*. Journal of Economic Perspectives, Vol. 23, No. 1, pp. 121–146.
- **Primary URL:** `https://leeds-faculty.colorado.edu/bhagat/lbo-private-equity.pdf`
- **Key Verified Findings:**
  - Classifies active post-investment ownership practices into **three distinct value-creation mechanisms ("engineering")**:
    1. **Financial Engineering:** Disciplined leverage reduces free-cash-flow dissipation (Jensen, 1986) by forcing cash discipline—but excessive debt creates payment inflexibility that raises the probability of **costly financial distress**.
    2. **Governance Engineering:** Concentrated ownership, active boards, and high-powered performance-based equity incentives align management with long-term value creation.
    3. **Operational Engineering:** Applying dedicated industry and operating expertise directly to revenue growth, margin expansion, and capital efficiency—moving beyond pure balance-sheet leverage.
  - **Exit & Cycle Risk:** Private equity activity and fund returns experience recurring **boom-and-bust cycles** linked to interest rates, credit availability, and fundraising inflows—meaning exit windows and exit multiples are cyclical rather than guaranteed.
- **Evidence Boundary:** Empirical sample focuses primarily on majority-control buyouts; minority public-equity or minority growth stakes have weaker direct governance/operational levers and rely more heavily on thesis-invalidation and position-sizing rules.
- **Used in Chapter 7 for:** Structuring the post-investment value-creation attribution framework and grounding exit-timing cyclicality.

### `E-CH07-02` — Corporate Financial Distress Prediction & Emerging Market Score (Altman, 1968; 2005)
- **Citations:**
  - Altman, E. I. (NYU Stern School of Business) (1968). *Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy*. *Journal of Finance*, Vol. 23, No. 4, pp. 589–609.
  - Altman, E. I. (2005). *An Emerging Market Credit Scoring System for Corporate Bonds*. *Emerging Markets Review*, Vol. 6, No. 4, pp. 311–323 (`doi:10.1016/j.ememar.2005.09.007`).
  - Jensen, M. C. (1986). *Agency Costs of Free Cash Flow, Corporate Finance, and Takeovers*. *American Economic Review*, Vol. 76, No. 2, pp. 323–329 (`https://www.jstor.org/stable/1818789`).
- **Key Verified Findings:**
  - Altman's four-variable non-manufacturing / emerging-market formulation aggregates **working capital / total assets ($X_1$)**, **retained earnings / total assets ($X_2$)**, **EBIT / total assets ($X_3$)**, and **book value of equity / total liabilities ($X_4$)**.
  - **Standard $Z''$ vs. Emerging Market Score (EMS) Scale:** Without the constant ($Z'' = 6.56X_1 + 3.26X_2 + 6.72X_3 + 1.05X_4$), zones are Safe $> 2.60$, Gray $1.10$–$2.60$, Distress $< 1.10$. With Altman's $+3.25$ Emerging Market bond-equivalent intercept ($\text{EMS} = 3.25 + 6.56X_1 + 3.26X_2 + 6.72X_3 + 1.05X_4$), equivalent zones shift by $+3.25$ to Safe $> 5.85$ (investment-grade BBB and above), Gray $4.35$–$5.85$, and Distress $< 4.35$ (with $0$ approximating default rating D). Layer 2 implementations must never mix the unshifted formula with shifted thresholds or vice versa.
  - **Governance Warning:** Financial-statement ratios are backward-looking and vulnerable to accounting distortion under acute distress; therefore, composite solvency scores must be paired with **higher-frequency operational cash-flow and working-capital telemetry** (receivables aging, payables stretch, cash runway).
- **Evidence Boundary:** Z-Score thresholds are statistical screening zones, not deterministic bankruptcy dates; sector structure (e.g., banks/financials vs. industrial firms) requires sector-appropriate solvency metrics.
- **Used in Chapter 7 for:** Grounding composite financial-distress early warning and out-of-court restructuring triage in Layer 2.

### `E-CH07-03` — Asymmetric Downside Correlation in Bear Markets (Longin & Solnik, 2001)
- **Citation:** Longin, F. (ESSEC / CEPR) & Solnik, B. (HKUST) (April 2001). *Extreme Correlation of International Equity Markets*. Journal of Finance, Vol. 56, No. 2, pp. 649–676. DOI: `10.1111/0022-1082.00340`.
- **Primary URLs:**
  - `https://www.longin.fr/Recherche_Publications/Articles_pdf/Longin_Solnik_Extreme_corelation_of_international_equity_market.pdf`
  - `https://ideas.repec.org/a/bla/jfinan/v56y2001i2p649-676.html`
- **Key Verified Findings:**
  - Using extreme value theory across international equity markets (including Japan/Asia-US pairs), Longin & Solnik empirically reject multivariate normality in the **negative tail** (while not rejecting it in the positive tail).
  - **Core Discovery:** Cross-market correlation is driven not by volatility per se, but by **market trend**—**conditional correlation increases sharply in bear markets, but not in bull markets**.
- **Evidence Boundary:** Estimated on public international equity markets; in private portfolios, smoothed quarterly NAVs mask underlying economic correlation until liquidity or refinancing stress hits simultaneously across holdings.
- **Used in Chapter 7 for:** Refuting "single-company silo monitoring" and justifying portfolio-wide stress aggregation across shared FX, rate, and sector exposures.

### `E-CH07-04` — Prospect Theory, Portfolio Risk Budgeting (CVaR / Black-Litterman) & Restructuring Bargaining
- **Citations:**
  - Kahneman, D., & Tversky, A. (1979). *Prospect Theory: An Analysis of Decision under Risk*. *Econometrica*, 47(2):263–291 (`doi:10.2307/1914185`).
  - Markowitz, H. (1952). *Portfolio Selection*. *Journal of Finance*, 7(1):77–91 (`doi:10.1111/j.1540-6261.1952.tb01525.x`); Black, F., & Litterman, R. (1992). *Global Portfolio Optimization*. *Financial Analysts Journal*, 48(5):28–43 (`doi:10.2469/faj.v48.n5.28`).
  - Rockafellar, R. T., & Uryasev, S. (2000). *Optimization of Conditional Value-at-Risk*. *Journal of Risk*, 2(3):21–41 (`doi:10.21314/JOR.2000.038`); Kelly, J. L. Jr. (1956). *A New Interpretation of Information Rate*. *Bell System Technical Journal*, 35(4):917–926 (`doi:10.1002/j.1538-7305.1956.tb03809.x`).
  - Schelling, T. C. (1960). *The Strategy of Conflict*. Harvard University Press (ISBN `978-0674840317`).
- **Key Verified Findings:**
  - **Loss-Domain Risk Seeking:** Under Prospect Theory, decision-makers become risk-seeking when facing unrealized losses—explaining why committees inject rescue capital into broken business models rather than realizing a markdown.
  - **Tail-Risk & Estimation-Error Discipline:** Unconstrained mean-variance optimization amplifies return-estimation error; Black-Litterman anchors investor views to market equilibrium, Conditional Value-at-Risk (CVaR) measures expected tail loss coherently, and full Kelly sizing is overly volatile under parameter uncertainty (requiring fractional sizing/caps).
  - **Bargaining & Holdout Games:** Out-of-court workouts depend on credible commitments, outside liquidation options, and managing minority-creditor holdouts.
- **Used in Chapter 7 for:** Diagnosing zombie-asset drift, horizontal portfolio risk budgeting, and distressed restructuring bargaining.

### `E-CH07-05` — Cross-Chapter Anchors (Reused)
- **Citations:** BCBS 239 timeliness & lineage (`E-CH04-01`), Kaminsky–Lizondo–Reinhart macro EWS (`E-CH05-01`), Damodaran CRP/$\lambda$ (`E-CH05-02`), Sterman stock-and-flow dynamics (`E-CH05-06`), ILPA DPI/RVPI reporting (`E-CH06-02`), and Merton credit asymmetry (`E-CH06-03`).

---

## 2. Explicit Unknowns & Boundaries

1. **Country-Specific Asian Insolvency & Restructuring Statutes (`Unknown`):** Out-of-court workout timelines, creditor priority, and court-supervised restructuring (e.g., Indonesia PKPU, Singapore IRDA, Hong Kong schemes of arrangement, Japan Civil Rehabilitation) vary materially by jurisdiction. *How your office can know it:* engage local restructuring counsel the moment an asset enters the *Gray / Watch* zone—never wait for a payment default.
2. **Exact Exit-Window Timing Across Capital Markets (`Unknown`):** IPO and strategic-M&A liquidity windows depend on external macro and credit-market cycles (`E-CH07-01`). *How your office can know it:* maintain continuous **exit-readiness** (clean audits, governance, documented KPI track record) so the organization can execute opportunistically when market windows open rather than being forced to sell in a trough.
3. **Portfolio Company CFO Data Latency & Reporting Integrity (`Unknown`):** Unlisted mid-cap firms across Asia often run fragmented ERPs with manual monthly closes. *How your office can know it:* negotiate standardized monthly cash-flow and working-capital reporting covenants *before closing* (Ch. 6) and audit raw bank-balance reconciliations quarterly.
