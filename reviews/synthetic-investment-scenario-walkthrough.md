# Task 32 / 32A / 32B / 32C / 32D — Synthetic Investment Scenario Walkthrough & Usability Audit

- **Repository:** `huda-salam/ai-idss-handbook` (`main`)
- **Tanggal Audit:** 2026-12-24 *(Diperbarui pada Task 32A, 32B, 32C & 32D — Artefak Kalkulator Reproduksibel Mandiri [`reviews/artifacts/eaet_scenario_calculator.py`](artifacts/eaet_scenario_calculator.py))*
- **Mode:** Validasi End-to-End *(Read-Only — nol perubahan pada bab, ADR, arsitektur, template resmi, Pocket Playbook, atau governance)*
- **Tujuan:** Menguji apakah AI-IDSS Handbook (12 bab / 5 bagian per ADR-0004, Executive Pocket Playbook 5 kartu, W5H1 Template, dan Controlled Pilot Guide) dapat memandu satu kasus investasi portofolio secara utuh — serta memisahkan secara jujur bagian yang **tervalidasi di tingkat tabletop** dari bagian yang **belum tervalidasi sampai pilot lapangan dijalankan**.

> **Pemberitahuan Data Fiktif (`[SYNTHETIC / ILLUSTRATIVE ONLY]`):** Seluruh nama entitas, kontrak, neraca, arus kas, kurs, dan skenario di bawah ini adalah **100% fiktif** untuk keperluan simulasi uji-pakai. Tidak ada data rahasia, data transaksi nyata, atau klaim fakta pasar yang digunakan. Seluruh data input diberi label **`[Synthetic Scenario Input]`** (bukan `Fact` empiris). Seluruh angka finansial dihitung secara deterministik menggunakan skrip Python Layer 2 terpisah dengan formula dan nilai antara yang dapat direproduksi — **nol aritmetika LLM**.

---

## 1. Profil Kasus Sintetis: *PT Pelabuhan Energi Timur (`EAET`)* `[SYNTHETIC]`

| Parameter Sintetis | Nilai Input Fiktif `[Synthetic Scenario Input]` |
|---|---|
| **Entitas Portofolio** | **PT Pelabuhan Energi Timur (`EAET`)** — terminal LNG & penyimpanan bahan bakar pesisir (Indonesia); kepemilikan dana infrastruktur 40% ekuitas + *board seat*. |
| **Struktur Pendapatan & Biaya Dasar (`T0`)** | 100% denominasi **IDR**: `Rev_0 = IDR 1.600,0 miliar/tahun`; margin EBITDA tetap `36%` (`EBITDA_0 = IDR 576,0 miliar`); pajak tunai + *maintenance capex* tetap `IDR 128,0 miliar/tahun`. |
| **Struktur Utang (`T0`)** | **Utang USD:** `USD 80,0 juta` *senior floating-rate* (`SOFR_0 = 4,50% + spread 3,00% = 7,50%`, amortisasi tahunan `USD 8,0 juta`, belum ter-hedging). **Utang IDR:** `IDR 480,0 miliar` *fixed-rate* (`9,50%`, amortisasi tahunan `IDR 48,0 miliar`). |
| **Likuiditas & Modal Kerja (Basis Pra-Lonjakan DSO)** | Kas tak terbatas (*unrestricted cash*) `USD 6,80 juta` adalah **saldo kas sebelum penyerapan lonjakan DSO (`pre-DSO-shock cash balance`)** (+ DSRA terbatas `USD 4,50 juta`). Kenaikan *DSO* offtaker utilitas negara `42 → 74 hari` (`+32 hari`) memicu **one-time working-capital funding requirement** (proksi dengan asumsi eksplisit `credit_sales_share = 100%`) sebesar `USD 7,31 juta` pada skenario proksi Q3–Q4 (`S1`) atau `USD 6,71 juta` pada kurs stres (`S2`), dikurangkan **satu kali** dari saldo `USD 6,80 juta` tanpa penghitungan ganda — bukan *recurring monthly cash drain* berulang. |
| **Kondisi Proksi Sintetis Q3–Q4 (`S1` — Synthetic Proxy)** | Kurs `USD/IDR 17.280` (`+8%` dari `16.000`), `SOFR +50 bps` (`USD_rate = 8,00%`), penurunan volume `-10%` akibat perawatan dermaga. **`DSCR = 1,14x` merupakan hasil skenario sintetis (`S1`), bukan rekonstruksi laporan keuangan historis.** Dalam simulasi ini, profil proksi tersebut diasumsikan berlangsung **2 kuartal berturut-turut** — menembus *operational kill trigger* (`< 1,15x` 2 kuartal), namun **masih di atas ambang `EWS Tier 3 Red` (`DSCR < 1,10x`)** pada [Ch. 6 §4.2](../chapters/chapter-06/index.md). |

---

## 2. Jejak Penerapan End-to-End (7 Tahap Pengujian)

### Tahap 1 — Problem Identification & Strategic Intelligence
- **Rujukan Handbook:** [Ch. 1 §3 (*Six-Stage Decision Lifecycle — Stage 0 Decision Framing Charter*)](../chapters/chapter-01/index.md), [Ch. 1 §7 (*5-Question Decision Gate*)](../chapters/chapter-01/index.md), [Ch. 3 §3–6 (*Macro-Micro Signals, CRP/FX Pass-Through & PIRs*)](../chapters/chapter-03/index.md), [Pocket Card 4](../playbook/framing-voi-bayesian-card.md).
- **Eksekusi Walkthrough:**
  - **Stage 0 Decision Framing Charter (Ch. 1 §3):** Pertanyaan strategis: *"Apakah dana infrastruktur harus mengeksekusi intervensi restrukturisasi preventif pada EAET sekarang (hedging FX + penjadwalan amortisasi + penegakan klausul pass-through), menunggu pemulihan Q1, atau melakukan deleveraging melalui penjualan parsial aset tangki non-inti?"*
  - **Hard Constraints:** Mematuhi batas konsentrasi dana (IPS), menjaga *board governance* legal, dan mencegah *technical default* (`DSCR < 1,00x`) sebelum jatuh tempo kupon Q2.
  - **Priority Intelligence Requirements (PIRs — Ch. 3):** (1) Arah kebijakan suku bunga/FX domestik dan *sovereign spread*; (2) Posisi arus kas 13-mingguan aktual EAET dan status faktur offtaker utilitas; (3) Opsi konsesi realistis dari sindikasi kreditur senior USD.
- **Hasil Uji:** **VALIDATED (Tabletop).** Mekanisme *Decision Framing Charter* di Ch. 1 §3 dan PIRs di Ch. 3 langsung mengunci target keputusan tanpa perlu menambah kerangka baru.

---

### Tahap 2 — Data & Evidence: Pemisahan `Synthetic Scenario Input`, `Assumption`, dan `Unknown`
- **Rujukan Handbook:** [Ch. 2 §2 (*Canonical Claim Typing*)](../chapters/chapter-02/index.md), [Ch. 2 §3 (*ICD-203 Likelihood vs. Analytic Confidence*)](../chapters/chapter-02/index.md), [Ch. 2 §7 (*10-Minute Epistemic Audit*)](../chapters/chapter-02/index.md), [Ch. 10 §4 (*Data Tier 1–4 Confidentiality*)](../chapters/chapter-10/index.md), [Pocket Card 4 (*VoI Decision-Flip Test*)](../playbook/framing-voi-bayesian-card.md).
- **Klasifikasi Data & Freshness (Ch. 10):** Data makro/kurs (`Data Tier 1 — Public`, segar < 24 jam); paket operasi bulanan EAET & perjanjian fasilitas sindikasi (`Data Tier 3 — Deal-Confidential`, *External-AI Egress = DENIED* secara default tanpa izin tertulis Legal/Compliance `A` Gate 1).
- **Pemisahan Epistemik (`[SYNTHETIC]`):**
  - **`[Synthetic Scenario Input]` *(mensimulasikan kategori klaim `Fact` dalam latihan ini — bukan bukti empiris nyata)*:**
    1. `DSCR = 1,14x` pada `S1 (Synthetic Q3–Q4 Proxy)` — hasil kalkulasi deterministik skenario sintetis Layer 2, **bukan rekonstruksi laporan keuangan historis**.
    2. *DSO* offtaker meningkat dari `42` ke `74 hari` (`+32 hari`, parameter skenario sintetis).
    3. Kas tak terbatas `USD 6,80 juta` sebagai **saldo pra-penyerapan lonjakan DSO (`pre-DSO-shock`)**.
  - **`[Assumption]` *(parameter skenario yang belum terverifikasi pihak ketiga — seluruh dampak finansial Opsi A/C berstatus `[Provisional]`)*:**
    1. Margin EBITDA bertahan di `36%` di bawah guncangan volume `-12%`.
    2. Proporsi *credit sales* (`credit_sales_share`) sebesar `100%` sebagai asumsi proksi eksplisit dalam estimasi *one-time working capital* (mengabaikan PPN, pemotongan pajak, dan nuansa siklus penagihan).
    3. Biaya *FX hedging carry* sebesar `2,00%/tahun` untuk porsi `50%` utang USD (`USD 40 juta`).
    4. Penundaan amortisasi `50%` selama 12 bulan pada Opsi A mencakup **`USD 4,0 juta`** (fasilitas USD) **dan `IDR 24,0 miliar`** (fasilitas IDR, dari jadwal `IDR 48,0 miliar/tahun`) — keduanya merupakan asumsi `[Provisional]` yang memerlukan persetujuan tertulis dari kreditur masing-masing fasilitas.
    5. Pemulihan parsial DSO pada Opsi A (`74 → 58 hari`, `ΔDSO = +16 hari` dari `T0`) bersifat `[Provisional]`.
    6. Penjualan aset tangki non-inti dapat melunasi `USD 25,0 juta` utang USD dalam `4–6 bulan` (*provisional*), sehingga dampak penuh pada `S5` mencerminkan **steady-state pasca-closing**, bukan proyeksi tahun berjalan penuh.
  - **`[Unknown]` + Uji VoI Decision-Flip (Card 4):**
    1. *Apakah offtaker utilitas negara akan menghormati klausul penyesuaian tarif FX (`40% pass-through`) tanpa penundaan arbitrase?* → **High VoI (Decision-Flipping):** Wajib verifikasi tertulis sebelum *signing* Opsi A.
    2. *Apakah sindikasi kreditur USD (`USD 4,0 juta`) **dan kreditur fasilitas IDR yang relevan (`IDR 24,0 miliar`)** bersedia menyetujui penundaan amortisasi `50%` selama 12 bulan tanpa default-interest step-up?* → **High VoI (Decision-Flipping):** Wajib *term-sheet* / persetujuan indikatif dari kedua kelompok kreditur sebagai Condition Precedent.
    3. *Sentimen media sosial lokal terkait proyeksi volume pelabuhan nasional 2028?* → **Zero VoI:** Abaikan; tidak mengubah keputusan Q1.
- **Hasil Uji:** **VALIDATED (Tabletop).** Pemisahan klaim dan uji VoI bekerja bersih; pelabelan eksplisit `[Synthetic Scenario Input]` mencegah kebingungan antara data uji sintetis dan bukti empiris nyata.

---

### Tahap 3 — Investment / Risk Intelligence, Klasifikasi EWS & Kalkulasi Deterministik Reproduksibel

- **Rujukan Handbook:** [Ch. 5 §4–5 (*Early Distress Detection & Restructuring Triage*)](../chapters/chapter-05/index.md), [Ch. 6 §4.2–4.3 (*Three-Tier EWS Governance Model & Crisis Mode*)](../chapters/chapter-06/index.md), [Ch. 9 §2–3 (*Zero LLM Arithmetic / Deterministic Scenario Engine*)](../chapters/chapter-09/index.md).

#### 3.1 Koreksi Klasifikasi EWS Tier 2 vs. EWS Tier 3 (Mengacu Ketat pada Ch. 6 §4.2)
Berdasarkan tabel [Ch. 6 §4.2](../chapters/chapter-06/index.md), ambang **EWS Tier 2 (Amber)** adalah `>= 2` indikator pendukung yang menyimpang (diulas Advisor + Deal Lead dalam **48 jam**), sedangkan ambang **EWS Tier 3 (Red)** mensyaratkan pelanggaran komposit krisis (`>= 3` sinyal makro KLR, **`DSCR < 1,10x`**, atau **guncangan likuiditas/regulasi akut**) dengan **3-Bullet Flash Alert dalam 2 jam** + triase darurat dalam **24 jam**.

- **Status Skenario Proksi Q3–Q4 (`S1 — Synthetic Proxy`: `DSCR = 1,14x`, DSO `+32 hari`, FX `+8%`, one-time WC req `USD 7,31 juta`, post-WC cash `-$0,51 juta`, recurring operating burn `$0,00/bln`):**
  - **Catatan Status S1:** `DSCR = 1,14x` adalah hasil skenario sintetis proksi (`S1`), bukan rekonstruksi laporan keuangan historis.
  - **Klasifikasi EWS:** **`EWS Tier 2 — Amber / Advisor Review`** *(BUKAN EWS Tier 3 Red)*, karena `DSCR 1,14x` masih berada di atas ambang `DSCR < 1,10x` dan belum terjadi guncangan likuiditas akut.
  - **Klasifikasi Kill Trigger:** Secara paralel, `1,14x` selama 2 kuartal menembus **firm-specific operational kill trigger (`< 1,15x` selama 2 kuartal)** — yang memicu **tinjauan IC terstruktur / pembekuan komitmen modal tambahan** (Ch. 6 & Card 2), **berbeda dari** protokol *2-hour Flash Alert* EWS Tier 3.
- **Status Skenario Stres Berat (`+15% FX`, `+150 bps`, `-12% vol` → `Projected DSCR = 1,02x`):**
  - Menembus ambang **`DSCR < 1,10x`** → masuk kategori **`EWS Tier 3 — Red / Executive Escalation`**.
- **Triase Restrukturisasi (Ch. 5 §5.1):** EAET diklasifikasikan sebagai **`Good Business, Bad Balance Sheet`** (permintaan terminal LNG inti utuh, tetapi ketidaksesuaian mata uang pendapatan IDR vs. utang USD *floating* merusak neraca) + sedikit gejala *working-capital execution drag* (DSO).

#### 3.2 Formula, Matriks Parameter Eksplisit & Skrip Reproduksibel (Layer 2 Deterministik — Nol Aritmetika LLM)
Seluruh angka pada tabel berikut dihitung oleh skrip Python mandiri **[`reviews/artifacts/eaet_scenario_calculator.py`](artifacts/eaet_scenario_calculator.py)** (eksekusi: `python3 reviews/artifacts/eaet_scenario_calculator.py` → **`ALL 24 OUTPUT CHECKS PASSED`**) tanpa asumsi tersembunyi di dalam formula. **Cakupan Assertion:** 24 assertions pada skrip menguji **6 skenario × 4 metrik output utama** (`CFADS`, `Total DS`, `DSCR`, `One-Time WC Req`) dalam toleransi `OD-05` (`±$0,01 jt`, `±0,01x` DSCR), dan **bukan** seluruh nilai kalkulasi antara (*intermediate calculations*).

**Matriks Parameter yang Berbeda Antar-Skenario (`ScenarioInput`; `IDR bn = IDR miliar`):**

| Kode | Skenario | `fx_shock` | `rate_shock` | `vol_shock` | `tariff_passthrough` | `fx_hedge` | `usd_amort_defer` | `idr_amort_defer` | `usd_paydown` | `dso_delta` | `rec_wc_drain` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | T0 Entry Baseline | +0% | +0 bps | +0% | 0% | 0% | $0,0 jt | IDR 0,0 bn | $0,0 jt | +0 hari | $0,00/bln |
| `S1` | Synthetic Q3–Q4 Proxy (EWS Tier 2) | +8% | +50 bps | -10% | 0% | 0% | $0,0 jt | IDR 0,0 bn | $0,0 jt | +32 hari | $0,00/bln |
| `S2` | Severe Stress (EWS Tier 3) | +15% | +150 bps | -12% | 0% | 0% | $0,0 jt | IDR 0,0 bn | $0,0 jt | +32 hari | $0,00/bln |
| `S3` | Opsi A *(Provisional)* | +15% | +150 bps | -12% | 40% | 50% | $4,0 jt | IDR 24,0 bn | $0,0 jt | +16 hari | $0,00/bln |
| `S4` | Opsi B (Status Quo) | +15% | +150 bps | -12% | 0% | 0% | $0,0 jt | IDR 0,0 bn | $0,0 jt | +32 hari | $0,00/bln |
| `S5` | Opsi C — Post-Closing Steady-State *(Provisional)* | +15% | +150 bps | -12% | 0% | 0% | $0,0 jt | IDR 0,0 bn | $25,0 jt | +32 hari | $0,00/bln |

**Formula Deterministik Terverifikasi (`evaluate_scenario`):**
- `FX = FX_0 × (1 + fx_shock)` dengan `FX_0 = 16.000`
- `Rev_IDR = 1.600,0 × (1 + vol_shock) × (1 + fx_shock × passthrough_ratio)` *(IDR billion / IDR miliar)*
- `EBITDA_IDR = Rev_IDR × 0,36` *(IDR billion / IDR miliar)*; `CFADS_IDR = EBITDA_IDR − 128,0`; `CFADS_USD = CFADS_IDR / (FX / 1.000)` *(USD juta)*
- `USD_rate = 4,50% + 3,00% + (rate_shock_bps / 10.000)`; `Eff_USD_Debt = 80,0 − USD_paydown`
- `USD_DS_raw = (Eff_USD_Debt × USD_rate) + (8,0 × (Eff_USD_Debt / 80,0) − USD_amort_defer)`
- `USD_DS_total = USD_DS_raw × (1 − hedge_ratio) + [(USD_DS_raw × hedge_ratio × 16,0) / (FX / 1.000)] + (Eff_USD_Debt × hedge_ratio × 2,00%)`
- `IDR_DS_USD = [480,0 × 9,50% + (48,0 − IDR_amort_defer)] / (FX / 1.000)` *(catatan: `IDR_amort_defer = IDR 24,0 bn` pada Opsi A adalah asumsi `[Provisional]` yang mensyaratkan persetujuan kreditur fasilitas IDR)*
- `Total_DS_USD = USD_DS_total + IDR_DS_USD`; **`DSCR = CFADS_USD / Total_DS_USD`**
- `Net_Cash_m = (CFADS_USD − Total_DS_USD) / 12` *(arus kas bersih operasional bulanan rata-rata setelah debt service)*
- `One_Time_WC_USD = (Rev_IDR × credit_sales_share × ΔDSO / 365) / (FX / 1.000)` dengan asumsi proksi eksplisit `credit_sales_share = 100%` *(estimasi proksi kebutuhan pendanaan modal kerja **satu kali** akibat kenaikan DSO; mengabaikan PPN, pajak, dan nuansa siklus penagihan; bukan drain berulang bulanan)*
- `Post_WC_Cash = 6,80 − One_Time_WC_USD` *(saldo kas tak terbatas `$6,80 jt` ditetapkan secara konsisten sebagai saldo **sebelum penyerapan kenaikan DSO / pre-DSO-shock**; `One_Time_WC_USD` dikurangkan **satu kali** tanpa penghitungan ganda)*
- `Recurring_WC_Drain_m = $0,00/bln` *(eksplisit nol — tidak mengasumsikan drain modal kerja berulang tanpa dasar)*; `Recurring_Burn_m = max(0, −Net_Cash_m + Recurring_WC_Drain_m)`; `Runway = max(0, Post_WC_Cash) / Recurring_Burn_m` bila `Recurring_Burn_m > 0` *(konsisten menggunakan kas pasca-WC; karena seluruh 6 skenario memiliki `DSCR >= 1,02x` dan `Recurring_Burn_m = $0,00/bln`, maka `Runway = N/A (No Recurring Burn)`)*

#### 3.3 Tabel Kalkulasi Antara & Output Skenario (`[SYNTHETIC / ILLUSTRATIVE ONLY]`)

*(Satuan: `Rev` & `EBITDA` dalam **IDR billion / IDR bn**; `CFADS`, `DS`, `Net`, `1x WC`, `Post-WC`, & `Rec. Burn` dalam **USD million / $**.)*

| Skenario / Opsi | FX | Rev (IDR bn) | EBITDA (IDR bn) | CFADS ($) | USD Rate | USD DS ($) | IDR DS ($) | Tot DS ($) | **DSCR** | Net ($/bln) | 1x WC ($) | Post-WC ($) | Rec. Burn ($/bln) | Status Verifikasi |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **0. T0 Entry Baseline** | 16.000 | 1.600,0 | 576,0 | $28,00 | 7,50% | $14,00 | $5,85 | $19,85 | **1,41x** | +$0,68 | $0,00 | +$6,80 | $0,00 | Reproducible (Synthetic) |
| **1. Synthetic Q3–Q4 Proxy (EWS Tier 2)** | 17.280 | 1.440,0 | 518,4 | $22,59 | 8,00% | $14,40 | $5,42 | $19,82 | **1,14x** | +$0,23 | $7,31 | -$0,51 | $0,00 | Reproducible (Synthetic Proxy) |
| **2. Severe Stress (EWS Tier 3)** | 18.400 | 1.408,0 | 506,9 | $20,59 | 9,00% | $15,20 | $5,09 | $20,29 | **1,02x** | +$0,03 | $6,71 | +$0,09 | $0,00 | Reproducible (Synthetic) |
| **3. Opsi A (Intervensi Terstruktur)** | 18.400 | 1.492,5 | 537,3 | $22,24 | 9,00% | $11,27 | $3,78 | $15,05 | **1,48x** | +$0,60 | $3,56 | +$3,24 | $0,00 | **Provisional** *(menunggu Pass-Through & Persetujuan Kreditur USD/IDR)* |
| **4. Opsi B (Status Quo)** | 18.400 | 1.408,0 | 506,9 | $20,59 | 9,00% | $15,20 | $5,09 | $20,29 | **1,02x** | +$0,03 | $6,71 | +$0,09 | $0,00 | Reproducible (Synthetic) |
| **5. Opsi C (Post-Closing Steady-State)** | 18.400 | 1.408,0 | 506,9 | $20,59 | 9,00% | $10,45 | $5,09 | $15,54 | **1,33x** | +$0,42 | $6,71 | +$0,09 | $0,00 | **Provisional** *(Steady-State; jeda closing 4–6 bln)* |

> **Catatan Likuiditas & Konvensi Saldo Kas (Tanpa Penghitungan Ganda):** Saldo kas tak terbatas `USD 6,80 juta` ditetapkan secara tegas dan konsisten sebagai **saldo kas sebelum penyerapan kenaikan DSO (`pre-DSO-shock`)**. Kenaikan DSO `42 → 74 hari` (`+32 hari`) memicu kebutuhan pendanaan modal kerja **satu kali (*one-time*)** — dihitung menggunakan proksi `Rev × 100% credit_sales_share × ΔDSO / 365` — sebesar `$7,31 jt` (`S1`) dan `$6,71 jt` (`S2/S4/S5`), yang dikurangkan **satu kali** untuk menghasilkan `Post-WC Cash` (`-$0,51 jt` berupa *one-time funding shortfall* pada `S1`; `+$0,09 jt` pada `S2/S4/S5`). Tidak ada penghitungan ganda (*zero double counting*) dan tidak ada *recurring monthly WC drain* (`$0,00/bln`). Karena seluruh skenario memiliki `DSCR >= 1,02x`, *recurring operating burn* adalah `$0,00/bln` (`Runway = N/A — No Recurring Burn`; bila terjadi burn berulang positif, rumus runway konsisten menggunakan `max(0, Post-WC Cash)`). Risiko likuiditas jangka pendek tetap kritis akibat tipis/negatifnya `Post-WC Cash` serta *timing mismatch* pembayaran kupon/amortisasi.
>
> **Catatan S1 (Synthetic Q3–Q4 Proxy):** Baris `S1` (`DSCR 1,14x`) adalah **skenario proksi sintetis Q3–Q4** yang dihasilkan dari parameter `fx_shock +8%`, `rate_shock +50 bps`, `vol_shock -10%`, dan `ΔDSO +32 hari` — **bukan** rekonstruksi laporan keuangan historis aktual.
>
> **Catatan Opsi C (Steady-State Pasca-Closing vs. Proyeksi Tahun Berjalan):** Angka **`DSCR 1,33x`** (`Total DS $15,54 jt`) pada `S5` adalah profil **steady-state tahunan setelah penjualan aset selesai (*post-closing*)**. Karena penjualan aset tangki non-inti diperkirakan membutuhkan waktu *closing* `4–6 bulan` (`[Provisional]`), pada **tahun berjalan (masa transisi)** EAET tetap memikul utang penuh `USD 80,0 juta` selama 4–6 bulan pra-closing (setara `S2: DSCR 1,02x`). Secara pro-rata sederhana bila *closing* tercapai pada bulan ke-6, beban utang tahun berjalan *blended* menjadi **`$17,91 jt`** dengan **`DSCR tahun berjalan ~1,15x`** (belum memperhitungkan biaya transaksi, pajak penjualan aset, atau potensi hilangnya kontribusi EBITDA dari aset tangki non-inti yang dijual).
>
> **Catatan Status Provisional & Persetujuan Kreditur:** Meskipun seluruh angka di atas reproduksibel secara deterministik berdasarkan formula §3.2, angka **Opsi A (`1,48x`)** dan **Opsi C (`1,33x` steady-state)** secara substantif berstatus **`[Provisional]`**. Khusus Opsi A, penundaan amortisasi 12 bulan memerlukan persetujuan tertulis dari **dua kelompok kreditur yang berbeda**: sindikasi kreditur USD (`USD 4,0 juta`) **dan kreditur fasilitas IDR yang relevan (`IDR 24,0 miliar`)**, selain konfirmasi *FX pass-through* `40%` dari offtaker dan asumsi pemulihan parsial DSO (`74 → 58 hari`).

- **Hasil Uji:** **VALIDATED (Tabletop — Reproducible Math; Provisional Counterparty Assumptions).**

---

### Tahap 4 — Red-Team Premortem
- **Rujukan Handbook:** [Ch. 5 §5.1 (*Prospect Theory Zombie-Asset Drift & Schelling Bargaining*)](../chapters/chapter-05/index.md), [Ch. 7 §4–5 (*Cognitive Biases & 20-Minute Red-Team Premortem*)](../chapters/chapter-07/index.md), [Pocket Card 1](../playbook/ic-question-bank.md), [Pocket Card 3](../playbook/anti-hallucination-prompt-cheatsheet.md).
- **Eksekusi:** Independent Risk (`A`, Gate 4) mencatat pandangan independen *sebelum* melihat draf AI (*blind first-pass*). Premortem 20 menit membongkar tiga risiko kegagalan Opsi A: (1) penolakan *FX pass-through* oleh offtaker utilitas negara; (2) *zombie-asset inertia* jika penundaan amortisasi diberikan tanpa *cash-flow lockbox*; dan (3) risiko *holdout* kreditur minoritas (Ch. 5 §5.1 *Schelling bargaining*). Mitigasi ditambahkan: *13-week cash lockbox*, *binding standstill* sindikasi, dan *dual-track* persiapan Opsi C jika *term-sheet* kreditur gagal dalam 45 hari.
- **Hasil Uji:** **VALIDATED (Tabletop).** Mekanisme premortem di Ch. 7 §5 dan *Schelling/Prospect Theory* di Ch. 5 §5.1 berjalan efektif dan saling melengkapi.

---

### Tahap 5 — W5H1 Solution Brief *(Commissioning Kapabilitas EWS Portofolio)*
- **Rujukan Handbook:** [Ch. 8 §2–4 (*Three-Level Requirement Separation: Requirement Level 1/2/3 & `SB-EWI-001`*)](../chapters/chapter-08/index.md), [W5H1 Solution Brief Template](../templates/w5h1-solution-brief.md), [Pocket Card 5](../playbook/w5h1-solution-brief-card.md), [Controlled Pilot Guide](../pilot/controlled-pilot-guide.md).
- **Pemisahan Eksekusi Krisis vs. Commissioning Alat:** Intervensi EAET yang mendesak dieksekusi langsung melalui mekanisme **Ch. 5 §5.1 (*Restructuring Triage*)** dan **Ch. 6 §4.2–4.3 (*EWS Tier 2 48-jam / Crisis Mode 2-jam*)** menggunakan model deterministik eksisting. Secara paralel, Advisor menyusun W5H1 Solution Brief (`SB-EWI-EAET-SYN`) untuk menugaskan kapabilitas EWS portofolio lintas aset mengikuti lini masa kanonik Ch. 12 (**Days 1–30** baseline & Gate 1 → **Days 31–60** Stage A Replay + Stage B Shadow + wajib Day-60 Gate 2 → **Days 61–90** Phase 3 Operationalization atau kalibrasi tunggal `REVISE`).
- **Struktur 3 Level (Ch. 8):** `Requirement Level 1` (`A` Investment Director; `R` Advisor), `Requirement Level 2` (W5H1; `A` Legal/Compliance Gate 1 untuk `Data Tier 3` & regulasi 4-tier Indonesia termasuk status *secondary-reported* `PP No. 33/2026`), dan `Requirement Level 3` (`R` IT/Vendor — diserahkan hanya setelah `OD-01`–`OD-07` ditutup).
- **Hasil Uji:** **PARTIALLY VALIDATED (Drafting Tabletop Only).** Struktur W5H1 (`Requirement Level 1/2/3`, `Gate Tier`, `EWS Tier`, `Data Tier`) sangat bersih. Namun **evaluasi proposal vendor (`Ch. 8 §5.1`), penutupan hukum `OD-01`–`OD-07`, Stage A Replay, dan Stage B Shadow Mode belum dieksekusi** dalam latihan *tabletop* ini.

---

### Tahap 6 — Decision Memo & Calibrated Decision Record
- **Rujukan Handbook:** [Ch. 6 §3 (*Anti-Advocacy Decision Memo*)](../chapters/chapter-06/index.md), [Pocket Card 2 (*1-Page Executive Brief*)](../playbook/one-page-executive-brief.md), [Ch. 11 §5.2 (*Calibrated Decision Record*)](../chapters/chapter-11/index.md).
- **1-Page Executive Brief (`DR-SYN-2026-001`):** Merekomendasikan **Opsi A (`Stressed DSCR 1,48x [Provisional]`) + *dual-track* persiapan Opsi C (`1,33x post-closing steady-state [Provisional]; ~1,15x blended tahun berjalan bila closing bulan ke-6`)**, menolak Opsi B (`1,02x`), dengan *Likelihood* **Likely (55–80%)** dan *Analytic Confidence* **Moderate** (dibatasi 2 `Unknown` High-VoI). *Kill trigger* prakomiten: aktifkan eksekusi penuh Opsi C jika *term-sheet* kreditur USD/IDR gagal dalam 45 hari atau kas tak terbatas `< USD 4,0 juta`.
- **Calibrated Decision Record (Ch. 11 §5.2):**
  - **Materiality Gate:** `Gate Tier 3` (Investment Director / IC Formal Multi-Person HITL) | **Data Class:** `Data Tier 3`
  - **Named Accountable Owner (`A` — Gate 5):** Investment Director / IC Chair *(satu manusia tunggal)*
  - **Brier-Scorable Forecast Specification:** *Event:* `"EAET mempertahankan trailing TTM DSCR >= 1,15x pada sertifikat kepatuhan kreditur Q2 2027 tanpa penarikan DSRA"` | *Source:* Sertifikat kepatuhan kreditur Q2 2027 | *Fixed Calendar Evaluation Date:* **`2027-07-31`** | *Probability:* `Likely (55–80%)`, midpoint `p = 0,675`.
  - **Override Status:** `Aligned` (dicatat lengkap dengan penandatanganan Independent Risk `A` Gate 4 dan Legal/Compliance `A` Gate 1).
- **Hasil Uji:** **PARTIALLY VALIDATED (Tabletop Format Validated; Outcome Calibration Unverified).** Format memo dan Decision Record bekerja sangat baik, tetapi **Gap 2** (bentrok nama `templates/decision-record.md`) dan **Gap 3** (Pre-Vote Audit Card 2 berorientasi *pre-investment*) terkonfirmasi, dan resolusi Brier (`2027-07-31`) tentu belum dapat diuji di tingkat *tabletop*.

---

### Tahap 7 — Governance, RACI, Human Oversight & Tindak Lanjut
- **Rujukan Handbook:** [Ch. 11 §3–4 (*3-Tier Gate Model & Gate-Separated RACI*)](../chapters/chapter-11/index.md), [Ch. 12 §4 (*Living Playbook Maintenance Cycle*)](../chapters/chapter-12/index.md).
- **Pemetaan RACI Selaras Ketat dengan Ch. 11 §4:**
  - **Gate 1 — Privacy, External-AI Permission, NDA Purge & ACL Policy:** Legal & Compliance (`A`); Data / AI Engineering (`R` *Tech Controls*); Advisor & Risk (`C`).
  - **Gate 2 — W5H1 Solution Brief & Pilot Go/Kill Commercial Gate:** Investment Director / IC Chair (`A`); Strategy & Intelligence Advisor (`R`); Deal/Portfolio Lead, Engineering, Risk, Legal (`C`).
  - **Gate 3 — Analytical Work-Product Execution (Macro, Underwriting & Portfolio, Ch. 3–5):** **Deal / Portfolio Lead (`A` *Work-Product Delivery; Analysts `R`*)**; Strategy & Intelligence Advisor (`C` *Epistemic Review*); Data / AI Engineering (`C` *Layer 2 Models*).
  - **Gate 4 — Independent Risk, Model Validation & Quarterly Override-KRI Gate:** Independent Risk / Model Validation (`A`); Strategy & Intelligence Advisor (`R` *Coordinates Red-Team / Telemetry*); Deal/Portfolio Lead & Engineering (`C`).
  - **Gate 5 — Commercial, Capital & Portfolio-Intervention Decision / Override:** Investment Director / IC Chair (`A`); Strategy & Intelligence Advisor (`R` *Decision Memo & Record Logging*); Deal / Portfolio Lead (`R` *Execution*); Independent Risk & Legal/Compliance (`C`).
  - **AI-IDSS System:** Strictly *Tool / Telemetry Only* — **Never `R` or `A`**.
- **Tindak Lanjut (Ch. 12 §4):** Memicu *Event-Driven Trigger #2 (Macro/FX Regime Shift)* dan *#4 (Near-Miss Liquidity Squeeze)* untuk pembaruan checklist EWS pasca-krisis serta audit *Override-KRI* kuartalan.
- **Hasil Uji:** **VALIDATED (Tabletop — Zero RACI Conflict).**

---

## 3. Ringkasan Status Validasi per Tahap

| Tahap Alur | Status Validasi Jujur | Bukti Tervalidasi (Tabletop) | Bagian Belum Tervalidasi (Butuh Pilot Lapangan) |
|---|---|---|---|
| **1. Problem ID & Strategic Intelligence** | **Validated (Tabletop)** | Ch. 1 §3 Framing Charter & Ch. 3 PIRs langsung dapat dijalankan. | — |
| **2. Data & Evidence (`Synthetic Input / Assumption / Unknown`)** | **Validated (Tabletop)** | Ch. 2 Claim Typing, Card 4 VoI, dan Ch. 10 `Data Tier 1–4` berjalan konsisten. | Latensi & kualitas data nyata lintas sistem portofolio. |
| **3. Investment / Risk Intelligence & Skenario** | **Validated (Math Reproducible) / Provisional (Assumptions)** | Formula Layer 2, pemisahan *one-time WC* vs. *recurring burn*, pemisahan Opsi C *steady-state* vs. transisi 4–6 bln, `EWS Tier 2` vs. *kill trigger* `<1,15x` vs. `EWS Tier 3` `<1,10x`, serta 24 output checks (6 skenario × 4 metrik output) terverifikasi lokal. | Konfirmasi pihak ketiga atas *pass-through* 40%, persetujuan penundaan amortisasi kreditur USD (`$4,0 jt`) & IDR (`IDR 24,0 bn`), valuasi & waktu *closing* aset; verifikasi seluruh intermediate calculations & jadwal arus kas intra-tahun. |
| **4. Red-Team Premortem** | **Validated (Tabletop)** | Ch. 7 §5 Premortem 20 menit + Ch. 5 §5.1 *Prospect Theory / Schelling* efektif. | Dinamika perilaku komite nyata di bawah tekanan waktu. |
| **5. W5H1 Solution Brief** | **Partially Validated (Drafting Only)** | Pemisahan `Requirement Level 1/2/3`, `Gate Tier`, `EWS Tier`, dan `Data Tier` konsisten. | Evaluasi proposal vendor (Ch. 8 §5.1), penutupan legal `OD-01`–`OD-07`, Stage A Replay, Stage B Shadow Mode. |
| **6. Decision Memo & Decision Record** | **Partially Validated (Format Only)** | Card 2 & Ch. 11 §5.2 format + fixed-date Brier berjalan baik. | Resolusi Brier aktual (`2027-07-31`) & ketiadaan template standalone (`Gap 2`, `Gap 3`). |
| **7. Governance, RACI & Follow-Up** | **Validated (Tabletop)** | Seluruh Gates 1–5 Ch. 11 §4 konsisten (satu `A` per gate, AI *Tool Only*). | Audit operasional Override-KRI lintas beberapa kuartal. |

---

## 4. Evaluasi Gap & Rekomendasi Prioritas *(Tahap Validasi — Belum Diubah)*

### Prioritas Tinggi (Verified Defect / High Usability Impact)
1. **`Gap 2` — Bentrok Penamaan & Ketiadaan Template Standalone `Investment Decision Record`:**
   - *Fakta di Repo:* [`templates/decision-record.md`](../templates/decision-record.md) adalah template **ADR Book OS** (untuk keputusan arsitektur buku), sedangkan **Calibrated Investment Decision Record** (PROV-DM, `Gate Tier`, `Data Tier`, fixed-date Brier, override, dan *post-vote handoff*) hanya ada di blok kode [Ch. 11 §5.2](../chapters/chapter-11/index.md). Bahkan [`chapters/chapter-11/brief.md`](../chapters/chapter-11/brief.md) L26 masih merujuk ke `templates/decision-record.md`.
   - *Rekomendasi:* Buat template investasi standalone `templates/investment-decision-record.md` (terpisah dari ADR Book OS) dan perbarui rujukan dari Ch. 11 §5.2, Ch. 11 brief, Card 2, dan Controlled Pilot Guide.

### Prioritas Menengah (Verified Operational Ergonomic Gap)
2. **`Gap 3` — Relevansi Pre-Vote Audit di Pocket Card 2 untuk Intervensi Pasca-Investasi:**
   - *Fakta di Repo:* Checklist Pre-Vote Audit pada [`playbook/one-page-executive-brief.md`](../playbook/one-page-executive-brief.md) L48–52 berorientasi kuat pada transaksi baru (*VDR / signed contract / NDA*), belum mencantumkan cek *covenant waiver / lender consent / board rights* untuk intervensi portofolio pasca-investasi.
   - *Rekomendasi:* Tambahkan frasa ringkas `(or covenant/lender-consent & board-rights status for portfolio interventions)` pada butir audit kontrak/legal di Pocket Card 2.

### Prioritas Rendah / Evaluasi Ulang *(Mekanisme Sudah Ada — Tidak Perlu Kerangka Baru)*
3. **`Gap 1` (Dikoreksi — Ergonomi Template Saja, Bukan Ketiadaan Mekanisme):**
   - *Koreksi Evaluasi:* [Ch. 1 §3](../chapters/chapter-01/index.md) **sudah memiliki mekanisme & panduan lengkap *Decision Framing Charter***, dan [Ch. 7 §5](../chapters/chapter-07/index.md) **sudah memiliki protokol *20-Minute Red-Team Premortem***. Ketiadaan file mandiri di folder `templates/` hanyalah preferensi ergonomi (*optional standalone worksheet*), **bukan** celah mekanisme atau panduan.
4. **`Gap 4` (Dievaluasi Ulang — Sudah Tercakup oleh Ch. 5 §5.1 & Ch. 6 §4.3; Tidak Perlu Mekanisme Baru):**
   - *Koreksi Evaluasi:* Eksekusi krisis portofolio mendesak sudah ditangani secara eksplisit oleh **Ch. 5 §5.1 (*Restructuring Triage*)** dan **Ch. 6 §4.2–4.3 (*EWS Tier 2 48-jam & Crisis Mode 3-Bullet Flash Alert 2-jam / containment 24-jam*)**, sementara **Ch. 8 (W5H1)** dan **Ch. 12** menangani commissioning kapabilitas sistem jangka panjang. **Tidak diperlukan mekanisme atau bab baru.**
5. **`Gap 5` (Observasi Ringan):** Pengulangan aturan EWS `>= 2` sinyal, `STALE`, dan *Zero LLM Arithmetic* lintas bab bersifat wajar untuk keterbacaan mandiri; tidak perlu dihapus.

---

## 5. Kesimpulan, Keterbatasan Model & Verdict Akhir (Task 32D)

**Verdict Walkthrough:** **`PARTIAL PASS — TABLETOP VALIDATED (CONDITIONAL ON CONTROLLED FIELD PILOT)`**

- **Tervalidasi di Tingkat Tabletop (Teruji Lokal):** Alur konseptual dan tata kelola handbook bekerja koheren dari Stage 0 Framing Charter (Ch. 1) → Epistemic/VoI Audit (Ch. 2) → Kalkulasi Deterministik Layer 2 reproduksibel (`python3 reviews/artifacts/eaet_scenario_calculator.py` lolos 24 assertions untuk 6 skenario × 4 metrik output utama) & pemisahan ketat `EWS Tier 2` vs. *kill trigger* `<1,15x` vs. `EWS Tier 3` `<1,10x` (Ch. 5–6, Ch. 9) → Red-Team Premortem (Ch. 7) → Draft W5H1 (`Requirement Level 1/2/3`, Ch. 8) → 1-Page Executive Brief & Decision Record (Ch. 6, Ch. 11) → Gate-Separated RACI Gates 1–5 (Ch. 11). Pengujian Python otomatis dan VitePress build terintegrasi di [`.github/workflows/deploy.yml`](../.github/workflows/deploy.yml) *(eksekusi CI remote terverifikasi setelah push ke `main`)*.
- **Keterbatasan Model Sintetis (Tabletop Calculator Only):**
  1. Skrip `eaet_scenario_calculator.py` hanyalah **synthetic tabletop calculator**, bukan *3-statement financial model* profesional; skrip tidak memodelkan jadwal pembayaran kupon/amortisasi intra-tahun (mis. semi-annual), *cash sweep*, pajak/biaya transaksi penjualan aset, atau potensi hilangnya EBITDA dari aset tangki non-inti yang dijual pada Opsi C.
  2. Estimasi *one-time working capital* menggunakan rumus proksi `Rev × credit_sales_share × ΔDSO / 365` dengan asumsi eksplisit `credit_sales_share = 100%` (mengabaikan PPN, pemotongan pajak, dan nuansa siklus penagihan); saldo kas `USD 6,80 juta` ditetapkan secara konsisten sebagai saldo **pra-lonjakan DSO** agar tidak terjadi penghitungan ganda.
  3. **24 assertions** pada skrip hanya menguji 6 skenario × 4 metrik output utama (`CFADS`, `Total DS`, `DSCR`, `One-Time WC Req`), **bukan** seluruh nilai kalkulasi antara (*intermediate calculations*).
  4. Seluruh data berstatus `[SYNTHETIC / ILLUSTRATIVE ONLY]`, termasuk `S1` (`DSCR 1,14x`) yang merupakan **synthetic Q3–Q4 proxy** (bukan rekonstruksi laporan keuangan historis), serta dampak **Opsi A** (`pass-through` 40%, penundaan amortisasi USD `$4,0 jt` + IDR `IDR 24,0 bn`, pemulihan DSO) dan **Opsi C** (valuasi `$25,0 jt`, jeda *closing* 4–6 bulan) yang berstatus **`[Provisional]`**.
- **Belum Tervalidasi (Syarat Uji Lapangan):** Evaluasi proposal vendor (Ch. 8 §5.1), penutupan hukum `OD-01`–`OD-07`, eksekusi Stage A Replay & Stage B Shadow Mode ([Controlled Pilot Guide](../pilot/controlled-pilot-guide.md)), verifikasi pihak ketiga atas asumsi *provisional* restrukturisasi, serta resolusi kalibrasi Brier jangka panjang.
- **Tindakan Terbatas yang Direkomendasikan (Bila Disetujui):** Fokus hanya pada **`Gap 2`** (template standalone `templates/investment-decision-record.md` terpisah dari ADR Book OS) dan **`Gap 3`** (penyesuaian 1 baris Pre-Vote Audit pasca-investasi di Pocket Card 2) — tanpa menambah mekanisme baru ataupun mengubah arsitektur ADR-0004.
