# Chapter 4: Investment Economics, Deal Sourcing & Underwriting (Pre-Investment)

> **Status:** v3.0 (v2.0 Academic Deepening — [ADR 0003](/decisions/0003-v2-academic-and-decision-science-deepening): adds Merton Structural Credit Asymmetry, Real Options, Winner's Curse & Adverse Selection, Reference Class Forecasting, Tornado Drivers & Non-Financial Scorecard) | **Part II — Strategic, Investment & Risk Intelligence** | **Class:** **CORE**

---

## 1. Executive Snapshot

- **Core Question:** How does an investment organization source, screen, underwrite, and structure deals—and how should AI-IDSS support each pre-investment stage without corrupting valuation discipline?
- **Core Mechanism:** Pre-investment is a progressive **uncertainty-reduction funnel**. Early stages (*sourcing and screening*) optimize **recall** across a wide deal universe; late stages (*due diligence, underwriting, and structuring*) optimize **downside precision** and capital preservation. Using the 3-Layer Executive Mental Model (Ch. 1; detailed in ENABLER Ch. 9–10), an AI-IDSS accelerates document triage and cross-source contradiction hunting (Layer 1 governed feeds + Layer 2 cited retrieval), while **valuation math remains strictly deterministic** (Layer 2) and **capital commitment remains human-owned** at the Investment Committee (IC) gate (Ch. 11).
- **Executive Takeaway:** Never let an AI-IDSS blur *screening scores* with *underwriting approval*. Advisors must audit four evergreen pillars before any IC vote: (1) **cash conversion & working-capital integrity** (adjusted EBITDA vs. real free cash flow), (2) **terminal-value reinvestment discipline** ($\text{RR} = g / \text{ROIC}$), (3) **return triangulation** (Gross vs. Net IRR, MOIC/TVPI, and DPI, adjusted for subscription lines), and (4) **downside coverage floor** (DSCR under rate and FX stress).

::: tip Evidence Boundary
DCF terminal-value reinvestment mechanics are grounded in Damodaran (NYU Stern, `E-CH06-01`); private-market return triangulation (IRR, TVPI/MOIC, DPI, RVPI) and subscription-line distortion rules are grounded in ILPA Reporting Standards and Principles 3.0 (`E-CH06-02`); structural credit payoff asymmetry and coverage-before-leverage mechanics are grounded in Merton (1974, *Journal of Finance*, `E-CH06-03`); real options, competitive auctions/winner's curse, adverse selection, and reference class forecasting are grounded in Dixit & Pindyck (1994), Milgrom & Weber (1982), Thaler (1988), Akerlof (1970), Jensen & Meckling (1976), Kahneman & Lovallo (1993), and Flyvbjerg (2006) (`E-CH06-04`). Firm-specific hurdle rates, undisclosed off-book liabilities, and local-court collateral enforceability are flagged as `Unknown` and require mandate-specific and legal verification.
:::

---

## 2. The Evergreen Pre-Investment Radar: What You Must Watch

Market cycles and sector fashions change; the **structural pre-investment questions** an advisor must verify before committing capital do not. Use this time-independent radar to audit any deal memo or AI-assisted underwriting pack:

| Pre-Investment Lens | What You Must Watch (Time-Independent) | Red Flag (Stress / Distortion Signal) | AI-IDSS Layer & Guardrail |
|---|---|---|---|
| **Mandate & Strategic Fit** | Asset class (public equity, PE/growth, credit/infra), ticket size, holding horizon, currency, governance rights | Style drift (e.g., taking equity-like risk for credit-like upside) | Layer 2 hard IPS filter (rejects out-of-mandate deals before diligence spend) |
| **Quality of Earnings & Cash Conversion** | Recurring revenue vs. one-offs, adjusted EBITDA add-backs, maintenance capex, normalized Net Working Capital (NWC) | Heavy "adjusted EBITDA" add-backs, weak Operating Cash Flow, or pre-close payables stretching | Layer 1–2 RAG extracts footnotes & add-backs; deterministic Layer 2 computes FCF & NWC peg |
| **Intrinsic Valuation Sanity (DCF)** | Reinvestment Rate ($\text{RR} = g / \text{ROIC}$), terminal growth vs. economy, currency-consistent WACC/$\lambda$ (Ch. 3) | Terminal value > 75–80% of EV driven by high perpetual $g$ with minimal capex | Deterministic Layer 2 enforces $\text{RR} = g / \text{ROIC}$ and flags currency mismatch |
| **Return Triangulation** | Gross vs. Net IRR paired with MOIC/TVPI, DPI, holding period, and with/without subscription-line impact | High headline IRR driven by short duration, leverage, or credit-line timing rather than value creation | Layer 2 calculates unlevered & levered IRR, MOIC, and holding-period sensitivity together |
| **Downside & Credit Floor** | DSCR (including principal amortization), ICR, Net Debt / EBITDA, seniority, collateral break-point | Base case looks healthy, but +200 bps rate or -15% revenue shock pushes DSCR below 1.0x | Layer 2 runs mandatory downside stress grid using Ch. 3 macro/FX shock inputs |
| **Governance & VDR Integrity** | Related-party transactions, off-book guarantees, minority protections, VDR document completeness | Contradictions between management pitch deck and audited footnotes; missing contracts | Layer 1 ACL/MNPI isolation (Ch. 10) + Layer 2 contradiction search + human legal diligence |

---

## 3. The Pre-Investment Value Chain & Asset-Class Economics

### 3.1 Screening vs. Underwriting: Opposite Error Tolerances
A frequent source of friction between Data/AI teams and Investment teams is treating the entire pre-investment pipeline as one uniform "deal scoring" problem. In reality, the five pre-investment stages have opposite error tolerances:

```mermaid
flowchart LR
    S1["1. Deal Sourcing<br/>(Wide Funnel)"] --> S2["2. Initial Screening<br/>(Optimize Recall)"]
    S2 --> S3["3. Deep Due Diligence<br/>(Commercial, Financial, Legal)"]
    S3 --> S4["4. IC Underwriting & Pricing<br/>(Optimize Downside Precision)"]
    S4 --> S5["5. Structuring & Signing<br/>(Covenants, Reps, Closing)"]
```

1. **Deal Sourcing:** Identifying opportunities via proprietary networks, banks, brokers, or systematic market/data scans. *Goal:* high coverage without missing mandate-aligned assets.
2. **Initial Screening (Optimize Recall):** Rapidly filtering hundreds of teasers or listed tickers down to a shortlist using Investment Policy Statement (IPS) rules, basic unit economics, and country-risk filters (Ch. 3). Missing a good deal is tolerable; wasting 6 weeks of diligence on an uninvestable deal is costly.
3. **Deep Due Diligence (DD):** Parallel verification across **Commercial DD** (Porter Five Forces, customer checks, Ch. 3), **Financial / Quality-of-Earnings (QoE) DD** (cash conversion, working-capital normalization, normalized EBITDA), and **Legal / Tax / Governance DD** (licenses, related parties, title, environmental/regulatory compliance).
4. **IC Underwriting & Pricing (Optimize Downside Precision):** Synthesizing diligence into an intrinsic valuation, downside stress case, and risk-adjusted return decision. Here, a **false positive** (approving a bad deal) causes permanent capital loss.
5. **Structuring & Signing:** Translating underwriting risks into legal protections—valuation adjustments (earn-outs, NWC pegs), debt covenants (DSCR/leverage floors), governance rights (board seats, veto rights), and conditions precedent.

### 3.2 How Core Economics Differ Across Asset Classes
An advisor must tailor AI-IDSS workflows to the asset class being underwritten—because the primary return engine and information boundary differ fundamentally:

| Asset Class | Primary Return Engine | Information & Control Boundary | Core Underwriting Metrics | Primary AI-IDSS Edge |
|---|---|---|---|---|
| **Public Equities** | Earnings compounding, valuation re-rating, dividends | Public filings only (strict MNPI wall); minority liquid stake | DCF/WACC, P/E, EV/EBITDA, ROIC, Time-Weighted Return (TWR) | High-speed earnings/transcript synthesis, peer-comp anomaly detection, macro $\lambda$ screening |
| **Private Equity / Growth** | Revenue growth, margin expansion, operational value creation, capital structure | Deep Virtual Data Room (VDR); board seat or control rights | DCF + Exit Multiples, Net IRR, MOIC/TVPI, DPI, FCF conversion | VDR contradiction hunting, footnote/contract extraction, deterministic scenario grids |
| **Private Credit / Infrastructure** | Contractual coupon/yield + principal preservation (capped upside, asymmetric downside) | VDR + security/collateral package + maintenance covenants | DSCR, ICR, Net Debt/EBITDA, CFADS, collateral recovery floor | Covenant-clause extraction, automated floating-rate & FX debt-service break-point testing |

::: warning Red Flag — The Screening-as-Underwriting Fallacy
If a team feeds a teaser deck into an LLM and asks for an *"Investment Score (1–10) and Invest/Pass Recommendation,"* stop the workflow. Screening tools triage *attention*; they never underwrite *capital*. Only verified primary financial statements, deterministic stress models, and independent diligence can support an IC vote.
:::

---

## 4. Core Valuation & Return Mechanics (What AI Must Calculate Deterministically)

Per Chapter 9 (`E-CH03-02`), LLMs must never compute financial valuation or return metrics via token prediction. All four engines below belong strictly in **Layer 2 deterministic code or audited spreadsheet templates**, while LLMs/RAG assist only with extracting inputs and surfacing assumptions.

### 4.1 Intrinsic Valuation (DCF) & Terminal Value Discipline
Discounted Cash Flow (DCF) values an operating asset as the present value of its expected future cash flows discounted at its risk-adjusted cost of capital (inheriting the currency-consistent WACC, CRP, and company-specific $\lambda$ from Ch. 3).

Because forecast periods are finite (typically 5–10 years), a large share of DCF value sits in the **Terminal Value (TV)**. **Aswath Damodaran (`E-CH06-01`)** states the core executive audit rule: **"Terminal value is not an ATM."** Perpetual growth ($g$) is never free—it requires reinvesting a proportional share of operating profit ($\text{Reinvestment Rate} = g / \text{ROIC}$). If a deal model assumes 5% perpetual growth with minimal capex, or assumes perpetual growth above the economy's long-run nominal growth rate, it fabricates value out of thin air.

**Executive Audit Check:** Always verify two outputs from the deterministic Layer 2 model: (1) what percentage of Enterprise Value comes from Terminal Value (flag above 75–80%), and (2) whether the implied terminal ROIC matches the industry's Five Forces moat (Ch. 3).

### 4.2 Relative Valuation (Multiples) — Useful Cross-Check, Dangerous Crutch
Trading comparables (EV/EBITDA, P/E, P/B) and precedent M&A transactions show what the market is currently paying for similar assets. However, multiples are shorthand for underlying cash-flow fundamentals:
- Two companies in the same Asian sector can legitimately trade at very different EV/EBITDA multiples because of differences in **ROIC, capex intensity, tax rate, country $\lambda$ (Ch. 3), or governance discount**.
- **Underwriting rule:** Never justify an acquisition purely on *"multiple expansion at exit"* (assuming you will sell at a higher multiple than you bought without operational improvement).

### 4.3 Equity Return Triangulation: Gross vs. Net IRR, MOIC/TVPI & DPI
In private equity, growth equity, and infrastructure, **ILPA Reporting Standards (`E-CH06-02`)** emphasize that no single return metric tells the full story:

| Metric (`E-CH06-02`) | What It Measures | Blind Spot if Read Alone |
|---|---|---|
| **Net IRR** | Money-weighted annualized return net of all fees, expenses, and carried interest (captures cash-flow timing) | Can be inflated by early small realizations, short holding periods, or **subscription credit lines** delaying capital calls |
| **MOIC / TVPI** | Total capital multiple ($\text{Total Value} / \text{Paid-In Capital} = \text{DPI} + \text{RVPI}$) | Ignores holding period (a 2.0x over 3 years vs. 7 years represents vastly different compounding) |
| **DPI** | Realized cash actually distributed back to investors | Naturally low early in a fund's life; in mature funds, low DPI flags exit blockage |
| **RVPI** | Unrealized residual fair value of remaining holdings | Paper valuation exposed to mark-to-model discretion and exit-market regime risk |

**Two Mandatory ILPA Checks (`Evidence`, `E-CH06-02`):**
1. **Gross vs. Net Separation:** Deal-level *Gross* IRR/MOIC excludes management fees, fund expenses, and carried interest; always demand *Net* investor-level metrics alongside Gross figures when evaluating track records or fund commitments.
2. **Subscription-Line Distortion:** Delaying LP capital calls with fund-level credit lines mechanically boosts early reported IRR (ILPA cites an empirical analysis of 498 funds showing a median **+206 bps** IRR boost by year 3 for funds with $\text{TVPI} > 1.0\times$) without creating a single dollar of extra operational value. Always require **Net IRR and Net TVPI both with and without subscription-line impact**.

### 4.4 Structural Credit Asymmetry & Downside Underwriting: Cash Conversion, NWC & Coverage Before Leverage
Even in equity deals, thinking like a senior lender protects against permanent capital loss. **Robert Merton's (1974) structural credit model** (`E-CH06-03`) establishes why credit underwriting is fundamentally asymmetric: corporate debt is economically equivalent to risk-free debt minus a **put option on the firm's assets** written to equity holders. Lenders earn capped contractual coupon upside while absorbing full downside loss if enterprise value falls below the debt threshold. Consequently:
- **Cash Conversion & Working-Capital Integrity:** Adjusted EBITDA is not cash. Lenders strip out unfinanced maintenance capex, cash taxes, and working-capital swings to measure real cash available for debt service (CFADS). In M&A, always verify **Normalized Net Working Capital (NWC Peg)**—sellers sometimes stretch supplier payables or accelerate receivables just before closing to artificially inflate closing cash.
- **DSCR vs. ICR:** Unlike Interest Coverage (ICR), the **Debt Service Coverage Ratio (DSCR)** tests whether actual cash available for debt service (after unfinanced maintenance capex and cash taxes) covers **both cash interest and scheduled principal amortization** (`E-CH06-03`). A borrower can pass an ICR check while still defaulting on principal repayment.
- **Coverage Fails Before Leverage Under Rate Shocks (`E-CH06-03`):** When floating interest rates rise (Ch. 3), a borrower's balance-sheet leverage ($\text{Net Debt} / \text{EBITDA}$) looks unchanged while **DSCR and ICR compress immediately**. Every Layer 2 underwriting engine must therefore run a **Tornado sensitivity ranking** (Borgonovo & Plischke, 2016, `E-CH03-05`) followed by a joint **revenue + rate + FX shock grid** to find the exact break-point where $\text{DSCR} < 1.0\times$.

::: details Optional Mathematical Audit Reference (Layer 2 Underwriting Formulas — Ch. 4)
*For analysts, credit officers, and IT/vendor validators auditing Layer 2 deterministic calculations (`E-CH06-01`, `E-CH06-03`):*
- **Damodaran Terminal Value & Reinvestment Constraint:**
  $$\text{Terminal Value}_n = \frac{\text{EBIT}_{n+1}(1 - t)(1 - \text{RR})}{\text{WACC} - g}, \qquad \text{RR} = \frac{g}{\text{ROIC} }$$
  *Assumptions & Limits:* Requires $\text{WACC} > g$ and perpetual $g$ capped at or below long-run nominal economic growth; terminal $\text{ROIC}$ above $\text{WACC}$ must be justified by durable Five Forces barriers (Ch. 3).
- **Debt Service Coverage Ratio (DSCR):**
  $$\text{DSCR} = \frac{\text{EBITDA} - \text{Unfinanced Maintenance CapEx} - \text{Cash Taxes} }{\text{Cash Interest} + \text{Scheduled Principal Amortization} }$$
  *Audit Guardrail:* Reconcile numerator to actual cash flow available for debt service (CFADS) and verify no double-hedging or omitted bullet/amortizing principal tranches.
:::

### 4.5 Four Underwriting Discipline Shields (Real Options, Auctions, Adverse Selection & Base Rates)
Standard DCF spreadsheets miss four structural realities of Asian capital markets (`E-CH06-04`):

1. **Reference Class Forecasting (*Outside View* — Kahneman & Lovallo, 1993; Flyvbjerg, 2006):** Deal teams naturally adopt an *inside view* anchored in management's bottom-up hockey stick. Before accepting projected capex timelines, ramp-up margins, or exit multiples, pull the **Layer 1 Reference-Class Store (Ch. 10)** distribution of comparable regional projects and require explicit evidence for any assumption exceeding the historical median.
2. **Real Options & Contractual Staged Commitment (Dixit & Pindyck, 1994):** When capital outlays are irreversible and uncertainty is high, structuring **contractual staged tranches, conditions precedent (CPs), or abandonment/put rights** creates tangible economic value by preserving the right to wait for VoI resolution (Ch. 2). *Strict guardrail:* never let a deal team attach an unpriced "strategic option value" plug to justify overpaying in an illiquid deal—real options count only when written into enforceable deal terms.
3. **Competitive Auctions & The Winner's Curse (Milgrom & Weber, 1982; Thaler, 1988):** In competitive Asian M&A and infrastructure auctions, winning selects the bidder with the most upward-biased valuation error. Underwriting models must explicitly **shade bids downward** as bidder count and valuation uncertainty rise, and lock a pre-auction walk-away price before competitive momentum takes over.
4. **Adverse Selection & Agency Screening (Akerlof, 1970; Jensen & Meckling, 1976):** Sellers and local promoters systematically hold private information about customer churn, deferred capex, or related-party leakage. Rather than relying solely on narrative assurances in a VDR, convert suspected information asymmetries into **contractual screening devices**—earn-outs, escrow holdbacks, NWC pegs, arm's-length related-party covenants, and independent audit conditions.

### 4.6 Structured Non-Financial & Strategic Impact Scorecard
To ensure non-financial implications are evaluated systematically alongside Layer 2 DCF/DSCR outputs (rather than buried as ad-hoc caveats), score every Gate Tier 2/3 deal qualitatively (*Strong / Adequate / Fragile / Unknown*) across five dimensions:
1. **Strategic Optionality & Real-Option Value:** Does the deal unlock staged expansion or asymmetric downside protection?
2. **Regulatory & Political Durability:** Exposure to licensing renewals, price caps, or cross-border policy shifts (Ch. 3).
3. **Governance & Promoter Integrity:** Related-party transparency, minority veto rights, and alignment of incentives.
4. **Portfolio Synergy & Concentration Impact:** Does it diversify or compound existing regional FX/sector/guarantor concentrations (Ch. 5)?
5. **Execution & Organizational Bandwidth:** Management and advisor capacity required post-close to deliver the value-creation plan.

---

## 5. AI-IDSS Pre-Investment Capability & Guardrail Matrix

Where does AI-IDSS genuinely create an edge in pre-investment, and where does it introduce unacceptable risk?

| Pre-Investment Stage | Safe High-Value AI-IDSS Role (Layer 1–2) | Strictly Deterministic / Human-Owned Boundary | Mandatory Governance Gate |
|---|---|---|---|
| **1. Sourcing & Screening** | Ingest market filings, news, and teasers; map sector/geography against IPS filters; cluster peer comps | Final shortlist judgment and relationship sourcing | IPS rule check; no autonomous outreach |
| **2. VDR Triage & Diligence** | Index Virtual Data Room (VDR) with citations; hunt contradictions between management deck, audited footnotes, and contracts (Ch. 9 RAG) | Verifying off-book liabilities, promoter integrity, site visits, and legal enforceability | **Strict Deal-Level ACL & MNPI Isolation** (Ch. 10 — never mix VDR files across deals or external public LLMs) |
| **3. Valuation & Stress Testing** | Extract historical line items into structured tables (with page-level provenance) | **All DCF, WACC/$\lambda$, Terminal Value ($\text{RR}=g/\text{ROIC}$), IRR/MOIC, and DSCR math** in deterministic code/templates | Automated sanity checks (currency match, TV % of EV, DSCR downside floor) |
| **4. IC Memo & Structuring** | Draft structured first-pass IC memo sections tagged with *Fact / Assumption / Inference / Unknown* (Ch. 2, Ch. 6) | Pricing approval, covenant negotiation, legal terms, and final Invest / Pass vote | **Gate Tier 3 IC HITL Gate** & logged **Decision Record** (Ch. 11) |

---

## 6. Composite Illustrative Scenario: The "28% IRR" Trap

> **Label:** *Composite Illustrative Scenario* (synthetic figures designed to illustrate pre-investment underwriting mechanics; not a live deal or empirical benchmark).

An Asian regional growth-equity team reviews a mid-sized logistics operator. The sell-side pitch deck and a naive LLM summary highlight **"28% Target IRR, 2.3x MOIC, and 22% EBITDA Margin."** When the Advisor runs the deal through a disciplined AI-IDSS workflow:

1. **Layer 1–2 RAG Contradiction Audit (VDR-Isolated):** Cross-referencing the pitch deck against the audited footnotes surfaces three buried facts:
   - *Fact (Audited Footnotes):* "Adjusted EBITDA" excludes recurring fleet maintenance leases and a major related-party warehouse contract renewing next year.
   - *Fact (Debt Schedule):* 40% of debt is floating-rate USD equipment financing against 100% local-currency freight revenue.
2. **Layer 2 Deterministic Sanity Check:**
   - Enforcing Damodaran's reinvestment rule ($\text{RR} = g / \text{ROIC}$) for the aggressive terminal growth assumption drops DCF Enterprise Value by **~24% (Illustrative)**.
   - Running the Ch. 3 macro shock (+10% local-currency depreciation + 150 bps rate hike) pushes projected **DSCR from 1.65x down to 0.94x (Illustrative)**—below the 1.0x survival floor—even though headline Net Debt / EBITDA barely moved.
3. **Advisor IC Framing (Ch. 2 & Ch. 6):** Rather than an outright blind pass or rubber-stamp approval, the Advisor presents two clear options to the IC: (a) **Re-price** the entry valuation to reflect true FCF conversion and require full FX hedging + NWC peg + related-party arm's-length lock-in as conditions precedent, or (b) **Pass**.

**Lesson:** AI-IDSS earned its keep not by generating a prettier pitch summary, but by surfacing **cash-conversion, terminal-value, and FX-coverage defects** before capital was locked in.

---

## 7. Trade-Offs, Failure Modes & The Strong Counterargument

### 7.1 Core Trade-Offs
- **Deal Speed vs. Diligence Depth:** Tightening underwriting gates slows turnaround in competitive auctions, but preventing one permanent capital impairment typically outweighs missing several marginal deals.
- **VDR Automation vs. Confidentiality Risk:** Feeding raw VDR documents into AI accelerates contradiction detection, but requires strict deal-level ACL isolation and zero-retention enterprise endpoints (Ch. 10).

### 7.2 High-Frequency Failure Modes
1. **Hockey-Stick Anchoring:** Letting an AI summarize management's 5-year revenue hockey stick without flagging unverified customer-acquisition or capacity assumptions.
2. **Terminal-Value Mirage:** Relying on aggressive perpetual growth or exit-multiple expansion to hit IC hurdle rates (`E-CH06-01`).
3. **IRR Tunnel Vision:** Judging a track record or deal solely on headline Gross IRR without checking Net IRR, MOIC, DPI, holding period, and credit-line distortion (`E-CH06-02`).
4. **VDR Contamination:** Uploading target MNPI into shared RAG indexes accessible to unauthorized teams (Ch. 10 violation).

### 7.3 The Strong Counterargument: "Strict Gates Make Us Lose Competitive Deals"
Deal partners often object: *"In competitive Asian M&A and private-credit auctions, sellers pick the fastest bidder. If we force every deal through deterministic reinvestment audits, macro stress grids, and contradiction checks, we will lose good assets to faster funds."*

**Our Response (`Judgment`):** Speed and discipline are not mutually exclusive when **AI-IDSS automates the mechanical friction**. Pre-wired Layer 2 valuation/DSCR templates and VDR contradiction indexing let a team run a full downside and QoE audit in *hours instead of weeks*. Where genuine unknowns remain under auction deadlines, the solution is not lowering underwriting standards—it is **pricing the unknown into deal structure** (escrows, earn-outs, tighter covenants, or walking away).

---

## 8. Advisor Action Protocol: 6-Step Pre-Investment Audit

Before any AI-assisted deal pack reaches the Investment Committee, run this 6-step check:

1. **Verify VDR Isolation & Provenance:** Confirm all target documents live in a deal-specific ACL sandbox (Ch. 10) and every extracted metric links back to an audited page or contract clause.
2. **Audit Cash Conversion & NWC:** Reconcile reported/adjusted EBITDA to real Free Cash Flow (after maintenance capex, cash taxes, and normalized working capital).
3. **Audit Terminal Value & Currency Match:** Verify $\text{RR} = g / \text{ROIC}$, check Terminal Value as a % of Enterprise Value, and confirm currency consistency with Ch. 3 WACC/$\lambda$.
4. **Triangulate Returns:** Require Gross & Net IRR, MOIC/TVPI, DPI (for funds/track records), and explicit disclosure of any subscription-line or leverage boost.
5. **Run the Downside Break-Point:** Stress-test DSCR and liquidity under simultaneous revenue, rate, and FX shocks (Ch. 3) to identify where coverage breaks below 1.0x.
6. **Flag Off-Model Unknowns:** Explicitly list non-quantifiable governance, related-party, and legal-enforceability risks for human IC judgment (Ch. 11).

---

## 9. Evidence Boundaries, Open Unknowns & Cross-References

### Open Unknowns (*And How Your Office Can Know Them*)
- **Mandate-Specific Hurdle Rates & Exclusions (`Unknown`):** Optimal IRR/MOIC floors and sector exclusions vary by investor mandate. *How to know it:* codify your Investment Policy Statement (IPS) into Layer 2 hard screening rules.
- **Undisclosed Off-Book Liabilities & Promoter Governance (`Unknown`):** VDRs rarely reveal informal guarantees or hidden related-party dependencies. *How to know it:* pair AI VDR contradiction hunting with independent local legal, tax, and on-the-ground channel checks.
- **Local Collateral & Insolvency Enforceability (`Unknown`):** Recovery outcomes vary dramatically across Asian jurisdictions. *How to know it:* require local-counsel enforceability opinions before relying on collateral value in downside models.

### Cross-References
- **Previous Chapter:** [Chapter 3 — Country Macroeconomics, Sector Microeconomics & AI-IDSS Signal Transmission](/chapters/chapter-03/)
- **Next in Learning Path:** [Chapter 5 — Portfolio Management, Value Creation, Restructuring & Exit (Post-Investment)](/chapters/chapter-05/)
- **Upstream & Enabler References:** [Chapter 2 — Epistemic Discipline](/chapters/chapter-02/) | [Chapter 9 — Anatomy of an AI-IDSS](/chapters/chapter-09/) | [Chapter 10 — Data Governance & Security](/chapters/chapter-10/)
- **Evidence Log:** [Chapter 6 Evidence Review](/research/chapter-06-evidence)
- **Downstream Application:** [Chapter 6 — Decision Memos & Early Warning Systems](/chapters/chapter-06/) | [Chapter 11 — HITL & Decision Accountability](/chapters/chapter-11/) | [Chapter 7 — Red-Teaming, Failure Modes & Cognitive Bias](/chapters/chapter-07/)
