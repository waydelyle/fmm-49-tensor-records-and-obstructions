# Forty-Nine Exact Matrix Multiplication Tensor World Records, Two Pure-Ternary Records, and Cyclic Trace-Invariant and Mod-4 Obstruction Theorems

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

This repository publishes **49 exact worldwide all-field matrix multiplication tensor world records** (9 classic formats with max dimension `<= 16` and 40 large formats with max dimension `17..32`), **2 ring-specific pure-ternary (`ZT`) records**, complete standalone zero-float verifiers, and **exact algebraic obstruction theorems** governing denominator clearing (`GL(Qbar)^3 x (Qbar*)^R`) and `GF(2) -> Z/4Z` Hensel lifting at `4x4x4`.

Companion repository (zero overlap with all 49 global records here): [`waydelyle/fmm-ternary-records`](https://github.com/waydelyle/fmm-ternary-records).

---

## Headline Summary

| Metric | Value |
|---|---:|
| **Global All-Field World Records** | **49** (9 classic `<= 16`, 40 large `17..32`) |
| **Exact Multiplications Saved (vs Closed Benchmark / LOO Mutual)** | **-411** / **-405** (identical under `char-0` and `incl-F2` 32-cube closure) |
| **Global Exact Brent Equations Certified (0 Mismatches)** | **497,444,863** |
| **Global Coefficient Ring Distribution** | **2 `ZT`, 7 `Z`, 25 `Z[1/2]`, 15 `Q`** (`69.4%` ternary / integer / dyadic) |
| **Ring-Specific Pure-Ternary (`ZT`) Records** | **2** (`6x15x15:867 ZT`, `3x14x15:462 ZT`; `2,219,400` Brent eqs) |
| **Total Certified Tensor Schemes / Exact Brent Equations** | **51** schemes / **499,664,263** exact Brent equations (`0` errors) |
| **Overlap with `waydelyle/fmm-ternary-records`** | **0** |

![Forty-Nine Exact Matrix Multiplication Tensor World Records](figures/fig1_world_records_overview.png)

---

## 1. All 9 Classic (`max dim <= 16`) Global World Records

| Format | New Rank | Ring | Closed Benchmark (`char-0` / `incl-F2`) | LOO Mutual | Saving | Omega (`prev -> new`) | Certificate |
|---|---:|---|---:|---:|---:|---|---|
| **`9x13x13`** | **972** | `Z[1/2]` | 977 / 977 | 977 | **-5** | `2.81877 -> 2.81667` | [`9x13x13_m972_Z12.json.gz`](certificates/global_49/9x13x13_m972_Z12.json.gz) |
| **`5x13x15`** | **667** | `Z[1/2]` | 671 / 671 | 671 | **-4** | `2.83712 -> 2.83452` | [`5x13x15_m667_Z12.json.gz`](certificates/global_49/5x13x15_m667_Z12.json.gz) |
| **`5x7x14`** | **346** | **`ZT`** | 349 / 349 | 349 | **-3** (`-5 ZT`) | `2.83566 -> 2.83148` | [`5x7x14_m346_ZT.json.gz`](certificates/global_49/5x7x14_m346_ZT.json.gz) |
| **`8x11x14`** | **796** | `Z[1/2]` | 798 / 798 | 798 | **-2** | `2.81692 -> 2.81586` | [`8x11x14_m796_Z12.json.gz`](certificates/global_49/8x11x14_m796_Z12.json.gz) |
| **`7x12x16`** | **870** | `Q` | 872 / 872 | 872 | **-2** | `2.81983 -> 2.81887` | [`7x12x16_m870_Q.json.gz`](certificates/global_49/7x12x16_m870_Q.json.gz) |
| **`7x9x13`** | **559** | **`ZT`** | 560 / 560 | 560 | **-1** | `2.82999 -> 2.82919` | [`7x9x13_m559_ZT.json.gz`](certificates/global_49/7x9x13_m559_ZT.json.gz) |
| **`4x11x13`** | **395** | `Z[1/2]` | 396 / 396 | 396 | **-1** | `2.82625 -> 2.82505` | [`4x11x13_m395_Z12.json.gz`](certificates/global_49/4x11x13_m395_Z12.json.gz) |
| **`9x11x13`** | **830** | `Z[1/2]` | 831 / 831 | 831 | **-1** | `2.81672 -> 2.81621` | [`9x11x13_m830_Z12.json.gz`](certificates/global_49/9x11x13_m830_Z12.json.gz) |
| **`5x16x16`** | **863** | `Q` | 864 / 864 | 864 | **-1** | `2.83519 -> 2.83471` | [`5x16x16_m863_Q.json.gz`](certificates/global_49/5x16x16_m863_Q.json.gz) |

Note: `5x7x14:346 ZT` is pure ternary (`{-1, 0, +1}`, valid over every commutative ring including `F_2`) and contraction-connected on all three axes (`346/346/346`), ruling out termwise axis splits even after compatible basis changes in characteristic zero.

---

## 2. Top 12 of 40 Large (`17..32`) Global World Records

| Format | New Rank | Ring | Closed Benchmark | LOO Mutual | Saving (Bench / LOO) | Brent Equations | Certificate |
|---|---:|---|---:|---:|---:|---:|---|
| **`14x28x32`** | **6896** | **`Z`** | 6928 | 6928 | **-32 / -32** | 157,351,936 | [`14x28x32_m6896_Z.json.gz`](certificates/global_49/14x28x32_m6896_Z.json.gz) |
| **`10x14x26`** | **2197** | **`Z`** | 2226 | 2226 | **-29 / -29** | 13,249,600 | [`10x14x26_m2197_Z.json.gz`](certificates/global_49/10x14x26_m2197_Z.json.gz) |
| **`21x21x32`** | **7416** | **`Z`** | 7440 | 7440 | **-24 / -24** | 199,148,544 | [`21x21x32_m7416_Z.json.gz`](certificates/global_49/21x21x32_m7416_Z.json.gz) |
| **`8x10x26`** | **1294** | `Q` | 1312 | 1312 | **-18 / -18** | 4,326,400 | [`8x10x26_m1294_Q.json.gz`](certificates/global_49/8x10x26_m1294_Q.json.gz) |
| **`5x20x32`** | **2052** | `Q` | 2068 | 2068 | **-16 / -16** | 10,240,000 | [`5x20x32_m2052_Q.json.gz`](certificates/global_49/5x20x32_m2052_Q.json.gz) |
| **`7x13x27`** | **1550** | `Q` | 1566 | 1566 | **-16 / -16** | 6,036,849 | [`7x13x27_m1550_Q.json.gz`](certificates/global_49/7x13x27_m1550_Q.json.gz) |
| **`5x14x27`** | **1243** | `Q` | 1258 | 1258 | **-15 / -15** | 3,572,100 | [`5x14x27_m1243_Q.json.gz`](certificates/global_49/5x14x27_m1243_Q.json.gz) |
| **`5x21x24`** | **1609** | `Q` | 1624 | 1624 | **-15 / -15** | 6,350,400 | [`5x21x24_m1609_Q.json.gz`](certificates/global_49/5x21x24_m1609_Q.json.gz) |
| **`7x9x21`** | **847** | `Q` | 859 | 859 | **-12 / -12** | 1,750,329 | [`7x9x21_m847_Q.json.gz`](certificates/global_49/7x9x21_m847_Q.json.gz) |
| **`8x10x27`** | **1332** | `Q` | 1344 | 1344 | **-12 / -12** | 4,665,600 | [`8x10x27_m1332_Q.json.gz`](certificates/global_49/8x10x27_m1332_Q.json.gz) |
| **`5x15x30`** | **1438** | `Z[1/2]` | 1450 | 1450 | **-12 / -12** | 5,062,500 | [`5x15x30_m1438_Z12.json.gz`](certificates/global_49/5x15x30_m1438_Z12.json.gz) |
| **`10x14x23`** | **1976** | **`Z`** | 1988 | 1988 | **-12 / -12** | 10,368,400 | [`10x14x23_m1976_Z.json.gz`](certificates/global_49/10x14x23_m1976_Z.json.gz) |

The complete 49-record table is provided in [`paper/FINAL_REPORT.md`](paper/FINAL_REPORT.md) and machine-readable form in [`data/FINAL_PORTFOLIO.json`](data/FINAL_PORTFOLIO.json).

---

## 3. Two Ring-Specific Pure-Ternary (`ZT`) Records

| Format | Rank | Ring | Prior `Z`/`ZT` Closed | Global All-Field | Gain (`ZT`) | Brent Equations | Certificate |
|---|---:|---|---:|---:|---:|---:|---|
| **`6x15x15`** | **867** | `ZT` | 868 (`Z`/`ZT`) | 855 (`Q`) | **-1** | 1,822,500 | [`6x15x15_m867_ZT.json`](certificates/ternary_2/6x15x15_m867_ZT.json) |
| **`3x14x15`** | **462** | `ZT` | 468 (`ZT`) | 462 (`Z`) | **-6** (ties global) | 396,900 | [`3x14x15_m462_ZT.json`](certificates/ternary_2/3x14x15_m462_ZT.json) |

---

## 4. Exact Algebraic Obstruction Theorems

![Portfolio Ring Profile and Exact Algebraic Obstructions](figures/fig2_obstructions_and_synthesis.png)

1. **Cyclic Trace-Invariant Orbit Obstruction (`GL(Qbar)^3 x (Qbar*)^R`):**
   For any exact bilinear scheme `{(U_r, V_r, W_r)}_{r=1}^R` in trace convention, let `T_r = U_r V_r W_r` (and its two cyclic permutations). Under any de Groote isotropy `(P, Q, R) in GL(Qbar)^3` and per-term rescaling `a_r b_r c_r = 1`, each pairwise cyclic trace `tr(T_r T_s)` is identically invariant. Consequently, any negative `p`-adic valuation `v_p(tr(T_r T_s)) < 0` unconditionally proves that NO element in the `GL(Qbar)^3 x (Qbar*)^R` orbit has coefficients in `Z`, `Z_p`, or any ring of algebraic integers `O_K`.
   - **Lille `4x4x4:48 Z[1/2]`:** `128 / 1128` unordered pairs have `tr(T_r T_s) = 1/2` on axes 0 and 1 (`0 / 1128` on axis 2) -> **2-adic obstructed**.
   - **`4x4x6:72 Q` (`compxed/fmm-4x4x6`):** `384 / 2556` unordered pairs have denominator `2` on axes 0 and 1 (`0 / 2556` on axis 2) -> **2-adic obstructed**.
   - **`6x6x6:151 Q` (`compxed/fmm-4x4x6`):** `288` pairs with denominator `2`, `216` with denominator `3`, and `72` with denominator `4` (of `11,325` unordered pairs) on all three axes -> **simultaneously 2-adic and 3-adic obstructed**.

2. **AlphaTensor `4x4x4:47 (F_2)` Mod-4 Hensel Lift Obstruction Certificate ([`certificates/mod4_certificate.json`](certificates/mod4_certificate.json)):**
   Lifting a binary scheme `(U, V, W)` from `F_2` to `Z/4Z` is equivalent to solving the `4,096 x 2,256` binary linear system `J x = b (mod 2)` where `b = ((T_int - T_MM)/2) mod 2`. The `491` unique equation indices in `certificates/mod4_certificate.json` XOR to `(0, 0, 0)` on all `2,256` variables and `1` on the RHS, yielding a direct Farkas proof of inconsistency. Exact `GF(2)` elimination independently confirms `rank(J) = 2117`, `rank([J|b]) = 2118`, and `dim(gauge) = 139 = nullity(J)` with all gauge tangent directions inside `ker(J)`.

3. **`4x4x4` Rank-48 `GF(2) -> Z/4Z` Liftability Survey (Scope & Qualifications):**
   - **Clean-room replication:** Because an earlier 403-scheme sample was not archived, all counts reported in this repository come strictly from the independently replicated deterministic clean-room survey of **403 distinct `F_2` rank-48 schemes** (51 split/flip, 200 plus/flip, 152 longer walks with rank-49 excursions): **`0 / 403` lift to `Z/4Z`**, with `aug = jac + 1` in all 403 cases, Jacobian rank ranging `2141..2159` (`104 / 403` at `2159`), gauge rank `141` throughout, and an explicit XOR obstruction witness certified for every one of the 403 schemes.
   - **Positive control equivalence:** Both named integral rank-49 positive controls reduce modulo 2 to binary Strassen-squared (`2101 / 2101`, lifting cleanly to `Z/4Z` and `Z/8Z`), so they represent one distinct binary positive control.
   - **Sample maximum, not universal bound:** Jacobian rank `2159` is strictly an observed maximum across the 403 sampled schemes (the general gauge upper bound at points with 141 independent gauge directions is `2304 - 141 = 2163`), NOT a proved universal upper bound or a full-component impossibility proof.

---

## 5. Benchmark Methodology & Transparent Exclusion of `4x17x32:1412 Q`

All 49 global world records were verified strict, untied, and undominated under full 32-cube closure (monotone restriction, 1-axis splitting, and Kronecker products with overshoot clamping and axis permutations) and leave-one-out (LOO) mutual closure across both `char-0` and `incl-F2` benchmarks built on `2026-12-29` from:

- `fmm.univ-lille.fr`
- `dronperminov/FastMatrixMultiplication` (commit `0213dac7`)
- `compxed/fmm-4x4x6` (commit `b2cdf446`)
- `heht24-cyber/fmm-oblique-records` (commit `8822c8e8`)
- `perminov-serendipitous-17-32`
- `solven-eu/matmulcatalog` (commit `3fdc31a8`: all 31 shards `d02..d32.json` plus extended verification against `references/catalogs/upstream-repo-ranks.json` covering 20 indexed upstream repositories and `references/catalogs/upstream-refusals.json`)
- `gsidebottom/mat_mul` (commit `a39a5b6c`)
- `drakestapleton/omega-fmm`, `riorio3/fmm-records-2026`, `ZortexHQ`, and `waydelyle/fmm-ternary-records`

**Excluded candidates:**
- **`4x17x32:1412 Q` (excluded):** Removed after extended upstream verification against `solven-eu/matmulcatalog`'s `references/catalogs/upstream-repo-ranks.json` and `upstream-refusals.json` confirmed a prior exact rank-`1398 Q` tensor in `avivorly/matmul-explicit-schemes` (`r13/4x17x32-r1398.json`, commit `0c26c5c0`, pushed `2026-12-12`), which had been omitted from `d32.json` due to `upstream-refusals.json` metadata (`gate: exact=false, spot-check=true`, 2026-12-22).
- **`3x8x18:318 Q` (excluded):** Removed after a live upstream commit in `compxed/fmm-4x4x6` (`29d1a23c`, `2026-12-29T22:04:56Z`) published exact rank `312` (`Z[1/2]`).

---

## 6. Reproducible Verification

### 6.1 Exact C++20 Brent-Equation Verification (All 51 Tensors + 7 Negative Controls)

Zero external libraries required (`-std=c++20`, `__int128` exact arithmetic with provable overflow guards, strict zero-float JSON parser):

```bash
clang++ -std=c++20 -O3 -Wall -Wextra verification/verify_tensors.cpp -o verify_tensors
./verify_tensors --all .
./verify_tensors --negtest certificates/global_49/5x7x14_m346_ZT.json.gz certificates/global_49/9x13x13_m972_Z12.json.gz
rm -f verify_tensors
```

Expected totals:
- `SUMMARY_GLOBAL  49/49  eqs=497444863`
- `SUMMARY_ZT_RING 2/2    eqs=2219400`
- `SUMMARY_TOTAL   51/51  eqs=499664263  failed=0`
- `NEGATIVE_CONTROLS_PASSED: 7/7`

### 6.2 Exact Python Algebraic Obstruction Verification

Zero third-party Python dependencies (Python 3 stdlib only, exact `int` and `fractions.Fraction`):

```bash
python3 verification/verify_obstructions.py
```

Fetches and SHA-256-verifies the four upstream reference schemes (`factorizations_f2.npz`, `4x4x4_tensor.mpl.bz2`, `4x4x6_m72_Q.json`, `6x6x6_m151_Q.json`; pass `--cache-dir DIR` to reuse local copies), checks the 491-equation XOR certificate + `rank(J)=2117` / `rank([J|b])=2118` / `dim(gauge)=139`, checks explicit `GL_4(Q)^3 x (Q*)^48` gauge invariance, and verifies all three cyclic trace-invariant obstruction histograms (`128/1128`, `384/2556`, `288/216/72`).

### 6.3 Integrity Checksums & Figures

```bash
shasum -a 256 -c SHA256SUMS
python3 figures/make_figures.py   # macOS CoreGraphics + pure-Python PNG-8 optimizer
```

---

## Repository Structure

```text
.
├── README.md
├── LICENSE
├── .zenodo.json
├── SHA256SUMS
├── data/
│   └── FINAL_PORTFOLIO.json               # Machine-readable manifest (49 global + 2 ZT + obstructions)
├── paper/
│   └── FINAL_REPORT.md                    # Complete technical report, proofs, and full 51-tensor tables
├── certificates/
│   ├── global_49/                         # 49 exact global WR tensor certificates (deterministic .json.gz)
│   ├── ternary_2/                         # 2 ring-specific pure-ternary ZT certificates (.json)
│   └── mod4_certificate.json              # 491-equation GF(2) XOR Farkas witness for AlphaTensor 4x4x4:47
├── verification/
│   ├── verify_tensors.cpp                 # Portable C++20 __int128 exact Brent-equation verifier
│   └── verify_obstructions.py             # Pure-Python exact verifier for mod-4 & cyclic trace theorems
└── figures/
    ├── make_figures.py                    # Reproducible figure generator
    ├── fig1_world_records_overview.png
    └── fig2_obstructions_and_synthesis.png
```
