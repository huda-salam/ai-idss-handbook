# Task 32 — Synthetic Investment Scenario Walkthrough & Usability Audit

- **Repository:** `huda-salam/ai-idss-handbook` (`main`)
- **Tanggal Audit:** 2026-12-24
- **Mode:** Validasi End-to-End *(Read-Only — nol perubahan pada bab, ADR, arsitektur, template, playbook, atau governance)*
- **Tujuan:** Menguji apakah AI-IDSS Handbook (12 bab / 5 bagian per ADR-0004, Executive Pocket Playbook 5 kartu, W5H1 Template, dan Controlled Pilot Guide) dapat memandu satu kasus investasi portofolio secara utuh dari identifikasi masalah hingga keputusan akuntabel dan tindak lanjut tata kelola.

> **Pemberitahuan Data Fiktif (`[SYNTHETIC / ILLUSTRATIVE ONLY]`):** Seluruh nama entitas, kontrak, neraca, arus kas, kurs, dan skenario di bawah ini adalah **100% fiktif** untuk keperluan simulasi uji-pakai. Tidak ada data rahasia, data transaksi nyata, atau klaim fakta pasar yang digunakan. Seluruh angka finansial dihitung secara deterministik menggunakan skrip kalkulator Layer 2 terpisah — **nol aritmetika LLM**.

---

## 1. Profil Kasus Sintetis: *PT Pelabuhan Energi Timur (`EAET`)* `[SYNTHETIC]`

| Parameter Sintetis | Nilai Fiktif `[ILLUSTRATIVE ONLY]` |
|---|---|
| **Entitas Portofolio** | **PT Pelabuhan Energi Timur (`EAET`)** — terminal LNG & penyimpanan bahan bakar pesisir (Indonesia); kepemilikan dana infrastruktur 40% ekuitas + *board seat*. |
| **Struktur Pendapatan** | 100% denominasi **IDR** (target *baseline* `T0`: IDR 1.600 miliar/tahun; margin EBITDA 36%; pajak tunai + *maintenance capex* IDR 128 miliar/tahun). |
| **Struktur Utang** | **USD 80 juta** *senior floating-rate* (`SOFR 4,5% + 3,0%`, amortisasi tahunan USD 8,0 juta — **tidak ter-hedging**) + **IDR 480 miliar** *fixed-rate* (`9,5%`, amortisasi tahunan IDR 48 miliar). |
| **Baseline IC Saat Masuk (`T0`)** | `USD/IDR 16.000` · `CFADS = USD 28,00 juta` · `Debt Service = USD 19,85 juta` · **`DSCR = 1,41x`** *(lolos entry mandate floor `>= 1,25x`)*. |
| **Pemicu Masalah Saat Ini (Q4)** | Depresiasi Rupiah `+8%` (`17.280`), kenaikan SOFR `+50 bps`, penurunan volume *throughput* `-10%` akibat perawatan dermaga, serta lonjakan piutang (*DSO*) dari offtaker utilitas negara (`42 → 74 hari`). Kas tak terbatas (*unrestricted cash*) tersisa **USD 6,8 juta** (+ DSRA terbatas USD 4,5 juta). |
| **Status Risiko** | `Trailing TTM DSCR` turun ke **`1,14x`** selama **2 kuartal berturut-turut** — menembus *operational kill trigger* (`< 1,15x` selama 2 kuartal, distinct dari *entry mandate floor* `>= 1,25x`). |

---

## 2. Jejak Penerapan End-to-End (7 Tahap Pengujian)

### Tahap 1 — Problem Identification & Strategic Intelligence
- **Rujukan Handbook:** [Ch. 1 §3 (*Six-Stage Decision Lifecycle — Stage 0 Framing*)](../chapters/chapter-01/index.md), [Ch. 1 §7 (*5-Question Decision Gate*)](../chapters/chapter-01/index.md), [Ch. 3 §3–6 (*Macro-Micro Signals, CRP/FX Pass-Through & PIRs*)](../chapters/chapter-03/index.md), [Pocket Card 4](../playbook/framing-voi-bayesian-card.md).
- **Eksekusi Walkthrough:**
  - **Pertanyaan Keputusan Strategis (Stage 0):** *"Apakah dana infrastruktur harus mengeksekusi intervensi restrukturisasi preventif pada EAET sekarang (hedging FX + penjadwalan amortisasi + penegakan klausul pass-through), menunggu pemulihan Q1, atau melakukan deleveraging melalui penjualan parsial aset tangki non-inti?"*
  - **Hard Constraints:** Tidak melanggar batas konsentrasi dana (IPS), menjaga *board governance* legal, dan mencegah *technical default* (`DSCR < 1,00x`) sebelum jatuh tempo kupon Q2.
  - **Priority Intelligence Requirements (PIRs — Ch. 3):** (1) Arah kebijakan suku bunga/FX domestik dan *sovereign spread*; (2) Posisi arus kas 13-mingguan aktual EAET dan status faktur offtaker utilitas; (3) Opsi konsesi realistis dari sindikasi kreditur senior USD.
- **Hasil Uji:** **PASS (Mudah Diterapkan).** Stage 0 Framing dan PIRs langsung mencegah tim terjebak dalam *"membuat laporan makro umum"* dan mengunci target keputusan secara presisi.

---

### Tahap 2 — Data & Evidence: Pemisahan `Fact`, `Assumption`, dan `Unknown`
- **Rujukan Handbook:** [Ch. 2 §2 (*Canonical Claim Typing*)](../chapters/chapter-02/index.md), [Ch. 2 §3 (*ICD-203 Likelihood vs. Analytic Confidence*)](../chapters/chapter-02/index.md), [Ch. 2 §7 (*10-Minute Epistemic Audit*)](../chapters/chapter-02/index.md), [Ch. 10 §4 (*Data Tier 1–4 Confidentiality*)](../chapters/chapter-10/index.md), [Pocket Card 4 (*VoI Decision-Flip Test*)](../playbook/framing-voi-bayesian-card.md).
- **Klasifikasi Data & Freshness (Ch. 10):** Data makro/kurs (`Data Tier 1 — Public`, segar < 24 jam); paket operasi bulanan EAET & perjanjian fasilitas sindikasi (`Data Tier 3 — Deal-Confidential`, *External-AI Egress = DENIED* secara default tanpa izin tertulis Legal/Compliance `A` Gate 1).
- **Pemisahan Epistemik (`[SYNTHETIC]`):**
  - **`[Fact]`:** (1) `Trailing TTM DSCR = 1,14x` (Q3–Q4, dihitung di Layer 2 dari laporan manajemen terkonsolidasi); (2) *DSO* offtaker naik dari `42` ke `74 hari` (buku besar piutang Q4); (3) Kas tak terbatas `USD 6,8 juta` per cut-off Q4.
  - **`[Assumption]`:** (1) Margin EBITDA stabil di `36%` jika volume pulih; (2) Biaya *FX hedging carry* sebesar `200 bps/tahun` untuk porsi 50% utang USD; (3) Penjualan aset tangki non-inti butuh `4–6 bulan` untuk *closing*.
  - **`[Unknown]` + Uji VoI Decision-Flip (Card 4):**
    1. *Apakah offtaker utilitas negara akan menghormati klausul penyesuaian tarif FX semi-tahunan tanpa penundaan arbitrase?* → **High VoI (Decision-Flipping):** Wajib verifikasi tertulis sebelum *signing* paket intervensi.
    2. *Apakah sindikasi kreditur USD bersedia menyetujui penundaan amortisasi 50% selama 12 bulan tanpa penalti default-interest step-up?* → **High VoI (Decision-Flipping):** Wajib *term-sheet* indikatif kreditur sebagai Condition Precedent.
    3. *Sentimen media sosial lokal terkait proyeksi volume pelabuhan nasional 2028?* → **Zero VoI:** Abaikan; tidak mengubah keputusan Q1.
- **Hasil Uji:** **PASS (Sangat Efektif).** Pemisahan `Fact/Assumption/Unknown` + VoI Decision-Flip langsung memotong kebisingan riset dan mengisolasi dua ketidakpastian penentu keputusan.

---

### Tahap 3 — Investment / Risk Intelligence & Analisis Skenario Deterministik (Layer 2)
- **Rujukan Handbook:** [Ch. 5 §4–5 (*Early Distress Detection & Restructuring Triage*)](../chapters/chapter-05/index.md), [Ch. 6 §4 (*Push Mode EWS Tier 1/2/3*)](../chapters/chapter-06/index.md), [Ch. 9 §2–3 (*Zero LLM Arithmetic / Deterministic Scenario Engine*)](../chapters/chapter-09/index.md).
- **Status EWS Komposit (Ch. 6):** **EWS Tier 3 Red** — terkonfirmasi oleh `>= 2` sinyal independen (`Trailing DSCR 1,14x < 1,15x` selama 2 kuartal + lonjakan DSO `+32 hari` + depresiasi kurs `+8%`).
- **Output Kalkulator Deterministik Layer 2 (`[SYNTHETIC]` — Dihitung oleh Skrip Python Terverifikasi, Nol Aritmetika LLM):**

| Skenario / Opsi | Kurs USD/IDR | CFADS (USD jt) | Debt Service (USD jt) | DSCR (Layer 2) | Runway Kas Tak Terbatas |
|---|---:|---:|---:|---:|---:|
| **0. Baseline Masuk IC (`T0`)** | 16.000 | $28,00 | $19,85 | **1,41x** | 21,2 bulan |
| **1. Aktual TTM Q3–Q4 (Breach Kill Trigger `<1,15x`)** | 17.280 | $22,59 | $19,82 | **1,14x** | 8,8 bulan |
| **2. Stres Berat (`+15% FX, +150 bps SOFR, -12% Vol`)** | 18.400 | $20,59 | $20,29 | **1,02x** | 7,0 bulan |
| **3. Opsi A (Intervensi Terstruktur: 50% Hedge + 12 bln 50% Amort Deferral + 40% FX Pass-Through)** | 18.400 | $22,24 | $15,05 | **1,48x** | >24 bulan *(surplus)* |
| **4. Opsi B (Status Quo — Tunggu Pemulihan Q1)** | 18.400 | $20,59 | $20,29 | **1,02x** | 7,0 bulan *(kritis)* |
| **5. Opsi C (Deleveraging: Jual Parsial Aset Tangki Non-Inti, Lunasi $25 jt Utang USD)** | 18.400 | $20,59 | $15,54 | **1,33x** | 11,7 bulan |

- **Hasil Uji:** **PASS.** Aturan pemisahan *entry mandate floor* (`>= 1,25x`) vs. *operational kill trigger* (`< 1,15x` selama 2 kuartal) dan aturan *Zero LLM Arithmetic* bekerja tanpa ambiguitas.

---

### Tahap 4 — Red-Team Premortem
- **Rujukan Handbook:** [Ch. 7 §4 (*Cognitive Biases — Sunk-Cost / Prospect Theory Zombie Asset*)](../chapters/chapter-07/index.md), [Ch. 7 §5 (*20-Minute Red-Team Premortem*)](../chapters/chapter-07/index.md), [Pocket Card 1](../playbook/ic-question-bank.md), [Pocket Card 3](../playbook/anti-hallucination-prompt-cheatsheet.md).
- **Protokol Anti-Bias:** Sebelum membaca draf ringkasan AI, Independent Risk (`A`, Gate 4) mencatat pandangan independen terlebih dahulu (*blind first-pass*).
- **Premortem 20 Menit (*"Bayangkan 12 bulan dari sekarang EAET tetap gagal bayar meski Opsi A disetujui — mengapa?"*):**
  1. *Kegagalan Pass-Through:* Offtaker negara menolak penyesuaian tarif FX karena batas subsidi fiskal, sehingga arus kas IDR tetap tergerus.
  2. *Moral Hazard Manajemen:* Penundaan amortisasi 12 bulan tanpa kontrol kas ketat membuat manajemen menunda efisiensi modal kerja (*zombie-asset inertia*, Ch. 5).
  3. *Risiko Refinancing Klaster:* Penundaan pokok 50% hanya menggeser beban ke tahun berikutnya tanpa menurunkan leverage struktural.
- **Mitigasi yang Ditambahkan ke Opsi A:** Wajibkan *13-week cash-flow lockbox*, *independent CFO/CRO monitoring*, dan pemicu otomatis untuk mengaktifkan jalur Opsi C (*dual-track asset sale preparation*) jika kesepakatan kreditur belum ditandatangani dalam 45 hari.
- **Hasil Uji:** **PASS (Sangat Berguna),** namun ditemukan **Gap Minor** (tidak ada lembar kerja/template premortem mandiri di folder `templates/` — lihat §4).

---

### Tahap 5 — W5H1 Solution Brief *(Commissioning Kapabilitas EWS Portofolio)*
- **Rujukan Handbook:** [Ch. 8 §2 (*Three-Level Requirement Separation: Requirement Level 1/2/3*)](../chapters/chapter-08/index.md), [Ch. 8 §3–4 (`SB-EWI-001`)](../chapters/chapter-08/index.md), [W5H1 Solution Brief Template](../templates/w5h1-solution-brief.md), [Pocket Card 5](../playbook/w5h1-solution-brief-card.md), [Ch. 9–10 ENABLER Audits](../chapters/chapter-09/index.md), [Controlled Pilot Guide](../pilot/controlled-pilot-guide.md).
- **Penerapan Praktis (Ringkasan `SB-EWI-EAET-SYN` `[SYNTHETIC]`):**
  - **Requirement Level 1 (`A`: Investment Director; `R`: Advisor):** Deteksi tekanan likuiditas & FX portofolio 1–2 kuartal lebih awal sebelum menyentuh *kill trigger* `< 1,15x`; nol otonomi eksekusi AI.
  - **Requirement Level 2 (W5H1 Bridge; Legal/Compliance `A` Gate 1):**
    - *WHAT:* Intelijen peringatan dini portofolio bulanan/mingguan (kas 13-mingguan, DSO, FX, DSCR deterministik). Out-of-scope: pemberitahuan kreditur otomatis atau keputusan restrukturisasi otonom.
    - *WHY:* Laporan kuartalan terlambat 60–90 hari; target berbasis *outcome* (penurunan *rework* memo & peningkatan *early-warning lead time* berpasangan dengan batas *false-alarm*).
    - *WHO:* Investment Director (`A` Gate 2/5), Legal/Compliance (`A` Gate 1), Independent Risk (`A` Gate 4), Portfolio Lead (`A` Gate 3), Advisor (`R`), IT/Vendor (`R` Requirement Level 3 saja — tidak pernah `A`), AI (`Tool Only`).
    - *WHERE:* Pemantauan pasca-investasi Indonesia; pisahkan `Data Tier 1` (makro publik) vs. `Data Tier 3` (operasi portofolio, *External-AI Egress = DENIED* tanpa izin tertulis Gate 1); peta regulasi 4-tier (UU PDP binding sejak 17 Okt 2024; `PP No. 33/2026` *secondary-reported* menunggu verifikasi JDIH; POJK 11/2022 IT perbankan komersial; panduan OJK Apr 2025).
    - *WHEN:* Mengikuti lini masa kanonik Ch. 12 & Pilot Guide — **Days 1–30** (baseline 30 hari, W5H1, `OD-01`–`OD-07`, Gate 1) → **Days 31–60** (Stage A Replay + Stage B Non-Binding Shadow Mode + **wajib Day-60 Gate 2**) → **Days 61–90** (Phase 3 Operationalization setelah `GO`/`SCALE`, atau kalibrasi tunggal `REVISE`).
    - *HOW:* Nol aritmetika LLM (`OD-05` toleransi `±0,01x` DSCR), sitasi sumber primer, flag otomatis `STALE / UNKNOWN`, routing `EWS Tier 1/2/3`, dan uji penerimaan `AT-01`–`AT-08`.
  - **Requirement Level 3 (`R`: IT/Vendor):** Diserahkan *hanya* setelah `OD-01`–`OD-07` ditutup melalui [Technical Reference Index](../references/technical-reference-index.md).
- **Hasil Uji:** **PASS dengan Catatan Operasional (Gap 4):** Secara struktural W5H1 sangat bersih berkat pemisahan `Requirement Level 1/2/3`, `Gate Tier`, `EWS Tier`, dan `Data Tier`. Namun dalam krisis likuiditas *live*, Investment Director butuh keputusan dalam 7–14 hari sementara siklus commissioning W5H1 + pilot membutuhkan 60 hari — handbook belum memiliki panduan singkat *"Crisis-Now vs. Capability-Later"* untuk memisahkan kedua jalur ini secara eksplisit.

---

### Tahap 6 — Decision Memo & Calibrated Decision Record
- **Rujukan Handbook:** [Ch. 6 §3 (*Anti-Advocacy Decision Memo*)](../chapters/chapter-06/index.md), [Pocket Card 2 (*1-Page Executive Brief*)](../playbook/one-page-executive-brief.md), [Ch. 11 §5.2 (*Calibrated Decision Record*)](../chapters/chapter-11/index.md).
- **1-Page Executive Brief (`DR-SYN-2026-001` — Ringkasan Kartu 2):**
  - *Bottom Line:* Setujui **Opsi A (Intervensi Terstruktur + Dual-Track Persiapan Opsi C)** dibanding Status Quo (Opsi B) atau penjualan tergesa-gesa (Opsi C tunggal). Kemampuan mempertahankan `Trailing TTM DSCR >= 1,15x` hingga pertengahan 2027 dinilai **Likely (55–80%)** dengan **Moderate Confidence** (dibatasi oleh 2 `Unknown` High-VoI).
  - *3 Opsi Terpisah:* Opsi A (`Stressed DSCR 1,48x`), Opsi B (`1,02x` — ditolak), Opsi C (`1,33x` — disiapkan sebagai *dual-track fallback*).
  - *Pre-Committed Kill Trigger:* Aktifkan eksekusi penuh Opsi C (penjualan aset tangki non-inti) jika (1) *term-sheet* kreditur Opsi A gagal ditandatangani dalam **45 hari kalender**, atau (2) *unrestricted cash* turun di bawah **USD 4,0 juta**.
- **Calibrated Decision Record (Ch. 11 §5.2):**
  - **Decision ID:** `DR-SYN-2026-001` | **Materiality Gate:** `Gate Tier 3` (Investment Director / IC Formal Multi-Person HITL) | **Data Class:** `Data Tier 3`
  - **Named Accountable Owner (`A` — Gate 5):** Investment Director / IC Chair *(satu manusia tunggal)*
  - **Brier-Scorable Forecast Specification:**
    - *Falsifiable Binary Event:* `"EAET mempertahankan trailing TTM DSCR >= 1,15x pada sertifikat kepatuhan kreditur Q2 2027 tanpa penarikan DSRA."`
    - *Resolution Criteria & Source:* Sertifikat kepatuhan kreditur Q2 2027 yang direkonsiliasi auditor.
    - *Fixed Calendar Evaluation Date:* **`2027-07-31`** *(tanggal kalender tetap dikunci saat keputusan — bukan label generik `T + 6 months`)*.
    - *Stated Probability:* `Likely (55–80%)`, midpoint `p = 0,675` (resolusi biner `o ∈ {0, 1}`).
  - **Override Status:** `Aligned` *(jika Investment Director memilih Opsi B Status Quo melawan flag EWS Tier 3 Red, wajib dicatat sebagai `Overridden` lengkap dengan alasan *off-model* dan kontrol kompensasi)*.
  - **Independent Risk Sign-Off (`A` Gate 4) & Legal/Compliance Sign-Off (`A` Gate 1):** Tercatat eksplisit.
- **Hasil Uji:** **PASS dengan Temuan Gap (Gap 2 & Gap 3):** Format Decision Record di Ch. 11 §5.2 sangat tajam, tetapi `templates/decision-record.md` di repository ternyata adalah template ADR Book OS (bukan Decision Record investasi Ch. 11), dan checklist Pre-Vote Audit Pocket Card 2 masih berorientasi *pre-investment new deal*.

---

### Tahap 7 — Governance, RACI, Human Oversight & Tindak Lanjut
- **Rujukan Handbook:** [Ch. 11 §3–4 (*3-Tier Gate Model & Gate-Separated RACI*)](../chapters/chapter-11/index.md), [Ch. 12 §4 (*Living Playbook Maintenance Cycle — Event-Driven Triggers*)](../chapters/chapter-12/index.md).
- **Pemetaan RACI Kasus EAET:**
  - **Gate 1 (Privasi, External-AI & ACL):** Legal & Compliance (`A`); IT (`R` kontrol teknis).
  - **Gate 2 (W5H1 EWS Brief & Pilot Go/Kill):** Investment Director (`A`); Advisor (`R`).
  - **Gate 3 (Eksekusi Paket Operasi & Model Deterministik):** Portfolio Lead (`A`; Analis `R`).
  - **Gate 4 (Validasi Risiko Independen, Red-Team & Override-KRI):** Independent Risk (`A`); Advisor (`R` koordinasi).
  - **Gate 5 (Keputusan Intervensi / Restrukturisasi EAET):** Investment Director / IC Chair (`A`); Advisor (`R` memo & logging); Portfolio Lead (`R` eksekusi).
  - **AI-IDSS System:** Strictly *Tool / Telemetry Only* (tidak pernah `R` atau `A`).
- **Tindak Lanjut (Ch. 12 §4):** Karena insiden ini memicu *Event-Driven Trigger #2 (Macro/FX Regime Shift)* dan *#4 (Near-Miss Liquidity Squeeze)*, Advisor memicu pembaruan checklist EWS pasca-krisis serta memantau *Override-KRI* dan *Brier calibration* pada `2027-07-31`.
- **Hasil Uji:** **PASS (Sangat Kokoh).** Tidak ditemukan konflik otoritas antar-gate maupun celah *rubber-stamping*.

---

## 3. Ringkasan Hasil Pengujian per Tahap

| Tahap Alur | Status Uji | Bagian yang Mudah Diterapkan | Kendala / Gap Ditemukan |
|---|---|---|---|
| **1. Problem ID & Strategic Intelligence** | **PASS** | Stage 0 Framing Charter (Ch. 1) & PIRs (Ch. 3) sangat jelas dan langsung dapat dipakai. | Belum ada file template Stage 0 standalone di `templates/` (`Gap 1`). |
| **2. Data & Evidence (`Fact/Assumption/Unknown`)** | **PASS** | Claim typing (Ch. 2), VoI Decision-Flip (Card 4), dan `Data Tier 1–4` (Ch. 10) bekerja mulus. | Tidak ada gap substansial. |
| **3. Investment / Risk Intelligence & Skenario** | **PASS** | Pemisahan `>= 1,25x` entry floor vs. `< 1,15x` kill trigger dan aturan *Zero LLM Arithmetic* sangat presisi. | Pengulangan ringan aturan EWS `>= 2` sinyal & `STALE` di beberapa bab (`Gap 5`). |
| **4. Red-Team Premortem** | **PASS** | Protokol 20 menit + *blind first-pass* (Ch. 7) langsung membongkar risiko *zombie-asset* dan kegagalan *pass-through*. | Belum ada lembar kerja/template premortem standalone di `templates/` (`Gap 1`). |
| **5. W5H1 Solution Brief** | **PASS (Catatan)** | Pemisahan `Requirement Level 1/2/3`, `Gate Tier`, `EWS Tier`, dan `Data Tier` sangat bersih dan bebas ambiguitas. | Belum ada aturan singkat *"Crisis-Now vs. Capability-Later"* untuk krisis portofolio mendesak (`Gap 4`). |
| **6. Decision Memo & Decision Record** | **PASS (Catatan)** | Card 2 (1-page brief) & Ch. 11 §5.2 Decision Record (termasuk fixed-date Brier) sangat praktis. | Bentrok penamaan `templates/decision-record.md` (ADR Book OS) vs. Investment Decision Record Ch. 11 (`Gap 2`); Card 2 Pre-Vote Audit condong ke *pre-investment* (`Gap 3`). |
| **7. Governance, RACI & Follow-Up** | **PASS** | Gate-Separated RACI (Gates 1–5) dan pemicu pemeliharaan Ch. 12 konsisten 100%. | Tidak ada gap substansial. |

---

## 4. Gap Operasional yang Ditemukan & Rekomendasi Prioritas *(Tahap Validasi — Belum Diubah)*

### Prioritas Tinggi (High Operational Usability Impact)
1. **`Gap 2` — Bentrok Penamaan & Ketidakhadiran Template Standalone `Investment Decision Record`:**
   - *Fakta di Repo:* [`templates/decision-record.md`](../templates/decision-record.md) adalah template **ADR Book OS** (untuk keputusan arsitektur buku), sedangkan template **Calibrated Investment Decision Record** (dengan PROV-DM, `Gate Tier`, `Data Tier`, fixed-date Brier, override, dan post-vote handoff) hanya berada di dalam blok kode [Ch. 11 §5.2](../chapters/chapter-11/index.md). Bahkan `chapters/chapter-11/brief.md` L26 masih merujuk ke `templates/decision-record.md`.
   - *Rekomendasi:* Buat template investasi standalone `templates/investment-decision-record.md` (terpisah dari ADR Book OS `templates/decision-record.md`) dan tautkan dari Ch. 11 §5.2, Card 2, serta Controlled Pilot Guide.
2. **`Gap 4` — Belum Ada Panduan Singkat *"Crisis-Now vs. Capability-Later"* (Ch. 5 / Ch. 8 / Ch. 12):**
   - *Fakta:* Saat portofolio mengalami krisis likuiditas *live* (horison keputusan 7–14 hari), Advisor tidak bisa menunggu siklus W5H1 + pilot 60 hari untuk memutuskan intervensi.
   - *Rekomendasi:* Tambahkan satu kotak catatan 3–4 baris di Ch. 8 atau Ch. 12 yang menegaskan bahwa **krisis portofolio berjalan dieksekusi segera dengan model deterministik eksisting + Pocket Cards 1–4**, sementara **W5H1 Solution Brief dibuka secara paralel** untuk mencegah titik buta berikutnya.

### Prioritas Menengah (Medium Operational Usability Impact)
3. **`Gap 1` — Template Standalone untuk Stage 0 Framing Charter & Red-Team Premortem:**
   - *Fakta:* Saat ini hanya W5H1 (`templates/w5h1-solution-brief.md`) yang memiliki template investasi siap salin di `templates/`. Advisor harus menyalin struktur Stage 0 Framing (Ch. 1) dan Red-Team Premortem (Ch. 7) dari teks bab.
   - *Rekomendasi:* Pertimbangkan menambahkan 2 lembar kerja 1-halaman ringan (`templates/decision-framing-charter.md` dan `templates/red-team-premortem.md`) pada paket pemeliharaan berikutnya tanpa menambah bab baru.
4. **`Gap 3` — Keseimbangan Pre-Vote Audit di Pocket Card 2 untuk Kasus Pasca-Investasi:**
   - *Fakta:* Checklist Pre-Vote Audit di [`playbook/one-page-executive-brief.md`](../playbook/one-page-executive-brief.md) L48–52 sangat kuat untuk transaksi baru (*VDR / signed contract / NDA*), tetapi belum menyebut verifikasi *covenant waiver / lender consent / board rights* untuk intervensi portofolio pasca-investasi.
   - *Rekomendasi:* Tambahkan satu frasa ringkas `"(or covenant/lender-consent & board-rights status for portfolio interventions)"` pada butir audit kontrak/legal Card 2.

### Prioritas Rendah (Low / Observasi — Tidak Wajib Diubah)
5. **`Gap 5` — Pengulangan Ringan Aturan Inti Antar-Dokumen:**
   - *Fakta:* Aturan komposit `>= 2` sinyal EWS, `STALE / UNKNOWN`, dan *Zero LLM Arithmetic* muncul berulang di Ch. 6, Ch. 8, Ch. 11, Pocket Cards, dan Pilot Guide. Ini membantu keterbacaan mandiri per dokumen, sehingga **tidak perlu dihapus** — cukup dijaga konsistensinya bila ada pembaruan ambang batas.

---

## 5. Kesimpulan Validasi Task 32

**Verdict Walkthrough:** **`PASS — OPERASIONAL & DAPAT DITERAPKAN UTUH`**

Handbook AI-IDSS berhasil memandu skenario krisis likuiditas & FX infrastruktur pasca-investasi (`EAET` sintetis) secara utuh dari **Stage 0 Framing → Epistemic/VoI Audit → Analisis Skenario Deterministik Layer 2 → Red-Team Premortem → W5H1 Solution Brief → 1-Page Executive Brief & Calibrated Decision Record → Gate-Separated RACI & Follow-Up** tanpa kontradiksi arsitektur, tanpa kebocoran aritmetika LLM, dan tanpa ambiguitas otoritas manusia (`A`). Lima gap yang tercatat di §4 bersifat peningkatan kepraktisan (*usability & template ergonomics*) yang dapat ditindaklanjuti secara terukur pada task perbaikan terpisah apabila disetujui.
