# Exact Matrix Multiplication Tensor Records (51 Certified Schemes), Cyclic Pair-Trace Histograms, and Mod-4 Hensel Lift Obstruction Certificate

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

- **Author:** Wayde Lyle (Independent, Isle of Man; ORCID: [`0009-0002-3379-4540`](https://orcid.org/0009-0002-3379-4540))
- **Version:** `v1.0.2` (competitive ledger, prior-art attribution, and scope corrections updating `v1.0.1`, DOI [`10.5281/zenodo.25771784`](https://doi.org/10.5281/zenodo.25771784); note sibling DataCite record [`10.5281/zenodo.25771886`](https://doi.org/10.5281/zenodo.25771886) labeled `v1.0.0`, cite `25771784` explicitly for `v1.0.1`)
- **Companion Repository (zero format overlap across all 51 schemes):** [`waydelyle/fmm-ternary-records`](https://github.com/waydelyle/fmm-ternary-records)

This repository archives **51 exact, machine-verified matrix multiplication tensor schemes** (`499,664,263` exact Brent equations certified in zero-float 128-bit integer arithmetic with `0` mismatches and `0` empty rank-1 terms; all 51 tensor files and the 491-row mod-4 XOR witness under `certificates/` remain byte-identical to `v1.0.1`), standalone exact verifiers, **exact cyclic pair-trace reduced-denominator histograms** for ranks `48`, `72`, and `151` (with applications to `4x4x6` and `6x6x6`), and an **explicit 491-row `GF(2)` XOR Farkas certificate** for AlphaTensor `4x4x4:47` mod-4 nonliftability.

> **Version `v1.0.2` Reframing Note:** The initial `v1.0.0`/`v1.0.1` global-record headline count of 49 is withdrawn. An expanded competitive comparison incorporating [`sriputumbaka/fmm-verified-table`](https://github.com/sriputumbaka/fmm-verified-table/blob/02e49b74a1a42006e8f0ca7b321104dd073689d7/table.csv) (commit `02e49b74`, public GitHub PushEvent `31776152068` at `2026-12-29 22:00:20 UTC`, predating our `22:28-22:44 UTC` portfolio and releases) showed that 7 of the 9 classic (`<= 16`) formats were already matched (1 tie) or beaten (6 strictly lower ranks) prior to release, and [`compxed/fmm-4x4x6`](https://github.com/compxed/fmm-4x4x6/blob/f69b65c6597cc4c811cc0a0b88ddd76384a38643/catalogue/results.csv) (commit `f69b65c6`) added 3 global ties and 1 `ZT` tie on `2026-12-30`. All 51 exact tensor certificates remain mathematically valid and preserved untouched in `certificates/`; this release updates all titles, counts, savings totals, figures, prior-art citations, and technical scope statements accordingly.

---

## Headline Summary (`v1.0.2` Competitive Ledger)

| Metric | Value |
|---|---:|
| **Strict Global Improvements at Release (`2026-12-29`, Expanded Comparison)** | **42** (`2` classic `<= 16`, `40` large `17..32`) |
| **Surviving Strict Global Records Live (`2026-12-30 18:00 UTC`)** | **39** (`4x11x13:395 Z[1/2]` + `38` large `17..32`) |
| **Strict-Winner Multiplications Saved at Release (Bench / LOO Mutual)** | **-395** / **-389** (signed net across all 49 archived: `-380` / `-374`) |
| **Strict-Winner Multiplications Saved Live `2026-12-30` (Bench / LOO Mutual)** | **-375** / **-369** (signed net across all 49 archived: `-360` / `-354`) |
| **Pre-Release Classic Competitors (`sriputumbaka/fmm-verified-table` `02e49b74`)** | **6 superseded** + **1 prior tie** (`8x11x14:796`) |
| **Later Dec 30 Ties (`compxed/fmm-4x4x6` `f69b65c6`)** | **3 global ties** (`5x7x14`, `5x21x24`, `7x12x17`) + **1 `ZT` tie** (`3x14x15`) |
| **Ring-Specific Pure-Ternary (`ZT`) Records** | **3** (`6x15x15:867 ZT` strict; `7x9x13:559 ZT` ring-specific strict vs `563 ZT`; `3x14x15:462 ZT` strict at release, tied Dec 30) |
| **Ring Split (Live 39 / Release 42 / Archived 49 Global-Candidate Schemes)** | Live 39: **`0 ZT, 7 Z, 20 Z[1/2], 12 Q`**; Release 42: **`1 ZT, 7 Z, 21 Z[1/2], 13 Q`**; All 49: **`2 ZT, 7 Z, 25 Z[1/2], 15 Q`** |
| **Total Certified Tensor Schemes / Exact Brent Equations** | **51** schemes / **499,664,263** exact Brent equations (`497,444,863` + `2,219,400`, `0` errors) |
| **Overlap with `waydelyle/fmm-ternary-records`** | **0** |

**Coefficient-ring qualification:** Comparing ranks against all-field (`char-0` and `incl-F2`) tables serves as a conservative rank screen; it does not imply that non-integral certificates hold in every characteristic. Specifically, the `Z[1/2]` certificates require rings where `2` is invertible (`char != 2`) and the `Q` certificates require characteristic `0` (or primes not dividing their denominators), whereas only the `ZT` and `Z` certificates are valid over every commutative ring including `F_2`.

![Exact Matrix Multiplication Tensor Improvements Overview](figures/fig1_world_records_overview.png)

---

## 1. All 9 Classic (`max dim <= 16`) Archived Schemes and Competitive Ledger

| Format | Archived Rank | Ring | Orig. Bench | Expanded Dec 29 | Live Dec 30 | Release Status (`2026-12-29`) | Live Status (`2026-12-30`) | Certificate |
|---|---:|---|---:|---:|---:|---|---|---|
| **`4x11x13`** | **395** | `Z[1/2]` | 396 | **396** | **396** | **Strict Global (-1)** | **Strict Global (-1)** | [`4x11x13_m395_Z12.json.gz`](certificates/global_49/4x11x13_m395_Z12.json.gz) |
| **`5x7x14`** | **346** | **`ZT`** | 349 | **349** | 346 | **Strict Global (-3 / -5 ZT)** | Later Tie (`compxed` Dec 30; acknowledges Lyle) | [`5x7x14_m346_ZT.json.gz`](certificates/global_49/5x7x14_m346_ZT.json.gz) |
| **`7x9x13`** | **559** | **`ZT`** | 560 | 557 | 557 | Superseded Globally (`557`); **Strict `ZT` (-4 vs `563`)** | Superseded Globally (`557`); **Strict `ZT` (-4 vs `563`)** | [`7x9x13_m559_ZT.json.gz`](certificates/global_49/7x9x13_m559_ZT.json.gz) |
| **`8x11x14`** | **796** | `Z[1/2]` | 798 | 796 | 796 | Prior Tie (Putumbaka `796`) | Prior Tie (Putumbaka `796`) | [`8x11x14_m796_Z12.json.gz`](certificates/global_49/8x11x14_m796_Z12.json.gz) |
| **`5x13x15`** | **667** | `Z[1/2]` | 671 | 666 | 666 | Superseded Pre-Release (Putumbaka `666`) | Superseded Pre-Release (Putumbaka `666`) | [`5x13x15_m667_Z12.json.gz`](certificates/global_49/5x13x15_m667_Z12.json.gz) |
| **`7x12x16`** | **870** | `Q` | 872 | 868 | 868 | Superseded Pre-Release (Putumbaka `868`) | Superseded Pre-Release (Putumbaka `868`) | [`7x12x16_m870_Q.json.gz`](certificates/global_49/7x12x16_m870_Q.json.gz) |
| **`9x11x13`** | **830** | `Z[1/2]` | 831 | 828 | 828 | Superseded Pre-Release (Putumbaka `828`) | Superseded Pre-Release (Putumbaka `828`) | [`9x11x13_m830_Z12.json.gz`](certificates/global_49/9x11x13_m830_Z12.json.gz) |
| **`9x13x13`** | **972** | `Z[1/2]` | 977 | 969 | 969 | Superseded Pre-Release (Putumbaka `969`) | Superseded Pre-Release (Putumbaka `969`) | [`9x13x13_m972_Z12.json.gz`](certificates/global_49/9x13x13_m972_Z12.json.gz) |
| **`5x16x16`** | **863** | `Q` | 864 | 858 | 858 | Superseded Pre-Release (Putumbaka `858`) | Superseded Pre-Release (Putumbaka `858`) | [`5x16x16_m863_Q.json.gz`](certificates/global_49/5x16x16_m863_Q.json.gz) |

Note: `5x7x14:346 ZT` is pure ternary (`{-1, 0, +1}`, valid over every commutative ring including `F_2`) and contraction-connected on all three axes (`346/346/346`), ruling out termwise axis splits even after compatible basis changes in characteristic zero.

---

## 2. Top 12 of 40 Large (`17..32`) Global Improvements (40 Strict at Release / 38 Live Dec 30)

All 40 large (`17..32`) schemes were strict global improvements at release (`2026-12-29`). Two (`5x21x24:1609 Q` and `7x12x17:930 Z[1/2]`) were later tied on `2026-12-30` by `compxed/fmm-4x4x6` (`f69b65c6`), leaving **38 surviving strict global records** in `17..32` as of `2026-12-30 18:00 UTC`.

| Format | Rank | Ring | Expanded Dec 29 | LOO Mutual | Live Dec 30 | Saving (Bench / LOO) | Live Status (`2026-12-30`) | Certificate |
|---|---:|---|---:|---:|---:|---:|---|---|
| **`14x28x32`** | **6896** | **`Z`** | 6928 | 6928 | 6928 | **-32 / -32** | **Strict Global** | [`14x28x32_m6896_Z.json.gz`](certificates/global_49/14x28x32_m6896_Z.json.gz) |
| **`10x14x26`** | **2197** | **`Z`** | 2226 | 2226 | 2226 | **-29 / -29** | **Strict Global** | [`10x14x26_m2197_Z.json.gz`](certificates/global_49/10x14x26_m2197_Z.json.gz) |
| **`21x21x32`** | **7416** | **`Z`** | 7440 | 7440 | 7440 | **-24 / -24** | **Strict Global** | [`21x21x32_m7416_Z.json.gz`](certificates/global_49/21x21x32_m7416_Z.json.gz) |
| **`8x10x26`** | **1294** | `Q` | 1312 | 1312 | 1312 | **-18 / -18** | **Strict Global** | [`8x10x26_m1294_Q.json.gz`](certificates/global_49/8x10x26_m1294_Q.json.gz) |
| **`5x20x32`** | **2052** | `Q` | 2068 | 2068 | 2068 | **-16 / -16** | **Strict Global** | [`5x20x32_m2052_Q.json.gz`](certificates/global_49/5x20x32_m2052_Q.json.gz) |
| **`7x13x27`** | **1550** | `Q` | 1566 | 1566 | 1566 | **-16 / -16** | **Strict Global** | [`7x13x27_m1550_Q.json.gz`](certificates/global_49/7x13x27_m1550_Q.json.gz) |
| **`5x14x27`** | **1243** | `Q` | 1258 | 1258 | 1258 | **-15 / -15** | **Strict Global** | [`5x14x27_m1243_Q.json.gz`](certificates/global_49/5x14x27_m1243_Q.json.gz) |
| **`5x21x24`** | **1609** | `Q` | 1624 | 1624 | 1609 | -15 / -15 (release) | Later Tie (`compxed` Dec 30) | [`5x21x24_m1609_Q.json.gz`](certificates/global_49/5x21x24_m1609_Q.json.gz) |
| **`7x9x21`** | **847** | `Q` | 859 | 859 | 859 | **-12 / -12** | **Strict Global** | [`7x9x21_m847_Q.json.gz`](certificates/global_49/7x9x21_m847_Q.json.gz) |
| **`8x10x27`** | **1332** | `Q` | 1344 | 1344 | 1344 | **-12 / -12** | **Strict Global** | [`8x10x27_m1332_Q.json.gz`](certificates/global_49/8x10x27_m1332_Q.json.gz) |
| **`5x15x30`** | **1438** | `Z[1/2]` | 1450 | 1450 | 1450 | **-12 / -12** | **Strict Global** | [`5x15x30_m1438_Z12.json.gz`](certificates/global_49/5x15x30_m1438_Z12.json.gz) |
| **`10x14x23`** | **1976** | **`Z`** | 1988 | 1988 | 1988 | **-12 / -12** | **Strict Global** | [`10x14x23_m1976_Z.json.gz`](certificates/global_49/10x14x23_m1976_Z.json.gz) |

The complete 51-scheme format-by-format competitive ledger is provided in [`paper/FINAL_REPORT.md`](paper/FINAL_REPORT.md) and in machine-readable form in [`data/FINAL_PORTFOLIO.json`](data/FINAL_PORTFOLIO.json).

---

## 3. Ring-Specific Pure-Ternary (`ZT`) Records

Three schemes in the 51-scheme archive establish ring-specific pure-ternary (`ZT`, entries in `{-1, 0, +1}`) records:

| Format | Rank | Ring | Prior `ZT` Closed | Global All-Field | Gain (`ZT`) | Status (`2026-12-30`) | Certificate |
|---|---:|---|---:|---:|---:|---|---|
| **`6x15x15`** | **867** | `ZT` | 868 (`Z`/`ZT`) | 855 (`Q`) | **-1** | **Strict `ZT` Record** | [`6x15x15_m867_ZT.json`](certificates/ternary_2/6x15x15_m867_ZT.json) |
| **`7x9x13`** | **559** | `ZT` | 563 (`ZT`) | 557 (`Z[1/2]`) | **-4** | **Strict `ZT` Record** (superseded globally by Putumbaka `557`) | [`7x9x13_m559_ZT.json.gz`](certificates/global_49/7x9x13_m559_ZT.json.gz) |
| **`3x14x15`** | **462** | `ZT` | 468 (`ZT`) | 462 (`Z`) | **-6** (at release) | Strict at release; Later `ZT` Tie (`compxed` Dec 30) | [`3x14x15_m462_ZT.json`](certificates/ternary_2/3x14x15_m462_ZT.json) |

(For `3x14x15`, the prior `462 Z` scheme and its `231 Z` parent contain entries of magnitude `2`, so neither was pure ternary.)

---

## 4. Cyclic Pair-Trace Histograms, Mod-4 Obstruction Certificate, and Prior Art

![Portfolio Status Profile and Algebraic Obstruction Data](figures/fig2_obstructions_and_synthesis.png)

1. **Cyclic Pair-Trace Integrality Barrier (`GL(Qbar)^3 x (Qbar*)^{2R}`) and Exact Denominator Histograms:**
   For any exact bilinear scheme `{(U_r, V_r, W_r)}_{r=1}^R` in trace convention, let `T_r = U_r V_r W_r` (and its two cyclic permutations). Under any de Groote isotropy `(P, Q, R) in GL(Qbar)^3` and per-term rescaling `(a_r, b_r, c_r)` with `a_r b_r c_r = 1` (two free scalar parameters per term, forming a `2R`-dimensional rescaling torus `(Qbar*)^{2R}` before quotienting any kernel), each pairwise cyclic trace `tr(T_r T_s)` is identically invariant. Consequently, any negative `p`-adic valuation `v_p(tr(T_r T_s)) < 0` (or negative valuation at a finite place `v` of a number field `K`) rules out clearing denominators to `Z`, `Z_p`, or `O_K`.
   - **Prior art:** The pairwise cyclic trace integrality barrier and the `4x4x4` rank-48 half-valued witness (`tr = 1/2`) were previously established by **Moran, Schwartz, and Yuan** ([`arXiv:2602.13171`](https://arxiv.org/abs/2602.13171), Feb 2026, Section 3.2 & Proposition 3) and **Aghilliotti** ([`Okidoki9903/unsolved-science`](https://github.com/Okidoki9903/unsolved-science/blob/1f526f09acef8edec4539b5e9de3c1929e96c6b2/submissions/graveyard/CS-0001/aghilliotti-dps-rank48-integrality-barrier.json), commit `1f526f09`, Nov 30, 2026).
   - **Contribution here:** Independent exact verification plus complete reduced-denominator histograms across all unordered pairs for ranks `48`, `72`, and `151`, and applications to `4x4x6` and `6x6x6`:
     - **Lille `4x4x4:48 Z[1/2]`:** `128 / 1,128` unordered pairs have `tr(T_r T_s) = 1/2` on axes 0 and 1 (`0 / 1,128` on axis 2) -> **2-adic obstructed**.
     - **`4x4x6:72 Q` (`compxed/fmm-4x4x6`):** `384 / 2,556` unordered pairs have reduced denominator `2` on axes 0 and 1 (`0 / 2,556` on axis 2) -> **2-adic obstructed**.
     - **`6x6x6:151 Q` (`compxed/fmm-4x4x6`):** `288` pairs with reduced denominator `2`, `216` with denominator `3`, and `72` with denominator `4` (of `11,325` unordered pairs) on all three axes -> **simultaneously 2-adic and 3-adic obstructed**.
   - **Machine-test scope:** The transformed-example numerical check in `verification/verify_obstructions.py` verifies denominator-histogram preservation under an explicit `GL_4(Q)^3 x (Q*)^{96}` transform; exact pairwise equality of every `tr(T_r T_s)` follows from the algebraic conjugation proof.

2. **AlphaTensor `4x4x4:47 (F_2)` Explicit 491-Row Mod-4 XOR Dual Certificate ([`certificates/mod4_certificate.json`](certificates/mod4_certificate.json)):**
   Lifting a binary scheme `(U, V, W)` from `F_2` to `Z/4Z` reduces to the `4,096 x 2,256` binary linear system `J x = b (mod 2)` where `b = ((T_int - T_MM)/2) mod 2`. The `491` unique equation indices in `certificates/mod4_certificate.json` XOR to `(0, 0, 0)` on all `2,256` variables and `1` on the RHS, providing an explicit reproducible Farkas dual witness. Exact `GF(2)` elimination independently confirms `rank(J) = 2117`, `rank([J|b]) = 2118`, and `dim(gauge) = 139 = nullity(J)` with all gauge tangent directions inside `ker(J)`.
   - **Prior art:** Mod-4 nonliftability at rank 47, the exact `2117 / 2118 / 139` Jacobian and gauge tangent-space ranks (with broader extension-field scope), and earlier dual witnesses and rank-48 surveys (including observed max `2159`) were previously established by **Kauers and Moosbauer** ([`arXiv:2212.01175`](https://arxiv.org/abs/2212.01175)), **Cloudroom** ([`matyasstoch/cloudroom-math`](https://github.com/matyasstoch/cloudroom-math/blob/c1afe73b1f6dc3175c702c72a7dffe36a9588ddb/manuscripts/004-4x4x4-rank47-negative-results/paper.md), Oct 8, 2026, Theorem 4), and **Stapleton** ([`drakestapleton/omega-fmm`](https://github.com/drakestapleton/omega-fmm/blob/71eb3ee0c747918e752fed93f6d0a526325439ad/paper/matmul4x4_hensel_collider.tex), Dec 6, 2026). Our contribution here is the explicit `491`-row XOR dual witness and its zero-dependency verifier.

3. **`4x4x4` Rank-48 `GF(2) -> Z/4Z` Liftability Survey (Reported-Only Empirical Summary):**
   - **Reported-only status:** An empirical survey of **403 distinct `F_2` rank-48 schemes** (`51` split/flip, `200` plus/flip, `152` longer walks with rank-49 excursions) observed **`0 / 403` lifts to `Z/4Z`** (`aug = jac + 1` throughout, `rank(J)` in `[2141, 2159]`, `104 / 403` at observed max `2159`, gauge rank `141`). Because the sampled schemes, walk generator, seeds, per-point XOR witnesses, and control files are **not bundled in this archive**, these numerical counts are strictly a **reported-only empirical summary** and cannot be independently replayed from this repository.
   - **Prior art and qualifications:** Stapleton (`drakestapleton/omega-fmm`, Dec 6, 2026) previously reported `0 / 332` rank-48 lifts with the same observed maximum `2159`. Both named integral rank-49 positive controls reduce modulo 2 to binary Strassen-squared (`2101 / 2101`, one distinct binary positive control). Jacobian rank `2159` is an observed sample maximum (general gauge upper bound `2304 - 141 = 2163`), NOT a proved universal upper bound or full-component impossibility proof.

---

## 5. Benchmark Methodology, Competitive Updates & Excluded Candidates

The original `2026-12-29` 32-cube closure (monotone restriction, 1-axis splitting, and Kronecker products with overshoot clamping and axis permutations) and leave-one-out (LOO) mutual closure aggregated public tables from `fmm.univ-lille.fr`, `dronperminov/FastMatrixMultiplication` (`0213dac7`), `compxed/fmm-4x4x6` (`b2cdf446`), `heht24-cyber/fmm-oblique-records` (`8822c8e8`), `perminov-serendipitous-17-32`, `solven-eu/matmulcatalog` (`3fdc31a8`, shards `d02..d32.json` plus `upstream-repo-ranks.json` and `upstream-refusals.json`), `gsidebottom/mat_mul` (`a39a5b6c`), `drakestapleton/omega-fmm`, `riorio3/fmm-records-2026`, `ZortexHQ`, and `waydelyle/fmm-ternary-records`. Historical benchmark closure inputs are reconstructed from those cited public repositories and commits rather than bundled in full inside this archive.

**Expanded competitive updates (`v1.0.2`):**
- **Pre-release comparator (`2026-12-29 22:00:20 UTC`):** `sriputumbaka/fmm-verified-table` (commit `02e49b74`, public PushEvent `31776152068`) predated our release and already contained 6 lower classic ranks (`9x13x13:969`, `5x13x15:666`, `7x12x16:868`, `5x16x16:858`, `7x9x13:557`, `9x11x13:828`) and 1 tie (`8x11x14:796`).
- **Post-release ties (`2026-12-30`):** `compxed/fmm-4x4x6` (commit `f69b65c6`) added 3 global ties (`5x7x14:346 ZT`, `5x21x24:1609 Q`, `7x12x17:930 Z[1/2]`) and 1 `ZT` tie (`3x14x15:462 ZT`).
- **Previously excluded candidates (not in `certificates/`):** `4x17x32:1412 Q` (beaten by `avivorly/matmul-explicit-schemes` `r13/4x17x32-r1398.json`, commit `0c26c5c0`, pushed `2026-12-12`) and `3x8x18:318 Q` (beaten by `compxed/fmm-4x4x6` `29d1a23c`, `2026-12-29T22:04:56Z`, rank `312 Z[1/2]`).
- **No method-novelty claim:** Block recombination plans grouping shared factors already existed in prior work (including `sriputumbaka/fmm-verified-table` and earlier literature); no claim of novelty is made for generic recombination methods.

---

## 6. Reproducible Verification

### 6.1 Exact C++20 Brent-Equation Verification (All 51 Tensors + 7 Negative Controls)

Requires a C++20 compiler with `__int128` support and the POSIX `gzip` executable on `PATH` (for `.json.gz` files, invoked via `fork()`/`execvp("gzip", {"gzip", "-dc", path})` without shell expansion). Supports `--threads N` (including `--threads 1` for deterministic serial verification). Parses exact 64-bit signed integer/rational tokens (strictly rejecting floating-point literals), validates 16-bit index limits (`R, m*n, n*p, m*p <= 65535`), and enforces pre-multiplication `__int128` overflow guards bounded by `LIM = 10^35` (`<< INT128_MAX ~ 1.7 * 10^38`):

```bash
clang++ -std=c++20 -O3 -Wall -Wextra verification/verify_tensors.cpp -o verify_tensors
./verify_tensors --all .
./verify_tensors --threads 1 --negtest certificates/global_49/5x7x14_m346_ZT.json.gz certificates/global_49/9x13x13_m972_Z12.json.gz
rm -f verify_tensors
```

Expected totals:
- `SUMMARY_GLOBAL  49/49  eqs=497444863`
- `SUMMARY_ZT_RING 2/2    eqs=2219400`
- `SUMMARY_TOTAL   51/51  eqs=499664263  failed=0`
- `NEGATIVE_CONTROLS_PASSED: 7/7`

### 6.2 Exact Python Obstruction & Histogram Verification

Requires **Python 3.10+** (uses PEP 604 `X | None` union-type annotations), zero third-party packages (stdlib only, exact `int` and `fractions.Fraction`). All validation checks use explicit exceptions so verification remains fully enforced under `python3 -O`:

```bash
python3 -O verification/verify_obstructions.py
```

Fetches and SHA-256-verifies the four upstream reference schemes (`factorizations_f2.npz`, `4x4x4_tensor.mpl.bz2`, `4x4x6_m72_Q.json`, `6x6x6_m151_Q.json`; pass `--cache-dir DIR` to reuse local copies), checks the 491-equation XOR certificate + `rank(J)=2117` / `rank([J|b])=2118` / `dim(gauge)=139`, checks denominator-histogram preservation under an explicit `GL_4(Q)^3 x (Q*)^{96}` transform, and verifies all three cyclic pair-trace reduced-denominator histograms (`128/1128`, `384/2556`, `288/216/72`).

### 6.3 Integrity Checksums & Figures

```bash
shasum -a 256 -c SHA256SUMS
python3 figures/make_figures.py   # macOS CoreGraphics (swift) + pure-Python PNG-8 optimizer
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
│   └── FINAL_PORTFOLIO.json               # Machine-readable manifest (51 archived schemes + competitive ledger + obstructions)
├── paper/
│   └── FINAL_REPORT.md                    # Complete technical report, full 51-scheme ledger, prior-art citations & proofs
├── certificates/
│   ├── global_49/                         # 49 archived exact global-candidate certificates (byte-identical to v1.0.1)
│   ├── ternary_2/                         # 2 separate pure-ternary ZT certificates (byte-identical to v1.0.1)
│   └── mod4_certificate.json              # 491-equation GF(2) XOR Farkas witness for AlphaTensor 4x4x4:47 (byte-identical)
├── verification/
│   ├── verify_tensors.cpp                 # Portable C++20 __int128 exact Brent-equation verifier (--threads N supported)
│   └── verify_obstructions.py             # Pure-Python 3.10+ (-O safe) verifier for mod-4 witness & trace histograms
└── figures/
    ├── make_figures.py                    # Reproducible figure generator
    ├── fig1_world_records_overview.png
    └── fig2_obstructions_and_synthesis.png
```
