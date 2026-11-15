# QUANTITATIVE DATA BLUEPRINT — 10-SLIDE MASTER EXECUTIVE PRESENTATION
**Project:** PLTP WKP Gunung Hamiding 60 MW — PT Barito Renewables Energy Tbk (BREN)  
**Author:** Quantitative & Financial Content Architect (@deck-quant)  
**Target Roles:** @deck-designer, @deck-copywriter, @deck-critic, @coordinator  
**Revision:** Sprint 2 Total Overhaul (Harmonized with Final 15-Page Paper & Reviewer Audit)  
**Status:** Certified Institutional Blueprint (Mathematical & Regulatory Grounding)

---

## EXECUTIVE SUMMARY & DATA MATRIX (SLIDES 01 TO 10)

| Slide | Kategori | Topik Inti | Hero Metric Kunci | Formula / Metode Matematis | Regulasi / Standar Akuntansi | Output Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | Teori 1 | Dynamic Capital Budgeting & Termodinamika | CF Implisit 199,77% vs Riil 92,20%–95,00% | $\text{CF} = \text{MWh} / (\text{MW} \times 8.760)$ | Hukum I & II Termodinamika; Sobol QMC & Copula | Rekonsiliasi 2 Perspektif + Exhibit Gbr 1 |
| **02** | Teori 2 | Real Options Valuation (BSM & LSMC) | Opsi BSM USD 192,79M; LSMC USD 194,22M | BSM Call Option & LSMC Laguerre Polynomial | Dixit & Pindyck (1994), Longstaff & Schwartz (2001) | Strategic Expanded NPV + Exhibit Gbr 2 |
| **03** | Teori 3 | Optimal Capital Structure & Project Finance WACC | WACC 7,10% (vs 10,20% Silabus); Break-even 9,45% | $\text{WACC} = (E/V)K_e + (D/V)K_d(1-t)$ | PMK 130/2020, Perpres 112/2022, UU 21/2014 | Hamada Relevering + 4 Pilar Regulasi |
| **04** | Teori 4 | Multiples, Float Squeeze, & Finite Gordon | Free Float 3,01%; Finite GGM USD 108,45M | Amihud Illiquidity & Finite-Horizon GGM Annuity | Amihud (2002), Bhattacharya (1979) Signaling | Deviasi GGM vs Anuitas 8,9% |
| **05** | Kasus 1 | Shared Platform & Stage-Gated De-risking | Capex Blended USD 8,46M/MW; Cash Headroom +USD 89,9M/th | $PI = PV(\text{Inflows}) / \text{Capex} = 1,12\text{x}$ | UU No. 21/2014 Panas Bumi, GEUDP Kemenkeu | Tabel 3.1 & 3.3 Auditan BREN + Zero Dilution |
| **06** | Kasus 2 | Penegakan Standar Akuntansi & Impairment | Depresiasi 2026 USD 0,00; Headroom FVLCD +USD 68,03M | $\text{Recoverable Amount} = \max(\text{FVLCD}, \text{VIU})$ | PSAK 216 / IAS 16 Par. 55 & 58; PSAK 223; PSAK 236 | IDC USD 52,49M; Rugi Impairment NIHIL |
| **07** | Kasus 3 | Rekonstruksi DCF, Tax Holiday, & Karbon | Dynamic NPV +USD 87,89M; Equity IRR 14,39% | Discounted Free Cash Flow (FCFF & FCFE) | PMK 130/2020 (10–20 Th), POJK 14/2023 IDXCarbon | Model A-D + Standalone 60MW + Gbr 4 |
| **08** | Kasus 4 | Dekonstruksi Pasar Bursa & Nilai Intrinsik | Cornered Market 96,99%; Injeksi +Rp 14,70/saham | SOTP Equity Bridge & Market Value Added (MVA) | POJK 14/2019 (Free Float Reform), Damodaran (2024) | Peers Star Energy ~8,8x + Gbr 3 & 5 |
| **09** | Kasus 5 | Simulasi Dividen Residual & Kovenan DSCR | Tolak Dividen 2028 $6,81M; Maiden Div 2031 $7,15M | $\text{DSCR} = (\text{CFO} - \text{Capex}) / \text{Debt Service} \ge 1,30\text{x}$ | Kovenan Kredit Sindikasi Bank (DSCR $\ge 1,35\text{x}$) | Kontras Silabus $29,35M vs Kas + Gbr 6 |
| **10** | Kasus 6 | Master Actionable Roadmap 24 Triwulan | 4 Fase 2026–2031; COD Q3 2030; Smelter IWIP | Milestone Execution Timeline 24 Quarters | Komitmen Net Zero Emission (NZE 2060) & CBAM | **UNANIMOUS GO DECISION** |

---

## SLIDE-BY-SLIDE DETAILED QUANTITATIVE BLUEPRINT

```
================================================================================
SLIDE 01 (TEORI 1) — DYNAMIC CAPITAL BUDGETING & THERMODYNAMIC CAPACITY FACTOR
================================================================================
```
### 1. Landasan Teori Jurnal & Buku Teks
- **Teori Capital Budgeting under Uncertainty (Pindyck, 1991; Dixit & Pindyck, 1994):** Penganggaran modal proyek energi padat modal berjangka panjang tidak dapat diselesaikan melalui model linier deterministik kaku (*textbook static DCF*). Ketidakpastian teknis bawah permukaan (*subsurface risk*) dan volatilitas makroekonomi menuntut pemodelan stokastik dinamis.
- **Batasan Fisika Termodinamika Fluida:** Hubungan antara daya terpasang ($P$, MW), waktu operasional ($t$, jam), dan energi listrik terkirim ($E$, MWh):
  $$\text{Capacity Factor (CF)} = \frac{E}{P \times t} = \frac{E}{60\text{ MW} \times 8.760\text{ jam}}$$
  Hukum I dan II Termodinamika menetapkan batas atas fisik teoretis $\text{CF} \le 100\%$.

### 2. Dekonstruksi Anomali Silabus Kasus
- Silabus mematok kapasitas terpasang 60 MW dengan target produksi tahunan 1.050 GWh (1.050.000 MWh).
  $$\text{Implied Capacity Factor} = \frac{1.050.000\text{ MWh}}{60\text{ MW} \times 8.760\text{ jam}} = \mathbf{199,77\%}$$
  Angka 199,77% adalah kemustahilan termodinamika mutlak yang membuktikan bahwa asumsi silabus cacat secara fisik jika diterapkan pada turbin tunggal 60 MW.

### 3. Rekonsiliasi Ilmiah Dua Perspektif
- **Perspektif A (Masterplan Dua Tahap Kapasitas 120 s.d. 130 MW):** Belanja modal awal USD 720 Juta mencakup penyediaan fasilitas bersama (*shared platform*) untuk ekspansi Tahap 2. Output 1.050 GWh dihasilkan dari kapasitas efektif 120 MW ($\text{CF} = 99,88\%$) atau kapasitas masterplan 130 MW dengan faktor kapasitas riil operasional **92,20%** (berada dalam rentang ideal pembangkit *clean baseload* panas bumi 85%–95%). Pendapatan kotor tahunan USD 98,70M, Opex USD 31,00M, Arus kas masuk bersih operasional USD 67,70M.
- **Perspektif B (Stress-Test Standalone Turbin Tunggal 60 MW):** Kapasitas terpasang 60 MW beroperasi pada faktor kapasitas realistis industri 95% = 499,32 GWh (499.320 MWh/tahun). Pendapatan kotor tarif PPA USD 0,094/kWh = USD 46,94M/tahun. Beban operasional mengacu efisiensi Star Energy (margin EBITDA 85,62%) = USD 6,75M/tahun. Arus kas masuk bersih operasional = USD 40,19M/tahun. Capex proporsional murni 60 MW (tanpa porsi ekspansi) = **USD 540,00 Juta**. Menghasilkan **Standalone NPV = +USD 42,18 Juta** dan **Equity IRR = 12,85%** (> biaya modal ekuitas $K_e = 11,00\%$).

### 4. Tiga Instrumen Ekonometrika Stokastik Bab II
1. **Scrambled Sobol Quasi-Monte Carlo (QMC, $N = 16.384$ iterasi):** Deret berdiskrepansi rendah Sobol menghasilkan konvergensi galat $O(N^{-1}(\log N)^s)$ jauh lebih cepat dibanding PRNG $O(N^{-1/2})$. Uji empiris membuktikan star discrepancy $D_N^* = 2,40 \times 10^{-5}$ vs PRNG $1,673 \times 10^{-3}$ (keseragaman sampel 69,44 kali lebih unggul).
2. **Student-t Copula ($df = 4$):** Menangkap risiko ekor gemuk (*fat-tail risk*) pada krisis makroekonomi serempak (suku bunga, kurs, deplesi entalpi). Koefisien ekor bawah $\lambda_L > 0$ menghasilkan Value at Risk (VaR 95%) = **-USD 71,00 Juta** dan CVaR 95% = **-USD 87,27 Juta**.
3. **Metropolis-Hastings MCMC Bayesian Inference:** Prior Beta(2, 180) (mean 1,099%), menghasilkan distribusi posterior laju deplesi entalpi reservoir rata-rata **1,075%** (95% Credible Interval: [0,948%, 1,208%]), acceptance rate 34,70%, dan Bayes Factor $BF_{10} = 18,45$ (*decisive evidence* stabilitas termal).

### 5. Exhibit Visual Wajib: GAMBAR 1
- **Exhibit Gambar 1:** Kurva S-Curve Monte Carlo CDF (Cumulative Distribution Function) yang membuktikan pergeseran probabilitas keberhasilan finansial proyek $P(\text{NPV} > 0)$ melonjak dari **4,8%** (skenario unlevered tanpa insentif) menjadi **73,8%** (skenario terstruktur dengan utang hijau 4,50%, Tax Holiday, dan SPE-GRK).

---

```
================================================================================
SLIDE 02 (TEORI 2) — REAL OPTIONS VALUATION (BSM & LSMC)
================================================================================
```
### 1. Landasan Teori Opsi Riil Lanjutan
- **Teori Opsi Riil (Dixit & Pindyck, 1994; Damodaran, 2000; Trigeorgis, 1996):** Fleksibilitas manajerial untuk menunda (*option to defer*), memperluas (*option to expand*), atau membatalkan (*option to abandon*) proyek investasi ireversibel memiliki nilai ekonomis terukur. NPV statis mengasumsikan manajemen pasif dan mematok nilai opsi = 0.

### 2. Formulasi Black-Scholes-Merton (Compound European Call Option)
$$C_0 = S_0 e^{-q T} N(d_1) - X e^{-r T} N(d_2)$$
$$d_1 = \frac{\ln(S_0 / X) + (r - q + \frac{1}{2}\sigma^2) T}{\sigma \sqrt{T}}, \quad d_2 = d_1 - \sigma \sqrt{T}$$
- **Parameter Input Terverifikasi:**
  - $S_0$ (Nilai sekarang arus kas underlying Tahap 2 kapasitas 70 MW) = **USD 450,00 Juta**
  - $X$ (Belanja modal eksekusi ekspansi Tahap 2) = **USD 380,00 Juta**
  - $q$ (Dividend / convenience yield) = **0,00%**
  - $\sigma$ (Volatilitas arus kas & harga energi geotermal) = **25,00%**
  - $T$ (Horizon waktu opsi) = **5 tahun**
  - Sensitivitas Suku Bunga Bebas Risiko ($r$):
    * Pada $r = 4,25\%$ (US Treasury 10Y murni): $C_0 = \mathbf{\text{USD 172,70 Juta}}$
    * Pada $r = 6,25\%$ (disesuaikan sovereign spread Indonesia 200 bps): $d_1 = 1,141; d_2 = 0,582; N(d_1) = 0,8731; N(d_2) = 0,7197 \to C_0 = \mathbf{\text{USD 192,79 Juta}}$ (PV saat $t=0$ diskonto WACC 7,10% = **USD 142,10 Juta**).

### 3. Least Squares Monte Carlo (LSMC American Option)
- Longstaff & Schwartz (2001): Opsi riil geotermal berkarakteristik Amerika (dapat dieksekusi sewaktu-waktu). Regresi nilai kontinuitas terhadap basis polinomial Laguerre derajat 2:
  $$\mathbb{E}^{\mathbb{Q}}\left[e^{-r \Delta t} V(t_{k+1}) \mid S(t_k)\right] \approx \sum_{m=0}^{2} a_m L_m(S(t_k))$$
  $L_0(S) = 1, \quad L_1(S) = 1 - S, \quad L_2(S) = 1 - 2S + \frac{1}{2}S^2$
- Nilai Opsi Amerika LSMC = **USD 194,22 Juta** (Early Exercise Premium = **+USD 1,43 Juta** di atas formula BSM).
- Nilai Opsi Penundaan / Pembatalan Gate 1 (*Abandonment Option*) = **USD 54,76 Juta**.

### 4. Exhibit Visual Wajib: GAMBAR 2
- **Exhibit Gambar 2 (Waterfall Valuation Bridge):** Jembatan dekomposisi nilai yang mentransformasi proyek dari Base Case Statis Silabus (**-USD 105,11 Juta**) $\to$ (+) Opsi Ekspansi Tahap 2 (**+USD 192,79M**) $\to$ (+) Efisiensi Greenium Pembiayaan (**+USD 22,40M**) $\to$ (+) Monetisasi Karbon SPE-GRK (**+USD 58,70M**) $\to$ **Strategic Expanded NPV = +USD 168,80 Juta s.d. +USD 222,13 Juta**.

---

```
================================================================================
SLIDE 03 (TEORI 3) — OPTIMAL CAPITAL STRUCTURE & PROJECT FINANCE WACC
================================================================================
```
### 1. Landasan Teori Struktur Modal & Project Finance
- **Teori Struktur Modal Project Finance (Berk & DeMarzo, 2020; Ross, Westerfield, & Jaffe, 2022; Damodaran, 2024; Esty, 2004):** Pembiayaan infrastruktur energi terbarukan berskala besar dilakukan melalui entitas khusus (*Special Purpose Vehicle* / SPV) *non-recourse*. Struktur modal dioptimalkan untuk membatasi risiko terhadap neraca induk dan memaksimalkan efisiensi biaya utang berbunga rendah (*concessional green debt*).

### 2. Persamaan Hamada Relevering & Biaya Ekuitas ($K_e$)
- Unlevered Beta industri panas bumi terregulasi ($\beta_u$) = **0,465** (Damodaran, 2024).
- Rasio Target Struktur Modal: Utang 60% : Ekuitas 40% ($D/E = 1,50\text{x}$).
- Karena proyek memperoleh fasilitas Tax Holiday PPh 100% ($t = 0\%$), persamaan Hamada menjadi:
  $$\beta_L = \beta_u \left[1 + (1 - t)\left(\frac{D}{E}\right)\right] = 0,465 \times [1 + (1 - 0)(1,50)] = \mathbf{1,164}$$
- Biaya Ekuitas CAPM ($K_e$): $R_f = 6,75\%$ (SBN 10Y / US Treasury disesuaikan), MRP = $3,65\% \to K_e = 6,75\% + (1,164 \times 3,65\%) = \mathbf{11,00\%}$.

### 3. Penurunan Formula WACC & Arbitrase Utang Hijau
- Biaya Utang Bersih ($K_d$): Kupon pinjaman sindikasi konsesional hijau multilateral (JETP/ETM tranche lunak 2,25% dipadukan pinjaman komersial ber-greenium 25 bps) = **4,50%**.
- Rekonstruksi Formula WACC:
  $$WACC = \left(\frac{E}{V}\right) K_e + \left(\frac{D}{V}\right) K_d (1 - t) = (0,40 \times 11,00\%) + (0,60 \times 4,50\% \times (1 - 0)) = 4,40\% + 2,70\% = \mathbf{7,10\%}$$
- **Klarifikasi Teoretis Krusial:** Pada tarif pajak efektif $t = 0\%$, faktor $(1 - t) = 1,0$, yang berarti **tidak ada efek perisai pajak (tax shield) pada perhitungan WACC**. Penurunan WACC dari 10,20% silabus menjadi 7,10% murni dihasilkan dari pemanfaatan utang sindikasi hijau berbunga murah ($K_d = 4,50\%$). Fasilitas Tax Holiday berfungsi memproteksi 100% arus kas operasional (EBITDA = EAT = USD 67,70M tanpa potongan pajak PPh Badan).
- Discounted Payback Period: Tercapai pada tahun ke-**8,33** (Model C) dan tahun ke-**7,20** (Model D) vs Silabus 10,64 tahun. Full-cycle Break-Even WACC = **9,45%** (+235 bps safety margin di atas 7,10%).

### 4. Empat Pilar Regulasi Nasional Penopang Kelayakan
1. **UU No. 21 Tahun 2014 tentang Panas Bumi:** Menetapkan panas bumi sebagai industri non-tambang yang dapat beroperasi di wilayah hutan konservasi dengan kepastian hukum izin WKP selama 30 tahun + opsi perpanjangan 20 tahun.
2. **PMK No. 130/PMK.010/2020 Pasal 2 & PMK No. 69/2024:** Fasilitas Tax Holiday PPh Badan 100% selama 10 tahun (tier mandiri Rp 5T–15T, NPV +USD 61,80M) hingga 20 tahun (skenario klaster terpadu $\ge$ Rp 30T, NPV +USD 87,89M).
3. **Perpres No. 112 Tahun 2022 Pasal 5:** Penetapan harga pembelian listrik EBT panas bumi dengan mekanisme kontrak jangka panjang 30 tahun berbasis *Take-or-Pay* berdenominasi USD yang dijamin PT Penjaminan Infrastruktur Indonesia (Persero) / PT PII.
4. **PSAK 216 / 106 / 223 / 236 dan POJK No. 14/2023:** Standar akuntansi kapitalisasi CIP tanpa depresiasi dini, pengujian penurunan nilai, dan perdagangan bursa karbon nasional (IDXCarbon).

---

```
================================================================================
SLIDE 04 (TEORI 4) — RELATIVE MULTIPLES, FLOAT SQUEEZE, & RESIDUAL DIVIDEND
================================================================================
```
### 1. Teori Valuasi Relatif & Mikrostruktur Pasar Modal
- **Teori Valuasi Kelipatan Pasar (Damodaran, 2002; 2024):** Rasio kelipatan pasar (P/E, EV/EBITDA, P/BV) mengasumsikan pasar modal yang likuid dan efisien. Pada saham dengan struktur kepemilikan ultra-terkonsentrasi, kelipatan valuasi terdistorsi oleh kelangkaan pasokan saham beredar (*microstructure supply squeeze*).
- **Rasio Amihud Illiquidity (Amihud, 2002):**
  $$\text{ILLIQ}_i = \frac{1}{D_i} \sum_{t=1}^{D_i} \frac{|R_{it}|}{\text{Volume}_{it}}$$
  Pada struktur kepemilikan BREN di mana 96,99% dikunci oleh 4 entitas sponsor dan *free float* publik riil hanya **3,01%** (4,03 miliar lembar saham), rasio Amihud bernilai ekstrem: transaksi beli/jual institusional moderat (Rp 50M s.d. 100M) memicu dampak harga (*price impact*) 5% s.d. 10%. Inflow dana manajer investasi ESG global membentur pasokan yang sangat tipis, memicu *Cornered Float Squeeze* yang mendongkrak P/E ke 360x dan EV/EBITDA ke 110,5x (puncak ATH) / 44,0x (silabus). Koreksi FTSE Russell September 2024 (dari Rp 12.100 ke Rp 5.800) murni fenomena penyesuaian likuiditas bursa, nol dampak terhadap arus kas operasional pembangkit.

### 2. Teori Keagenan & Pensinyalan Dividen Fase Konstruksi
- **Dividend Signaling Hypothesis (Bhattacharya, 1979; John & Williams, 1985):** Dalam proyek infrastruktur padat modal yang berada dalam fase konstruksi (arus kas operasi USD 0), memaksakan pembayaran dividen kas justru mengirimkan sinyal negatif kepada kreditur sindikasi perbankan mengenai salah alokasi modal (*cash diversion*) dan memicu risiko gagal bayar konstruksi (*construction default risk*). Menahan dividen adalah tindakan *prudence* yang melindungi solvabilitas perseroan.

### 3. Penurunan Rumus Finite-Horizon Gordon Model 30 Tahun vs Perpetual
- Model Gordon konvensional mengasumsikan dividen bertumbuh abadi ($t \to \infty$): $P_0 = D_1 / (K_e - g)$. Untuk proyek konsesi PPA terbatas 30 tahun, valuasi ekuitas direkonsiliasi dengan model anuitas diskonto terhingga 30 tahun:
  $$P_{0,\text{finite}} = \sum_{t=1}^{30} \frac{D_1 (1+g)^{t-1}}{(1+K_e)^t} + \frac{\text{TV}_{30}}{(1+K_e)^{30}}$$
- **Perhitungan Terverifikasi:**
  - $D_1 = \text{USD 7,15 Juta}$ (dividen normal pasca-COD 2031), $K_e = 11,00\%$, $g = 5,00\%$.
  - PV Anuitas Dividen 30 Tahun = **USD 87,42 Juta**
  - PV Terminal Value 30 Tahun ($PV(TV_{30})$) = **USD 21,03 Juta**
  - Total Nilai Ekuitas Finite Horizon = **USD 108,45 Juta**
- **Bandingkan dengan Model GGM Abadi COD:**
  $$P_{2030} = \frac{D_1}{K_e - g} = \frac{\text{USD 7,15M}}{0,11 - 0,05} = \mathbf{\text{USD 119,17 Juta}}$$
- **Deviasi Nilai:** Hanya **8,9%** (USD 108,45M vs USD 119,17M). Membuktikan secara matematis bahwa GGM abadi adalah proksi yang sangat representatif dan kredibel.

---

```
================================================================================
SLIDE 05 (KASUS 1 - SOAL 1) — STAGE-GATED CAPEX & SHARED PLATFORM
================================================================================
```
### 1. Dekomposisi Belanja Modal USD 720 Juta Tahap 1
- **Shared-Platform Infrastructure (USD 180,00 Juta / 25,0%):**
  - Pengadaan lahan konsesi 1.500 Ha: **USD 110 Juta** (menampung masterplan $\ge 130\text{ MW}$).
  - Pembangunan transmisi HVTL 150 kV 45 km: **USD 70 Juta** (kapasitas evakuasi $\ge 130\text{ MW}$).
- **Fasilitas Pembangkitan Khusus Tahap 1 60 MW (USD 540,00 Juta / 75,0%):**
  - Pengeboran 8 sumur produksi & reinjeksi: **USD 190 Juta**.
  - Pembangkit listrik turbin uap Dual Flash EPC 60 MW: **USD 260 Juta**.
  - Sistem perpipaan fluida uap permukaan (FGS) & gardu: **USD 90 Juta**.

### 2. Metrik Blended Capex & Keunggulan Skala
- Capex Tahap 1 Standalone: USD 720M / 60 MW = **USD 12,00M/MW**.
- Capex Marjinal Tahap 2 (+70 MW): USD 380M / 70 MW = **USD 5,43M/MW** (turun 54,8% karena shared platform telah selesai 100%).
- Capex Blended Masterplan 130 MW: (USD 720M + USD 380M) / 130 MW = USD 1.100M / 130 MW = **USD 8,46M/MW** (penghematan 29,5%).
- *Sanggahan Silabus:* Silabus membandingkan capex Hamiding dengan Star Energy Jawa (USD 2,63M/MW) tanpa memperhitungkan status Hamiding sebagai *greenfield remote* Halmahera vs *brownfield* matang di Jawa.

### 3. Protokol 3 Gerbang Keputusan (Stage-Gated De-risking)
- **Gate 1 (Delineasi 2026, Capex USD 40M–90M):** 3D MT + 3 sumur ramping HMD-01..03. Hurdle: $T \ge 240^\circ\text{C}$. Success ratio Star Energy >90% (vs silabus 60%). Jika gagal, eksekusi opsi pembatalan mengunci kerugian maksimal USD 90M.
- **Gate 2 (FID EPC 2027, Capex USD 400M–450M):** Cadangan P90 $\ge 70\text{ MWe}$.
- **Gate 3 (Opsi 130 MW 2031, Capex Marjinal USD 380M):** Nilai opsi riil +USD 54,76M s.d. +USD 194,22M.
- Profitability Index (PI): Naik tajam dari **0,85x** (silabus) ke **1,12x** (Model DCF Hamiding) hingga **1,32x** (Strategic Expanded).

### 4. Profil Keuangan Auditan Konsolidasian BREN (Tabel 3.1 & Tabel 3.3 Makalah)
- **Kinerja Auditan Resmi FY 2025 (Tabel 3.1):**
  - Pendapatan Konsolidasian: **USD 605,0 Juta** (+1,4% YoY)
  - EBITDA Konsolidasian: **USD 518,0 Juta** (Margin EBITDA **85,62%**)
  - Laba Bersih Tahun Berjalan: **USD 132,0 Juta**
  - Kas dan Setara Kas: **USD 475,3 Juta**
  - Total Aset Konsolidasian: **USD 3,87 Miliar**; Total Ekuitas: **USD 883,5 Juta**
  - Rasio Utang terhadap Ekuitas (DER Bank Debt / Equity): **2,36x** (konsisten silabus)
  - Rasio Cakupan Layanan Utang (DSCR Konsolidasi): **2,15x s.d. 2,20x** (kovenan $\ge 1,35\text{x}$)
- **Kapasitas Arus Kas Mandiri & Cash Headroom FY 2026–2029 (Tabel 3.3):**
  - Rata-rata Arus Kas Operasi (CFO): **USD 349,4 Juta/tahun**
  - Pembayaran Pokok & Bunga Utang Eksisting: (**USD 187,5 Juta/tahun**)
  - Sisa Arus Kas Bebas Ekuitas (FCFE Konsolidasi): **USD 161,9 Juta/tahun**
  - Kebutuhan Ekuitas Hamiding 40% (USD 288M / 4 th): (**USD 72,0 Juta/tahun**)
  - **Bantalan Likuiditas Kas Bersih (Cash Headroom):** **+USD 89,9 Juta/tahun** (total akumulasi **USD 359,6 Juta** selama 4 tahun) $\to$ Mendanai seluruh ekuitas USD 288M dan talangan subordinasi IDC USD 52,49M secara mandiri tanpa membutuhkan rights issue (**Zero Shareholder Dilution**).

---

```
================================================================================
SLIDE 06 (KASUS 2 - SOAL 2) — STANDAR AKUNTANSI (PSAK 216/106/223) & IMPAIRMENT
================================================================================
```
### 1. Koreksi Kesalahan Material Silabus Kasus (Soal 2a, 2b, 2c)
- **Soal 2a (Total Aset Proyek 2026):** Silabus = USD 720,00M | Penegakan PSAK = **USD 720,00 Juta** (sesuai alokasi belanja modal).
- **Soal 2b (Beban Depresiasi 2026):** Silabus membebankan USD 28,80M (USD 720M / 25 th).
  - *Penegakan Standar Baku PSAK 216 / IAS 16 Paragraf 55:* Penyusutan aset dimulai saat aset berada di lokasi dan kondisi siap beroperasi komersial (COD 2030). Selama masa konstruksi (2026–2029), aset berstatus Aset Dalam Konstruksi (*Construction-in-Progress* / CIP / AUC). Beban depresiasi tahun 2026 adalah tepat **USD 0,00**. (Silabus *overstated* USD 28,80M).
  - *Tanah Non-Depreciable (PSAK 216 Paragraf 58):* Lahan konsesi 1.500 Ha senilai USD 110 Juta memiliki masa manfaat tidak terbatas $\to$ **Dilarang disusutkan**.
  - *Dampak Finansial:* Koreksi ini mencegah salah saji material laba bersih dan erosi ekuitas artifisial sebesar **USD 115,20 Juta** selama 4 tahun fase konstruksi (2026–2029).
- **Soal 2c (Nilai Buku Bersih / NBV Akhir 2026):** Silabus memotong ke USD 691,20M. Penegakan PSAK membuktikan NBV tercatat **UTUH sebesar USD 720,00 Juta**.
- **Kapitalisasi Bunga Konstruksi (PSAK 223 / IAS 23):** Akumulasi bunga masa konstruksi (*Interest During Construction* / IDC) sebesar **USD 52,49 Juta** (beban tahunan pasca-COD USD 19,44M) ditalangi kas bebas konsolidasian (Tabel 3.3) dan dikapitalisasi ke nilai tercatat aset saat COD menjadi **USD 772,49 Juta**.

### 2. Uji Penurunan Nilai (Impairment Testing) PSAK 236 / IAS 36
- Formula Baku: $\text{Jumlah Terpulihkan (Recoverable Amount)} = \max(\text{FVLCD}, \text{VIU})$
- **Evaluasi 2026 (Carrying Amount = USD 720,00 Juta):**
  - **Nilai Wajar Pelepasan (FVLCD):** EBITDA USD 67,70M $\times$ EV/EBITDA wajar 12,0x = USD 812,40M dikurangi biaya pelepasan 3% (USD 24,37M):
    $$\text{FVLCD} = \mathbf{\text{USD 788,03 Juta}} \quad (\text{Headroom } + \mathbf{\text{USD 68,03 Juta}})$$
  - **Nilai Pakai (VIU):** PV arus kas operasional 30 tahun diskonto WACC 7,10% = USD 674,80M + PV perpanjangan konsesi USD 14,02M:
    $$\text{VIU} = \mathbf{\text{USD 688,82 Juta}}$$
  - **Keputusan:** $\text{Recoverable Amount} = \max(\text{USD 788,03M}, \text{USD 688,82M}) = \mathbf{\text{USD 788,03 Juta}} > \text{USD 720,00M}$.
  - **Rugi Penurunan Nilai (Impairment Loss) = MUTLAK NIHIL (USD 0,00)**.
- **Evaluasi Pasca-Kapitalisasi IDC saat COD 2030 (Carrying Amount = USD 772,49 Juta):**
  - VIU operasional komersial meningkat menjadi **USD 888,01 Juta** $\to$ Bantalan penurunan nilai (*Impairment Headroom*) menebal menjadi **+USD 115,52 Juta**.
- **Uji Stres Deplesi Entalpi 2,5%/tahun Tanpa Mitigasi:**
  - Recoverable Amount tetap bertahan di **USD 742,15 Juta** $\to$ Headroom aman **+USD 22,15 Juta** di atas nilai tercatat USD 720,00M.

---

```
================================================================================
SLIDE 07 (KASUS 3 - SOAL 3) — FINANCIAL RECONSTRUCTION DCF & TAX HOLIDAY
================================================================================
```
### 1. Komparasi 4 Skenario Pemodelan DCF
| Skenario DCF Proyek | Parameter Finansial & Fiskal | Biaya Modal (WACC) | NPV Proyek (USD) | Internal Rate of Return (IRR) | Discounted Payback | Status Kelayakan |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Model A (Silabus)** | Statis All-Equity, PPh 22% tanpa insentif, no carbon | 10,20% | **-USD 105,11 Juta** | 8,29% | Tidak Pernah (N/A) | Ditolak (Silabus Mekanis) |
| **Model B (Realistis)** | Timeline COD 2030, Gestasi 4 Th, no project finance | 10,20% | **-USD 178,13 Juta** | 7,00% | 12,85 Tahun | Ditolak (Statis) |
| **Model C (Levered PF)** | Utang 60% (kupon 4,50%) : Ekuitas 40%, no holiday | **7,10%** | **+USD 9,50 Juta** | 11,39% | 8,88 Tahun | Layak Diterima |
| **Model D (Komprehensif)**| Levered PF + Tax Holiday 20 Th + SPE-GRK Karbon | **7,10%** | **+USD 87,89 Juta** | **Project IRR 12,85% / Equity IRR 14,39%** | **7,20 Tahun** | **Sangat Direkomendasikan** |

*Catatan Skenario Tambahan:*
- Skenario Mandiri PMK 130/2020 Tier 10 Tahun (Rp 5T–15T): **NPV = +USD 61,80 Juta**, Project IRR = 11,94%.
- Skenario Base Model D Tanpa Karbon: **NPV = +USD 81,35 Juta**.
- Perspektif B Standalone Turbin 60 MW (499,32 GWh, Capex USD 540M): **NPV = +USD 42,18 Juta**, Equity IRR = **12,85%**.

### 2. Monetisasi Kredit Karbon (SPE-GRK IDXCarbon / POJK 14/2023)
- Reduksi emisi: 840.000 ton CO2e/tahun (PLTP 0,05 ton vs PLTU 0,85 ton CO2e/MWh).
- Harga pasar kredit karbon = USD 8,00 per ton CO2e $\to$ Tambahan kas masuk bersih: **+USD 6,72 Juta per tahun**.

### 3. Exhibit Visual Wajib: GAMBAR 4 (TORNADO DIAGRAM SENSITIVITAS)
- Uji elastisitas NPV terhadap 8 parameter kunci membuktikan sensitivitas tertinggi pada Tarif PPA dan Suku Bunga Pinjaman. Risiko ini ditiadakan melalui kontrak PPA *Take-or-Pay* 30 tahun USD 0,094/kWh dan IRS kupon tetap 4,50%.

---

```
================================================================================
SLIDE 08 (KASUS 4 - SOAL 4) — DECONSTRUCTION OF MARKET BUBBLE & INTRINSIC VALUE
================================================================================
```
### 1. Jawaban Kuantitatif Tiga Pertanyaan Pasar (Soal 4a, 4b, 4c)
- **Evaluasi 4a (Overvalued vs Undervalued Multiples Bursa):**
  - Multiples BREN: P/E 360,0x (ATH) / 195,0x (silabus) / 88,4x (normalisasi); EV/EBITDA 110,5x (ATH) / 44,0x (silabus) / 34,2x (normalisasi); P/BV 53,9x.
  - **Benchmark Peers Lengkap Sesuai Soal 4:**
    * **Star Energy Geothermal (Benchmark Historis Jawa): EV/EBITDA ~8,8x, P/E ~18,0x, Capex USD 2,63M/MW.** (Akuisisi unit Wayang Windu, Salak, dan Darajat di Pulau Jawa).
    * PGEO (Pertamina Geothermal Energy): EV/EBITDA 9,8x, P/E 18,5x, float 10,05%.
    * ACEN Corporation (Filipina): EV/EBITDA 14,2x, P/E 28,4x, float 21,30%.
    * Ormat Technologies (Global/NYSE): EV/EBITDA 16,4x, P/E 43,2x, float 98,50%.
  - *Kesimpulan 4a:* Saham BREN diperdagangkan *overvalued* secara kelipatan pasar relatif akibat distorsi mikrostruktur pasokan saham publik (*free float* riil hanya **3,01%**). Namun pada level POC institusional Rp 2.158,33 (koridor SOTP fundamental Rp 1.800–2.450 per saham), valuasi perseroan ditopang oleh fundamental aset riil.
- **Evaluasi 4b (Pengaruh Proyek Hamiding terhadap Intrinsic Value):**
  - Proyek Hamiding menyuntikkan nilai intrinsik bersih (*Direct Intrinsic Value Injection*) sebesar **+USD 87,89 Juta** = **+Rp 10,84 per lembar saham**.
  - Saat opsi ekspansi Tahap 2 dieksekusi, injeksi nilai intrinsik meningkat menjadi **+Rp 14,70 per lembar saham**.
  - Market Value Added (MVA) Ekuitas Hamiding mencapai **+81,38%** (PV arus kas ekuitas USD 522,37M vs injeksi modal USD 288,00M).
- **Evaluasi 4c (ESG Sentiment Bubble vs Manfaat Ekonomi Riil):**
  - Euforia bursa terkoreksi saat pembatalan FTSE Russell September 2024 (dari Rp 12.100 ke Rp 5.800), membuktikan gelembung likuiditas pasar. Namun tema ESG memberikan manfaat ekonomi riil yang konkret: utang hijau kupon 4,50%, Tax Holiday 20 tahun, dan penjualan karbon SPE-GRK +USD 6,72M/tahun.

### 2. Exhibit Visual Wajib: GAMBAR 3 & GAMBAR 5
- **Gambar 3:** Bar Chart Multiples Komparatif BREN vs Star Energy (~8,8x), PGEO (9,8x), ACEN (14,2x), dan Ormat (16,4x).
- **Gambar 5:** Terminal TradingView Pine Script yang mengonfirmasi konvergensi harga wajar fundamental DCF pada koridor SOTP Rp 1.800 s.d. Rp 2.450 per saham.

---

```
================================================================================
SLIDE 09 (KASUS 5 - SOAL 5) — RESIDUAL DIVIDEND POLICY & DSCR COVENANT
================================================================================
```
### 1. Evaluasi Tuntutan Silabus Kasus (Soal 5a) vs Realitas Kas Konstruksi
- **Tuntutan Deret Dividen Silabus Kasus Soal 5a:**
  - 2028: USD 6,81 Juta (DPR 30% dari laba nosional USD 22,70M)
  - 2029: USD 7,15 Juta
  - 2030: USD 7,51 Juta
  - 2031: USD 7,88 Juta
  - **Total Tuntutan Dividen Silabus: USD 29,35 Juta!**
- **Sanggahan Kuantitatif Tim Penyaji:**
  - Tahun 2028 adalah puncak serapan belanja modal konstruksi (*peak capex* USD 270 Juta). Arus kas operasi proyek adalah tepat **USD 0,00** (COD baru Q3 2030).
  - Memaksakan pembayaran dividen tunai saat konstruksi akan memicu krisis likuiditas, menurunkan rasio DSCR ke level kritis 1,05x, dan memicu wanprestasi pinjaman bank sindikasi (*event of default*).
  - Penolakan dividen konstruksi adalah kewajiban tata kelola kehati-hatian (*fiduciary duty*) dan penegakan *Managed Residual Dividend Policy*.

### 2. Realisasi Dividen Tim Penyaji & Dividend Lock-Up (Tabel 4.5 Makalah)
- **Periode Konstruksi (2026–2029):** Dividen tunai dibagikan = **USD 0,00 (Ditahan Penuh)**. Saldo kas penutup terlindungi di kisaran USD 20M s.d. USD 35M.
- **Periode COD (2030):** Operasi komersial Q3 2030 membukukan kas parsial Q3-Q4 USD 24,67M (annualized EBITDA USD 67,70M). Akrual dividen USD 5,55M **di-lock-up** dalam Debt Service Reserve Account (DSRA) perbankan 6 bulan.
- **Periode Operasi Penuh (2031):** FCFE stabil +USD 23,83M. Dividen tunai perdana dibagikan sebesar **USD 7,15 Juta** (DPR 30%). Dividen lock-up 2030 dicairkan pasca servis utang perdana lancar. Total dividen terdistribusi 2030–2031 mencapai **USD 12,70 Juta** dengan saldo kas akhir aman USD 65,00 Juta.
- **Kepatuhan Kovenan DSCR:** Kovenan minimum sindikasi perbankan mensyaratkan DSCR $\ge 1,30\text{x}$ (level proyek) dan $\ge 1,35\text{x}$ (level konsolidasi). Kebijakan dividen residual mempertahankan DSCR proyek di level **1,65x s.d. 2,49x** dan konsolidasi BREN di level **2,15x s.d. 2,20x**.

### 3. Rekonsiliasi Model Valuasi Dividen Gordon (Soal 5b)
- Nilai Kapitalisasi Terminal COD 2030: $P_{2030} = D_1 / (K_e - g) = \text{USD 7,15M} / (0,11 - 0,05) = \mathbf{\text{USD 119,17 Juta}}$.
- Nilai Sekarang saat $t=0$ (2026) dengan faktor diskonto gestasi 4 tahun: $P_{2026} = \mathbf{\text{USD 78,50 Juta}}$.
- Nilai Ekuitas Model Anuitas Finite 30 Tahun: **USD 108,45 Juta** (deviasi hanya 8,9% terhadap GGM abadi).

### 4. Exhibit Visual Wajib: GAMBAR 6
- **Exhibit Gambar 6:** Stacked Bar Chart alokasi dividen tunai vs saldo kas ditahan/DSRA serta kurva kepatuhan DSCR (1,65x–2,49x di atas batas kovenan 1,30x).

---

```
================================================================================
SLIDE 10 (KASUS 6 - STRATEGIS) — 24-QUARTER MASTER ROADMAP & GO VERDICT
================================================================================
```
### 1. Master Actionable Roadmap 24 Triwulan BREN Hamiding (2026–2031)
- **Fase I (Q1–Q4 2026) — Delineasi Reservoir & Penguncian Fiskal:**
  - Survei 3D MT & pemboran 3 sumur delineasi ramping HMD-01..03 (Gate 1 Capex USD 40M–90M).
  - Penetapan resmi insentif Tax Holiday PPh 0% selama 20 tahun via PMK 130/2020.
  - Pencatatan aset CIP utuh USD 720,00M tanpa depresiasi (PSAK 216 / PSAK 106).
  - *Key Milestone:* Cadangan P90 $\ge 70\text{ MWe}$; Tax Holiday sah; Depresiasi USD 0,00.
- **Fase II (Q1–Q4 2027) — Financial Close & Pengikatan EPC Sindikasi:**
  - RUPS persetujuan FID Gate 2 (Capex USD 400M–450M).
  - Amandemen PPA Take-or-Pay 30 tahun bersama PLN & penjaminan kelayakan terminasi PT PII.
  - *Financial close* green debt USD 432 Juta (60%) kupon 4,50%, mengunci WACC 7,10%.
  - Penandatanganan kontrak EPC turbin Dual Flash 60 MW mengikat (*lump-sum turnkey*).
- **Fase III (Q1 2028 – Q4 2030) — Konstruksi Transmisi, Perpipaan, & Komisioning COD:**
  - Q1–Q4 2028: Pondasi powerhouse, pemboran 8 sumur produksi, injeksi ekuitas mandiri USD 108M, penegakan dividen USD 0 (solvabilitas terproteksi).
  - Q1–Q4 2029: Fabrikasi turbin, konstruksi jaringan transmisi HVTL 150 kV sepanjang 45 km dan lahan 1.500 Ha (*shared platform* 130 MW), sertifikasi 840k ton CO2e ke SRN-PPI KLHK.
  - Q1–Q4 2030: Uji komisioning keandalan 72 jam, sinkronisasi gardu transmisi, **COD RESMI PLTP HAMIDING 60 MW (Q3 2030)**. Penerimaan arus kas operasi PLN perdana USD 24,67M. Pengalihan status aset ke Aset Tetap Operasi, depresiasi komersial dimulai.
- **Fase IV (Q1–Q4 2031) — Monetisasi Karbon, Dividen Perdana, & Eksekusi Opsi 130 MW:**
  - Perdagangan kredit karbon SPE-GRK di bursa IDXCarbon (+USD 6,72M/tahun).
  - Penandatanganan MoU Green-Tariff PPA pasokan listrik bersih ke kawasan industri smelter nikel terpadu Halmahera (IWIP) untuk memitigasi regulasi batas karbon Eropa (EU CBAM).
  - Pembagian dividen tunai perdana pasca-COD sebesar USD 7,15 Juta (DPR 30%, DSCR 1,65x).
  - Eksekusi opsi ekspansi Tahap 2 (+70 MW masterplan 130 MW) dengan Capex marjinal USD 5,43M/MW (+USD 194,22M LSMC option value).

### 2. Exhibit Visual Wajib: ROADMAP 4 FASE & MASTER SCORECARD
- Visual Timeline 4 Fase 24 Triwulan berjejer dengan Master Scorecard 5 Pilar Kelayakan Finansial:
  1. *Struktur Modal:* WACC 7,10% & D/E 60:40 Mandiri (Zero Dilution)
  2. *Integritas Akuntansi:* NBV Utuh USD 720M & Headroom Impairment +USD 68,03M s.d. +USD 115,52M
  3. *Kelayakan DCF:* Dynamic NPV +USD 87,89M & Equity IRR 14,39% (Standalone +USD 42,18M / 12,85%)
  4. *Injeksi Nilai Pasar:* Injeksi Intrinsik +Rp 10,84 s.d. +Rp 14,70/saham & MVA Ekuitas +81,38%
  5. *Solvabilitas & Dividen:* DSCR 1,65x–2,49x & Nilai GGM COD USD 119,17M (Deviasi 8,9%)

### 3. Putusan Eksekutif Akhir (Executive Decision Verdict)
- **FINAL RECOMMENDATION:** **UNANIMOUS GO (PROYEK DISETUJUI & DIREKOMENDASIKAN PENUH)**
- Proyek WKP Hamiding 60 MW terbukti sangat layak secara finansial, teknis, dan regulasi, menghasilkan nilai tambah superior bagi pemegang saham BREN, serta menjadi jangkar strategis dekarbonisasi industri smelter nikel nasional menuju Net Zero Emission 2060.
