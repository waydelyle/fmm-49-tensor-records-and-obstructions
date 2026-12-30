# Exact Matrix Multiplication Tensor Records (51 Certified Schemes), Cyclic Pair-Trace Histograms, and Mod-4 Hensel Lift Obstruction Certificate

- **Author:** Wayde Lyle (Independent, Isle of Man; ORCID: [`0009-0002-3379-4540`](https://orcid.org/0009-0002-3379-4540))
- **Initial Release Date (UTC):** 2026-12-29 (`v1.0.1` DOI: [`10.5281/zenodo.25771784`](https://doi.org/10.5281/zenodo.25771784); sibling DataCite record [`10.5281/zenodo.25771886`](https://doi.org/10.5281/zenodo.25771886) labeled `v1.0.0`)
- **Revision Date (UTC):** 2026-12-30 (`v1.0.2`: expanded competitive ledger, prior-art attribution, and scope clarifications; all 52 files under `certificates/` preserved byte-identical to `v1.0.1`)
- **Companion Repository:** [`waydelyle/fmm-ternary-records`](https://github.com/waydelyle/fmm-ternary-records) (`0` format overlap across all 51 tensor schemes)
- **Manifest:** [`data/FINAL_PORTFOLIO.json`](../data/FINAL_PORTFOLIO.json)
- **Exact Verifiers:** [`verification/verify_tensors.cpp`](../verification/verify_tensors.cpp) (C++20 `__int128`), [`verification/verify_obstructions.py`](../verification/verify_obstructions.py) (pure Python 3.10+ stdlib, `-O` safe)

---

## Abstract

We archive **51 exact, machine-verified matrix multiplication tensor schemes** across dimensions up to `32` (`49` global-candidate certificates in `certificates/global_49/` and `2` separate pure-ternary certificates in `certificates/ternary_2/`), verified in zero-float exact 128-bit integer arithmetic across all **`499,664,263`** Brent equations (`497,444,863` + `2,219,400`) with identically zero residuals and zero empty rank-1 terms. Against an expanded competitive comparison incorporating `sriputumbaka/fmm-verified-table` (commit `02e49b74`, public GitHub PushEvent `2026-12-29 22:00:20 UTC`), which predated our initial `v1.0.0`/`v1.0.1` releases (`22:28-22:44 UTC`) on 7 of the 9 classic (`<= 16`) formats (6 strictly lower ranks and 1 equal rank), the archive achieves **42 strict global improvements at release** (`2` classic `<= 16` and `40` large `17..32`; **`-395`** benchmark / **`-389`** leave-one-out strict-winner multiplications saved). Following three later global ties and one pure-ternary tie posted on `2026-12-30` in `compxed/fmm-4x4x6` (commit `f69b65c6`), **39 strict global records survive live as of `2026-12-30 18:00 UTC`** (`4x11x13:395 Z[1/2]` and `38` large `17..32` formats; **`-375`** benchmark / **`-369`** leave-one-out strict-winner savings). In addition, three pure-ternary (`ZT`) schemes provide ring-specific records: `6x15x15:867 ZT` (strict vs `868 Z/ZT`; global `855 Q`), `7x9x13:559 ZT` (ring-specific strict vs `563 ZT`, though superseded globally pre-release by Putumbaka `557`), and `3x14x15:462 ZT` (strict at release vs `468 ZT`, later tied on Dec 30 by `compxed`).

On the algebraic obstruction side, we provide independent verification, exact denominator histograms, and an explicit dual certificate, with full attribution to prior work:

1. **Exact Cyclic Pair-Trace Denominator Histograms (`GL(Qbar)^3 x (Qbar*)^{2R}`):** Building on the pairwise cyclic trace integrality barrier and `4x4x4:48` half-valued witness previously established by Moran, Schwartz, and Yuan (`arXiv:2602.13171`, Feb 2026, Section 3.2 & Proposition 3) and Aghilliotti (`Okidoki9903/unsolved-science`, commit `1f526f09`, Nov 30, 2026), we compute and machine-verify complete reduced-denominator histograms across all unordered pairs for `4x4x4:48 Z[1/2]` (`128/1,128` pairs with `tr = 1/2` on axes 0 and 1), `4x4x6:72 Q` (`384/2,556` pairs with reduced denominator `2` on axes 0 and 1), and `6x6x6:151 Q` (`288` with denominator `2`, `216` with denominator `3`, and `72` with denominator `4` of `11,325` pairs on all three axes).
2. **Explicit 491-Row Mod-4 XOR Dual Certificate for AlphaTensor `4x4x4:47 (F_2)`:** Building on prior mod-4 nonliftability and Jacobian rigidity (`2117 / 2118 / 139`) results by Kauers and Moosbauer (`arXiv:2212.01175`), Cloudroom (`matyasstoch/cloudroom-math`, Oct 8, 2026, Theorem 4), and Stapleton (`drakestapleton/omega-fmm`, Dec 6, 2026), we publish an explicit `491`-row `GF(2)` XOR Farkas witness ([`certificates/mod4_certificate.json`](../certificates/mod4_certificate.json)) summing to `(0, 0, 0)` on all `2,256` variables and `1` on the RHS, verified by standalone zero-dependency code.
3. **Reported-Only Empirical Summary of a `4x4x4` Rank-48 Liftability Survey:** We summarize an empirical `403`-scheme `F_2` rank-48 mod-4 lift survey (`0/403` lifts, `51 + 200 + 152` walk split, `104/403` at observed maximum Jacobian rank `2159`, matching the maximum previously reported by Stapleton `0/332`), explicitly labeled as reported-only because the sampled schemes, generator, seeds, per-point witnesses, and control files are not bundled in this archive.

---

## 1. Portfolio Summary and Competitive Ledger (`v1.0.2`)

![Exact Matrix Multiplication Tensor Improvements Overview](../figures/fig1_world_records_overview.png)

### 1.1 Reframed Portfolio Metrics

- **Archived Exact Tensor Schemes:** `51` (`49` in `certificates/global_49/` + `2` in `certificates/ternary_2/`; `499,664,263` exact Brent equations, `0` mismatches, `0` empty rank-1 terms; all byte-identical to `v1.0.1`).
- **Strict Global Improvements at Release (`2026-12-29`, Expanded Comparison):** **`42`** (`2` classic `<= 16`: `4x11x13:395 Z[1/2]`, `5x7x14:346 ZT`; `40` large `17..32`).
  - Strict-winner multiplications saved: **`-395`** vs expanded closed benchmark / **`-389`** under leave-one-out (LOO) mutual closure.
  - Signed net totals across all 49 archived global-candidate schemes (counting the 6 pre-release losing margins totaling `+15` negatively): `-380` benchmark / `-374` LOO.
  - Ring split of the 42 release-date strict improvements: **`1 ZT, 7 Z, 21 Z[1/2], 13 Q`** (`29/42 = 69.0%` ternary/integer/dyadic).
- **Surviving Strict Global Records Live (`2026-12-30 18:00 UTC`):** **`39`** (`1` classic `4x11x13:395 Z[1/2]` + `38` large `17..32`).
  - Strict-winner multiplications saved: **`-375`** vs live closed benchmark / **`-369`** under LOO mutual closure.
  - Signed net totals across all 49 archived global-candidate schemes: `-360` benchmark / `-354` LOO.
  - Ring split of the 39 live strict global records: **`0 ZT, 7 Z, 20 Z[1/2], 12 Q`** (`27/39 = 69.2%` integer/dyadic).
- **LOO Mutual Tightening & `omega_prev` Convention:** The sole mutual tightening among the 49 archived global-candidate schemes is `8x10x29`, whose benchmark bound `1458` tightens to `1452` under leave-one-out closure using the remaining schemes, leaving a strict `-6` independent gain at rank `1446`. In the tables and JSON manifest, `omega_prev` for `8x10x29` (`2.81858`) is computed from the leave-one-out bound `1452`.
- **Coefficient-Qualified Upper Bounds:** Comparing ranks against both characteristic-zero (`char-0`) and finite-field-inclusive (`incl-F2`) closures is a conservative rank screen, NOT a claim that non-integral certificates hold in every characteristic. Only the pure-ternary (`ZT`) and pure-integer (`Z`) schemes hold over every commutative ring including `F_2`; `Z[1/2]` schemes require `2` to be invertible (`char != 2`), and `Q` schemes require characteristic `0` (or primes not dividing their denominators).
- **Ring Split Across All 49 Archived Global-Candidate Schemes:** `2 ZT, 7 Z, 25 Z[1/2], 15 Q` (`34/49 = 69.4%` ternary/integer/dyadic).

### 1.2 Pre-Release and Post-Release Competitive Updates

1. **Pre-release comparator (`sriputumbaka/fmm-verified-table`, commit `02e49b74`):**
   GitHub public events recorded PushEvent `31776152068` (`public=true`, `main` head `02e49b74`) at **`2026-12-29 22:00:20 UTC`**, predating our portfolio timestamp (`22:28 UTC`), repository creation (`22:38:24 UTC`), and `v1.0.0`/`v1.0.1` releases (`22:40:06` and `22:44:26 UTC`). That table already contained **6 strictly lower classic ranks** (`9x13x13:969`, `5x13x15:666`, `7x12x16:868`, `5x16x16:858`, `7x9x13:557`, `9x11x13:828`; 858 is integral and the other six are dyadic, though labeled `Q` in the upstream table) and **1 equal rank** (`8x11x14:796`). Accordingly, those 7 classic formats are reclassified from global world records to `SUPERSEDED` (6) and `PRIOR TIE` (1). Note that our `7x9x13:559 ZT` scheme retains a ring-specific strict pure-ternary (`ZT`) improvement over the prior `563 ZT` bound (`-4 ZT`).
2. **Post-release ties (`compxed/fmm-4x4x6`, commit `f69b65c6`, `2026-12-30`):**
   Three global ties and one `ZT` tie were committed on `2026-12-30`: `5x7x14:346 ZT` (commit `474b205c`, `10:30:22 UTC`; `compxed/SOURCES.md` acknowledges Lyle for `5x7x14`), `3x14x15:462 ZT` (commit `a977b8d7`, `13:15:38 UTC`), and `5x21x24:1609 Q` and `7x12x17:930 Z[1/2]` (commit `8a82da3a`, `15:29:34 UTC`). These are later ties rather than pre-release priority losses; they reduce the live strict global record count from `42` (at release) to `39` (as of `2026-12-30 18:00 UTC`).
3. **Companion Repository Disjointness:** The four formats in `waydelyle/fmm-ternary-records` (`7x7x14`, `7x7x13`, `3x7x15`, `6x6x13`) have zero overlap with all 51 formats archived here.

### 1.3 Complete 51-Scheme Format-by-Format Competitive Ledger

Values in the `Orig. Bench`, `Expanded Dec 29`, and `Live Dec 30` columns give the best competing closed bounds excluding this repository and its identified downstream imports. The final two rows compare pure-ternary (`ZT`) ranks only. Status labels distinguish **Strict Global** (`39` live), **Later Tie Dec 30** (`3` global + `1` `ZT`; strict at release), **Prior Tie** (`1` pre-release), and **Superseded** (`6` pre-release; `7x9x13` retains **Strict ZT**). No claim of optimal mathematical rank is implied.

#### Part A: All 9 Classic (`max dim <= 16`) Archived Schemes

| Format | Rank | Ring | Orig. Bench | Expanded Dec 29 | Live Dec 30 | LOO (Orig.) | Omega (`prev -> new`) | Brent Eqs | Status (`2026-12-30`) | Certificate |
|---|---:|---|---:|---:|---:|---:|---|---:|---|---|
| **`4x11x13`** | **395** | `Z[1/2]` | 396 | 396 | 396 | 396 | `2.82625 -> 2.82505` | 327,184 | **Strict Global (-1)** | [`4x11x13_m395_Z12.json.gz`](../certificates/global_49/4x11x13_m395_Z12.json.gz) |
| **`5x7x14`** | **346** | `ZT` | 349 | 349 | 346 | 349 | `2.83566 -> 2.83148` | 240,100 | Later Tie Dec 30 (strict at release, -3 / -5 ZT) | [`5x7x14_m346_ZT.json.gz`](../certificates/global_49/5x7x14_m346_ZT.json.gz) |
| **`7x9x13`** | **559** | `ZT` | 560 | 557 | 557 | 560 | `2.82999 -> 2.82919` | 670,761 | Superseded Globally (`557`); **Strict ZT (-4 vs 563)** | [`7x9x13_m559_ZT.json.gz`](../certificates/global_49/7x9x13_m559_ZT.json.gz) |
| **`8x11x14`** | **796** | `Z[1/2]` | 798 | 796 | 796 | 798 | `2.81692 -> 2.81586` | 1,517,824 | Prior Tie (`02e49b74`: `796`) | [`8x11x14_m796_Z12.json.gz`](../certificates/global_49/8x11x14_m796_Z12.json.gz) |
| **`9x13x13`** | **972** | `Z[1/2]` | 977 | 969 | 969 | 977 | `2.81877 -> 2.81667` | 2,313,441 | Superseded Pre-Release (`02e49b74`: `969`) | [`9x13x13_m972_Z12.json.gz`](../certificates/global_49/9x13x13_m972_Z12.json.gz) |
| **`5x13x15`** | **667** | `Z[1/2]` | 671 | 666 | 666 | 671 | `2.83712 -> 2.83452` | 950,625 | Superseded Pre-Release (`02e49b74`: `666`) | [`5x13x15_m667_Z12.json.gz`](../certificates/global_49/5x13x15_m667_Z12.json.gz) |
| **`7x12x16`** | **870** | `Q` | 872 | 868 | 868 | 872 | `2.81983 -> 2.81887` | 1,806,336 | Superseded Pre-Release (`02e49b74`: `868`) | [`7x12x16_m870_Q.json.gz`](../certificates/global_49/7x12x16_m870_Q.json.gz) |
| **`5x16x16`** | **863** | `Q` | 864 | 858 | 858 | 864 | `2.83519 -> 2.83471` | 1,638,400 | Superseded Pre-Release (`02e49b74`: `858`) | [`5x16x16_m863_Q.json.gz`](../certificates/global_49/5x16x16_m863_Q.json.gz) |
| **`9x11x13`** | **830** | `Z[1/2]` | 831 | 828 | 828 | 831 | `2.81672 -> 2.81621` | 1,656,369 | Superseded Pre-Release (`02e49b74`: `828`) | [`9x11x13_m830_Z12.json.gz`](../certificates/global_49/9x11x13_m830_Z12.json.gz) |

Structural note: `5x7x14:346 ZT` has a single connected contraction-adjacency component on all three axes (`346 / 346 / 346`), proving that it cannot be obtained as a termwise direct-sum axis split even after compatible characteristic-zero basis changes.

#### Part B: All 40 Large (`17 <= max dim <= 32`) Schemes (40 Strict at Release / 38 Live Dec 30)

| # | Format | Rank | Ring | Expanded Dec 29 | LOO Mutual | Live Dec 30 | Saving (Bench / LOO) | Omega (`prev -> new`) | Brent Eqs | Status (`2026-12-30`) | Certificate |
|---:|---|---:|---|---:|---:|---:|---:|---|---:|---|---|
| 1 | **`14x28x32`** | **6896** | `Z` | 6928 | 6928 | 6928 | **-32 / -32** | `2.81127 -> 2.80980` | 157,351,936 | **Strict Global** | [`14x28x32_m6896_Z.json.gz`](../certificates/global_49/14x28x32_m6896_Z.json.gz) |
| 2 | **`10x14x26`** | **2197** | `Z` | 2226 | 2226 | 2226 | **-29 / -29** | `2.82008 -> 2.81528` | 13,249,600 | **Strict Global** | [`10x14x26_m2197_Z.json.gz`](../certificates/global_49/10x14x26_m2197_Z.json.gz) |
| 3 | **`21x21x32`** | **7416** | `Z` | 7440 | 7440 | 7440 | **-24 / -24** | `2.79901 -> 2.79799` | 199,148,544 | **Strict Global** | [`21x21x32_m7416_Z.json.gz`](../certificates/global_49/21x21x32_m7416_Z.json.gz) |
| 4 | **`8x10x26`** | **1294** | `Q` | 1312 | 1312 | 1312 | **-18 / -18** | `2.81906 -> 2.81363` | 4,326,400 | **Strict Global** | [`8x10x26_m1294_Q.json.gz`](../certificates/global_49/8x10x26_m1294_Q.json.gz) |
| 5 | **`7x13x27`** | **1550** | `Q` | 1566 | 1566 | 1566 | **-16 / -16** | `2.82691 -> 2.82296` | 6,036,849 | **Strict Global** | [`7x13x27_m1550_Q.json.gz`](../certificates/global_49/7x13x27_m1550_Q.json.gz) |
| 6 | **`5x20x32`** | **2052** | `Q` | 2068 | 2068 | 2068 | **-16 / -16** | `2.83772 -> 2.83484` | 10,240,000 | **Strict Global** | [`5x20x32_m2052_Q.json.gz`](../certificates/global_49/5x20x32_m2052_Q.json.gz) |
| 7 | **`5x14x27`** | **1243** | `Q` | 1258 | 1258 | 1258 | **-15 / -15** | `2.83813 -> 2.83337` | 3,572,100 | **Strict Global** | [`5x14x27_m1243_Q.json.gz`](../certificates/global_49/5x14x27_m1243_Q.json.gz) |
| 8 | **`5x21x24`** | **1609** | `Q` | 1624 | 1624 | 1609 | -15 / -15 (rel.) | `2.83170 -> 2.82815` | 6,350,400 | Later Tie Dec 30 (`compxed`) | [`5x21x24_m1609_Q.json.gz`](../certificates/global_49/5x21x24_m1609_Q.json.gz) |
| 9 | **`7x9x21`** | **847** | `Q` | 859 | 859 | 859 | **-12 / -12** | `2.81974 -> 2.81387` | 1,750,329 | **Strict Global** | [`7x9x21_m847_Q.json.gz`](../certificates/global_49/7x9x21_m847_Q.json.gz) |
| 10 | **`8x10x27`** | **1332** | `Q` | 1344 | 1344 | 1344 | **-12 / -12** | `2.81461 -> 2.81111` | 4,665,600 | **Strict Global** | [`8x10x27_m1332_Q.json.gz`](../certificates/global_49/8x10x27_m1332_Q.json.gz) |
| 11 | **`5x15x30`** | **1438** | `Z[1/2]` | 1450 | 1450 | 1450 | **-12 / -12** | `2.82923 -> 2.82600` | 5,062,500 | **Strict Global** | [`5x15x30_m1438_Z12.json.gz`](../certificates/global_49/5x15x30_m1438_Z12.json.gz) |
| 12 | **`8x10x29`** | **1446** | `Q` | 1458 | 1452 | 1458 | **-12 / -6** | `2.81858* -> 2.81698` | 5,382,400 | **Strict Global** | [`8x10x29_m1446_Q.json.gz`](../certificates/global_49/8x10x29_m1446_Q.json.gz) |
| 13 | **`10x14x23`** | **1976** | `Z` | 1988 | 1988 | 1988 | **-12 / -12** | `2.82088 -> 2.81863` | 10,368,400 | **Strict Global** | [`10x14x23_m1976_Z.json.gz`](../certificates/global_49/10x14x23_m1976_Z.json.gz) |
| 14 | **`5x14x20`** | **932** | `Z[1/2]` | 942 | 942 | 942 | **-10 / -10** | `2.83591 -> 2.83150` | 1,960,000 | **Strict Global** | [`5x14x20_m932_Z12.json.gz`](../certificates/global_49/5x14x20_m932_Z12.json.gz) |
| 15 | **`4x12x31`** | **980** | `Z` | 990 | 990 | 990 | **-10 / -10** | `2.83266 -> 2.82849` | 2,214,144 | **Strict Global** | [`4x12x31_m980_Z.json.gz`](../certificates/global_49/4x12x31_m980_Z.json.gz) |
| 16 | **`10x11x20`** | **1380** | `Z` | 1390 | 1390 | 1390 | **-10 / -10** | `2.82102 -> 2.81821` | 4,840,000 | **Strict Global** | [`10x11x20_m1380_Z.json.gz`](../certificates/global_49/10x11x20_m1380_Z.json.gz) |
| 17 | **`5x15x29`** | **1407** | `Z[1/2]` | 1417 | 1417 | 1417 | **-10 / -10** | `2.83273 -> 2.82996` | 4,730,625 | **Strict Global** | [`5x15x29_m1407_Z12.json.gz`](../certificates/global_49/5x15x29_m1407_Z12.json.gz) |
| 18 | **`8x10x30`** | **1488** | `Q` | 1498 | 1498 | 1498 | **-10 / -10** | `2.81833 -> 2.81574` | 5,760,000 | **Strict Global** | [`8x10x30_m1488_Q.json.gz`](../certificates/global_49/8x10x30_m1488_Q.json.gz) |
| 19 | **`6x9x23`** | **772** | `Z[1/2]` | 780 | 780 | 780 | **-8 / -8** | `2.80412 -> 2.79978` | 1,542,564 | **Strict Global** | [`6x9x23_m772_Z12.json.gz`](../certificates/global_49/6x9x23_m772_Z12.json.gz) |
| 20 | **`7x9x23`** | **931** | `Z[1/2]` | 939 | 939 | 939 | **-8 / -8** | `2.82120 -> 2.81767` | 2,099,601 | **Strict Global** | [`7x9x23_m931_Z12.json.gz`](../certificates/global_49/7x9x23_m931_Z12.json.gz) |
| 21 | **`7x13x17`** | **1014** | `Z[1/2]` | 1022 | 1022 | 1022 | **-8 / -8** | `2.83066 -> 2.82745` | 2,393,209 | **Strict Global** | [`7x13x17_m1014_Z12.json.gz`](../certificates/global_49/7x13x17_m1014_Z12.json.gz) |
| 22 | **`5x13x27`** | **1165** | `Q` | 1173 | 1173 | 1173 | **-8 / -8** | `2.83820 -> 2.83545` | 3,080,025 | **Strict Global** | [`5x13x27_m1165_Q.json.gz`](../certificates/global_49/5x13x27_m1165_Q.json.gz) |
| 23 | **`10x14x17`** | **1494** | `Z` | 1502 | 1502 | 1502 | **-8 / -8** | `2.82239 -> 2.82033` | 5,664,400 | **Strict Global** | [`10x14x17_m1494_Z.json.gz`](../certificates/global_49/10x14x17_m1494_Z.json.gz) |
| 24 | **`5x9x23`** | **690** | `Z[1/2]` | 697 | 697 | 697 | **-7 / -7** | `2.82914 -> 2.82478` | 1,071,225 | **Strict Global** | [`5x9x23_m690_Z12.json.gz`](../certificates/global_49/5x9x23_m690_Z12.json.gz) |
| 25 | **`7x13x18`** | **1057** | `Z[1/2]` | 1064 | 1064 | 1064 | **-7 / -7** | `2.82512 -> 2.82245` | 2,683,044 | **Strict Global** | [`7x13x18_m1057_Z12.json.gz`](../certificates/global_49/7x13x18_m1057_Z12.json.gz) |
| 26 | **`5x9x21`** | **633** | `Z[1/2]` | 639 | 639 | 639 | **-6 / -6** | `2.82867 -> 2.82454` | 893,025 | **Strict Global** | [`5x9x21_m633_Z12.json.gz`](../certificates/global_49/5x9x21_m633_Z12.json.gz) |
| 27 | **`8x14x17`** | **1200** | `Z[1/2]` | 1206 | 1206 | 1206 | **-6 / -6** | `2.81859 -> 2.81661` | 3,625,216 | **Strict Global** | [`8x14x17_m1200_Z12.json.gz`](../certificates/global_49/8x14x17_m1200_Z12.json.gz) |
| 28 | **`5x9x22`** | **662** | `Z[1/2]` | 667 | 667 | 667 | **-5 / -5** | `2.82824 -> 2.82497` | 980,100 | **Strict Global** | [`5x9x22_m662_Z12.json.gz`](../certificates/global_49/5x9x22_m662_Z12.json.gz) |
| 29 | **`7x11x17`** | **861** | `Z[1/2]` | 866 | 866 | 866 | **-5 / -5** | `2.82731 -> 2.82489` | 1,713,481 | **Strict Global** | [`7x11x17_m861_Z12.json.gz`](../certificates/global_49/7x11x17_m861_Z12.json.gz) |
| 30 | **`4x12x17`** | **546** | `Z[1/2]` | 550 | 550 | 550 | **-4 / -4** | `2.82348 -> 2.82021` | 665,856 | **Strict Global** | [`4x12x17_m546_Z12.json.gz`](../certificates/global_49/4x12x17_m546_Z12.json.gz) |
| 31 | **`4x12x18`** | **576** | `Z[1/2]` | 580 | 580 | 580 | **-4 / -4** | `2.82317 -> 2.82010` | 746,496 | **Strict Global** | [`4x12x18_m576_Z12.json.gz`](../certificates/global_49/4x12x18_m576_Z12.json.gz) |
| 32 | **`5x11x17`** | **636** | `Z[1/2]` | 640 | 640 | 640 | **-4 / -4** | `2.83375 -> 2.83100` | 874,225 | **Strict Global** | [`5x11x17_m636_Z12.json.gz`](../certificates/global_49/5x11x17_m636_Z12.json.gz) |
| 33 | **`6x8x21`** | **655** | `Z[1/2]` | 659 | 659 | 659 | **-4 / -4** | `2.81564 -> 2.81300` | 1,016,064 | **Strict Global** | [`6x8x21_m655_Z12.json.gz`](../certificates/global_49/6x8x21_m655_Z12.json.gz) |
| 34 | **`5x13x17`** | **750** | `Z[1/2]` | 754 | 754 | 754 | **-4 / -4** | `2.83637 -> 2.83410` | 1,221,025 | **Strict Global** | [`5x13x17_m750_Z12.json.gz`](../certificates/global_49/5x13x17_m750_Z12.json.gz) |
| 35 | **`7x9x20`** | **812** | `Q` | 816 | 816 | 816 | **-4 / -4** | `2.81743 -> 2.81536` | 1,587,600 | **Strict Global** | [`7x9x20_m812_Q.json.gz`](../certificates/global_49/7x9x20_m812_Q.json.gz) |
| 36 | **`7x9x22`** | **890** | `Q` | 894 | 894 | 894 | **-4 / -4** | `2.81817 -> 2.81631` | 1,920,996 | **Strict Global** | [`7x9x22_m890_Q.json.gz`](../certificates/global_49/7x9x22_m890_Q.json.gz) |
| 37 | **`6x11x22`** | **912** | `Z[1/2]` | 916 | 916 | 916 | **-4 / -4** | `2.81018 -> 2.80837` | 2,108,304 | **Strict Global** | [`6x11x22_m912_Z12.json.gz`](../certificates/global_49/6x11x22_m912_Z12.json.gz) |
| 38 | **`6x8x17`** | **536** | `Q` | 539 | 539 | 539 | **-3 / -3** | `2.81444 -> 2.81194` | 665,856 | **Strict Global** | [`6x8x17_m536_Q.json.gz`](../certificates/global_49/6x8x17_m536_Q.json.gz) |
| 39 | **`5x10x17`** | **581** | `Z[1/2]` | 584 | 584 | 584 | **-3 / -3** | `2.83307 -> 2.83078` | 722,500 | **Strict Global** | [`5x10x17_m581_Z12.json.gz`](../certificates/global_49/5x10x17_m581_Z12.json.gz) |
| 40 | **`7x12x17`** | **930** | `Z[1/2]` | 932 | 932 | 930 | -2 / -2 (rel.) | `2.82378 -> 2.82289` | 2,039,184 | Later Tie Dec 30 (`compxed`) | [`7x12x17_m930_Z12.json.gz`](../certificates/global_49/7x12x17_m930_Z12.json.gz) |

`*` For `8x10x29`, `omega_prev = 2.81858` is computed from the leave-one-out mutual bound `1452` (not the uncoupled benchmark bound `1458`).

#### Part C: Separate Ring-Specific Pure-Ternary (`ZT`) Schemes (`certificates/ternary_2/`)

| Format | Rank | Ring | Prior `ZT` Closed | Live Dec 30 `ZT` | Global All-Field | Gain (`ZT`) | Brent Eqs | Status (`2026-12-30`) | Certificate |
|---|---:|---|---:|---:|---:|---:|---:|---|---|
| **`6x15x15`** | **867** | `ZT` | 868 (`Z`/`ZT`) | **868** | 855 (`Q`) | **-1** | 1,822,500 | **Strict `ZT` Record** | [`6x15x15_m867_ZT.json`](../certificates/ternary_2/6x15x15_m867_ZT.json) |
| **`3x14x15`** | **462** | `ZT` | 468 (`ZT`) | 462 | 462 (`Z`) | -6 (at release) | 396,900 | Later `ZT` Tie Dec 30 (`compxed`) | [`3x14x15_m462_ZT.json`](../certificates/ternary_2/3x14x15_m462_ZT.json) |

(Together with `7x9x13:559 ZT` in Part A, which improves `563 ZT` by `-4` despite losing globally to Putumbaka `557`, the 51-scheme archive contains **3 ring-specific pure-ternary (`ZT`) records**: `6x15x15:867 ZT` and `7x9x13:559 ZT` remain strict in `ZT` as of `2026-12-30 18:00 UTC`, and `3x14x15:462 ZT` was strict at release and later tied on Dec 30. Note that the prior `3x14x15:462 Z` scheme and its `231 Z` parent both contain magnitude-2 entries, so neither was pure ternary.)

### 1.4 Construction Families Used (No Method-Novelty Claim)

We document the three exact construction patterns used to produce the archived schemes without claiming method priority (block recombination plans grouping shared factors already existed in prior work, including `sriputumbaka/fmm-verified-table` and earlier literature; the contribution lies in the surviving exact tensor certificates):

1. **Shared-Factor Block Recombination with Pre-Instantiation Lane Projection (46 archived global-candidate schemes; 39 release-strict / 37 live-strict):**
   Projects outer block factors along lane hyperplanes before instantiating inner child schemes, then merges 2-term and 3-term collinear shared factors across lanes while preserving exact rational, dyadic, integer, or ternary coefficients.
2. **Shared-`U` Pair Pure-Integer Block Lifting (2 large `Z` strict records: `14x28x32:6896 Z` and `21x21x32:7416 Z`; `-56` saved; `356,500,480` Brent equations):**
   Starting from the `7x7x16:496 ZT` parent scheme (`448` singleton `U`-factors and `24` disjoint pairs sharing `U` up to sign), each singleton is lifted by an inner `2x4x2` (cost `14`) or `3x3x2` (cost `15`) block, while each shared-`U` pair merges its two right operands and invokes a `2x4x4` (cost `26`, saving `2` per pair) or `3x3x4` (cost `29`, saving `1` per pair) block, yielding `448*14 + 24*26 = 6896` (`-32` vs `6928`) and `448*15 + 24*29 = 7416` (`-24` vs `15*496 = 7440`), both with pure integer entries of maximum absolute value `2` and connected contraction graphs on all three axes (`6896/6896/6896` and `7416/7416/7416`).
3. **Depth-2 Oblique Hyperplane Projection (`5x7x14:346 ZT`; strict at release, later tied Dec 30):**
   Obtained from a `6x7x15:420 ZT` parent via depth-2 oblique hyperplane projection followed by exact 3-mode rank reduction while maintaining strictly ternary coefficients `{-1, 0, +1}`.

---

## 2. Benchmark Closure Scope & Excluded Candidates

### 2.1 Closure Construction and Historical Snapshot Scope

Every candidate was tested against fixed-point 32-cube closure (monotone restriction, 1-axis splitting, and Kronecker products with overshoot clamping and independent axis sorting) as well as leave-one-out (LOO) mutual closure across both `char-0` and conservative `incl-F2` tables. The initial `2026-12-29` benchmark aggregated:

1. `fmm.univ-lille.fr` (`5,426` table rows; `5,599` dimension strings)
2. `dronperminov/FastMatrixMultiplication` (commit `0213dac7`, `680` format rows)
3. `compxed/fmm-4x4x6` (commit `b2cdf446`, `703` CSV rows)
4. `heht24-cyber/fmm-oblique-records` (commit `8822c8e8`, `58` rows)
5. `perminov-serendipitous-17-32` (`971` rows)
6. `solven-eu/matmulcatalog` (commit `3fdc31a8`, all 31 shards `d02..d32.json` totaling `20,922` non-commutative entries, strictly excluding commutative schemes, plus `references/catalogs/upstream-repo-ranks.json` and `upstream-refusals.json`)
7. `gsidebottom/mat_mul` (commit `a39a5b6c`)
8. `drakestapleton/omega-fmm`, `riorio3/fmm-records-2026`, `ZortexHQ`, and `waydelyle/fmm-ternary-records`

**Input archival scope:** Historical benchmark closure inputs and closure scripts are reconstructed from the cited public repositories and commit hashes above rather than bundled in full inside this archive. Comparative priority is always conditional on public coverage at the stated snapshot timestamp (`2026-12-29 22:28 UTC` expanded with `sriputumbaka/fmm-verified-table` `02e49b74`; live update `2026-12-30 18:00 UTC` with `compxed/fmm-4x4x6` `f69b65c6`).

### 2.2 Previously Excluded Candidates (Not in `certificates/`)

1. **`4x17x32:1412 Q` (EXCLUDED):** Excluded prior to `v1.0.0` after extended verification against `solven-eu/matmulcatalog/references/catalogs/upstream-repo-ranks.json` and `upstream-refusals.json` confirmed an earlier exact rank-`1398 Q` tensor in `avivorly/matmul-explicit-schemes` (`r13/4x17x32-r1398.json`, commit `0c26c5c0`, pushed `2026-12-12`).
2. **`3x8x18:318 Q` (EXCLUDED):** Excluded prior to `v1.0.0` after `compxed/fmm-4x4x6` (commit `29d1a23c`, `2026-12-29T22:04:56Z`) published exact rank `312 Z[1/2]`.

---

## 3. Algebraic Obstruction Results, Prior Art, and Exact Certificates

![Portfolio Status Profile and Algebraic Obstruction Data](../figures/fig2_obstructions_and_synthesis.png)

### 3.1 Cyclic Pair-Trace Integrality Barrier & Exact Denominator Histograms

**Prior Art Attribution:** The pairwise cyclic trace integrality barrier and the explicit `4x4x4` rank-48 half-valued witness (`tr = 1/2`) precluding integrality were previously established by **Moran, Schwartz, and Yuan** (`arXiv:2602.13171`, February 2026, Section 3.2 & Proposition 3) and **Aghilliotti** (`Okidoki9903/unsolved-science`, commit `1f526f09`, November 30, 2026, treating the `4x4x4:48` rational orbit, rescaling, disjoint half-pairs, and 2-adic implication). Our contribution here is independent exact verification plus complete reduced-denominator histograms across all unordered pairs for ranks `48`, `72`, and `151`, and applications to `4x4x6:72 Q` and `6x6x6:151 Q`.

**Setup.** Represent an exact rank-`R` bilinear scheme for `<m, n, p>` in trace convention as `R` triples of matrices `(U_r, V_r, W_r)` of shapes `m x n`, `n x p`, and `p x m` over `Qbar`, satisfying
`tr(A B C) = sum_{r=1}^R tr(U_r^T A) tr(V_r^T B) tr(W_r^T C)`.
(Any direct-convention scheme `(U_r, V_r, W_r^{dir})` converts to trace convention via `W_r = (W_r^{dir})^T`.)

For each cyclic axis, define the square endomorphisms:
- Axis 0 (`m x m`): `T_r^{(0)} = U_r V_r W_r`
- Axis 1 (`n x n`): `T_r^{(1)} = V_r W_r U_r`
- Axis 2 (`p x p`): `T_r^{(2)} = W_r U_r V_r`

The de Groote isotropy and term-rescaling group `G = GL_m(Qbar) x GL_n(Qbar) x GL_p(Qbar) x (Qbar*)^{2R}` acts on schemes by:
`(U_r, V_r, W_r) |-> (a_r P U_r Q^{-1}, b_r Q V_r R^{-1}, c_r R W_r P^{-1})`
where `(P, Q, R) in GL_m(Qbar) x GL_n(Qbar) x GL_p(Qbar)` and `(a_r, b_r, c_r) in (Qbar*)^3` satisfies `a_r b_r c_r = 1` for every `r = 1, ..., R`. Because the constraint `a_r b_r c_r = 1` leaves **two** free nonzero parameters per term (e.g., `(a_r, b_r) in (Qbar*)^2` with `c_r = (a_r b_r)^{-1}`), the per-term rescaling torus has dimension **`2R`** before quotienting any kernel of the action. (This corrects the printed exponent `R` in `v1.0.1`.)

**Proposition (Pairwise Cyclic Trace Invariance; cf. Moran, Schwartz, and Yuan `arXiv:2602.13171` Sec. 3.2 & Prop. 3; Aghilliotti 2026).** *For every axis `k in {0, 1, 2}` and every pair of indices `(r, s)`, the cyclic trace `tr(T_r^{(k)} T_s^{(k)})` is identically invariant under `G = GL_m(Qbar) x GL_n(Qbar) x GL_p(Qbar) x (Qbar*)^{2R}`. In particular, for any finite place `v` of a number field `K` containing the entries (with specified embedding into `Qbar` for non-rational entries; over `Q`, any prime `p`), if `v(tr(T_r^{(k)} T_s^{(k)})) < 0` for some pair `(r, s)`, then the `G`-orbit of the scheme contains NO scheme with coefficients in the local valuation ring `O_{K,v}` (resp. `Z_p`), in `Z`, or in any ring of algebraic integers `O_L`.*

**Proof.** Under `(P, Q, R; a, b, c) in G`, on axis 0 we have
`T'_r = (a_r P U_r Q^{-1})(b_r Q V_r R^{-1})(c_r R W_r P^{-1}) = (a_r b_r c_r) P (U_r V_r W_r) P^{-1} = P T_r^{(0)} P^{-1}`.
Therefore, for any pair `(r, s)`,
`tr(T'_r T'_s) = tr(P T_r^{(0)} P^{-1} P T_s^{(0)} P^{-1}) = tr(P T_r^{(0)} T_s^{(0)} P^{-1}) = tr(T_r^{(0)} T_s^{(0)})`
by cyclicity of trace. The identical conjugation argument holds on axes 1 (conjugation by `Q`) and 2 (conjugation by `R`).

Now suppose some representative `(U'_r, V'_r, W'_r)` in the `G`-orbit has all entries in a ring of algebraic integers `O_L` (or in `Z_p`, or in `Z`). Closure under addition and multiplication implies `tr(T'_r T'_s) in O_L` (resp. `Z_p`, `Z`). For a rational trace `q = tr(T_r^{(k)} T_s^{(k)}) in Q`, `q in O_L` if and only if `q in Z` (since `Z` is integrally closed in `Q`), and `q in Z_p` if and only if `v_p(q) >= 0`. More generally, for non-rational entries in a number field `K`, specifying a finite place `v` gives `v(tr(T_r^{(k)} T_s^{(k)})) >= 0` for every representative over `O_{K,v}` or `O_L`. Hence any negative valuation unconditionally excludes the entire `G`-orbit from `Z_p` (resp. `O_{K,v}`) and from every ring of algebraic integers `O_L`. Q.E.D.

**Machine-Verified Exact Denominator Histograms (`verification/verify_obstructions.py`):**

| Reference Scheme | Format & Rank | Unordered Pairs `R(R-1)/2` | Exact Reduced-Denominator Histogram of `tr(T_r T_s)` | Obstructed Primes |
|---|---:|---:|---|---|
| Lille / AlphaEvolve (`4x4x4_tensor.mpl.bz2`) | `4x4x4`, `R=48` (`Z[1/2]`) | 1,128 | Axes 0 & 1: `1,000` denom `1`, **`128`** denom `2` (all equal to `1/2`); Axis 2: `1,128` denom `1` | **`p = 2`** (witness anticipated by Moran-Schwartz-Yuan & Aghilliotti) |
| `compxed/fmm-4x4x6` (`4x4x6_m72_Q.json`) | `4x4x6`, `R=72` (`Q`) | 2,556 | Axes 0 & 1: `2,172` denom `1`, **`384`** reduced denom `2`; Axis 2: `2,556` denom `1` | **`p = 2`** (new histogram & application) |
| `compxed/fmm-4x4x6` (`6x6x6_m151_Q.json`) | `6x6x6`, `R=151` (`Q`) | 11,325 | All 3 axes: `10,749` denom `1`, **`288`** denom `2`, **`216`** denom `3`, **`72`** denom `4` | **`p = 2` and `p = 3`** (new histogram & application) |

Note on `verify_obstructions.py` transformed check: The numerical transformed-scheme check on Lille `4x4x4:48` verifies **denominator-histogram preservation** under an explicit non-trivial transform in `GL_4(Q)^3 x (Q*)^{96}`; exact pairwise invariance of each individual `tr(T_r T_s)` is established by the algebraic proof above.

---

### 3.2 AlphaTensor `4x4x4:47 (F_2)` Explicit 491-Row Mod-4 XOR Dual Certificate

**Prior Art Attribution:** Failed mod-4 Hensel lifting at rank 47 was previously reported by **Kauers and Moosbauer** (`arXiv:2212.01175`). Mod-4 nonliftability of AlphaTensor's `4x4x4:47` scheme, together with the exact Jacobian and gauge tangent-space ranks `rank(J) = 2117`, `rank([J | b]) = 2118`, and `dim(gauge) = 139` (with broader extension-field scope), was previously established by **Cloudroom** (`matyasstoch/cloudroom-math`, October 8, 2026, Theorem 4). **Stapleton** (`drakestapleton/omega-fmm`, December 6, 2026) previously published an explicit weight-560 dual witness for AlphaTensor `4x4x4:47` along with a `0 / 332` rank-48 lift survey attaining observed maximum Jacobian rank `2159`. Our contribution here is the explicit **`491`-row `GF(2)` XOR dual certificate** ([`certificates/mod4_certificate.json`](../certificates/mod4_certificate.json)) and standalone zero-dependency verification.

**Setup.** Let `(U, V, W)` be a binary (`{0, 1}`-valued) matrix multiplication scheme for `<4, 4, 4>` of rank `R = 47` in trace convention, satisfying `T_int[a, b, c] = sum_{r=1}^{47} U[r, a] V[r, b] W[r, c] == T_MM[a, b, c] (mod 2)` for all `a, b, c in {0, ..., 15}`.

Any lift of `(U, V, W)` from `F_2` to `Z/4Z` has the unique form
`U' = U + 2 dU (mod 4)`, `V' = V + 2 dV (mod 4)`, `W' = W + 2 dW (mod 4)`
with `dU, dV, dW in F_2^{47 x 16}` (`3 * 47 * 16 = 2,256` binary variables). Expanding `U'[r, a] V'[r, b] W'[r, c] mod 4` kills all terms divisible by `4`, leaving:
`T_int[a, b, c] + 2 sum_{r=1}^{47} (dU[r,a] V[r,b] W[r,c] + U[r,a] dV[r,b] W[r,c] + U[r,a] V[r,b] dW[r,c]) == T_MM[a, b, c] (mod 4)`.
Dividing the even integer difference `T_int - T_MM` by `2` yields an exact linear system over `GF(2)`:
`J x = b (mod 2)`,
where `J in F_2^{4096 x 2256}` is the binary Jacobian and `b[256a + 16b + c] = ((T_int[a,b,c] - T_MM[a,b,c]) / 2) mod 2`.

**Explicit Farkas Certificate (`certificates/mod4_certificate.json`):** For AlphaTensor's `4x4x4` rank-47 `F_2` scheme (`factorizations_f2.npz`, member `4,4,4.npy`, SHA-256 `dbb26eb19bc009a311bb69d9b10b5f33c2dd0e1f40e7e92301c9a47b2a602fd0`), the file [`certificates/mod4_certificate.json`](../certificates/mod4_certificate.json) lists `491` distinct equation indices `S subset {0, ..., 4095}`. Direct XOR summation over `S` verifies:
- `sum_{idx in S} J[idx, :] == 0` identically across all `2,256` binary variables (`0` nonzeros on `dU`, `0` on `dV`, `0` on `dW`), and
- `sum_{idx in S} b[idx] == 1 (mod 2)`.

Hence `0 = 1 (mod 2)` would follow from any solution `x in F_2^{2256}`, certifying directly that no mod-4 lift exists (and therefore no lift to `Z_2` or `Z`). Independent `GF(2)` Gaussian elimination over all `4,096` equations reproduces `rank(J) = 2117`, `rank([J | b]) = 2118`, `nullity(J) = 2256 - 2117 = 139`, and `dim(gauge) = 139`, with every infinitesimal `GL_4(F_2)^3` and per-term rescaling generator lying inside `ker(J)`.

---

### 3.3 `4x4x4` Rank-48 `GF(2) -> Z/4Z` Liftability Survey (Reported-Only Empirical Summary)

> **Archival Scope Notice:** The `403`-scheme `F_2` rank-48 survey summarized below is a **reported-only empirical summary**. Because the sampled rank-48 schemes, walk generator, seeds, per-point XOR witnesses, and positive-control input files are **not bundled in this archive**, these numerical counts cannot be independently replayed from this repository and do not carry the finite-witness verification tier of the 51 tensor certificates, the 491-row mod-4 XOR witness, and the three cyclic pair-trace histograms.

**Reported Empirical Observations:**
- Across **403 distinct `F_2` rank-48 schemes** generated from AlphaTensor's `4x4x4:47` seed across three flip-graph walk families (`51` split/flip schemes, `200` plus/flip schemes, and `152` longer flip walks with rank-49 excursions), **`0 / 403`** lifted to `Z/4Z`: `rank([J | b]) = rank(J) + 1` in all 403 cases.
- Across the 403 sampled schemes, `rank(J)` lay in `[2141, 2159]`, with **`104 / 403`** attaining the observed maximum **`2159`** and gauge tangent space dimension `141` throughout.
- Positive control: binary Strassen-squared (`4x4x4:49 mod 2`) has `rank(J) = rank([J | b]) = 2101` and lifts to `Z/4Z` and `Z/8Z`.

**Prior Art and Mandatory Scope Qualifications:**
1. **Prior art:** Stapleton (`drakestapleton/omega-fmm`, December 6, 2026) previously reported `0 / 332` distinct rank-48 `F_2` lifts with the same observed maximum Jacobian rank `2159`.
2. **Not independently replayable here:** No sampled schemes, generator script, seeds, per-point witnesses, or control files ship in this archive.
3. **Positive-control equivalence:** Two named integral rank-49 schemes were tested as positive controls; both reduce modulo 2 to the exact same binary Strassen-squared tensor (`2101 / 2101`), so they constitute **one distinct binary positive control**.
4. **Observed maximum vs universal bound:** At points with `141` independent gauge directions, the general rank upper bound is `2304 - 141 = 2163`. The observed maximum `rank(J) = 2159` is strictly an empirical maximum across sampled schemes, NOT a proved universal rank bound and NOT an impossibility proof across the rank-48 `F_2` component.

---

## 4. Independent Verification Protocol & Technical Scope

1. **C++20 Exact Brent Verifier (`verification/verify_tensors.cpp`):**
   - **Requirements:** C++20 compiler with `__int128` support (compiles cleanly with `clang++ -std=c++20 -O3 -Wall -Wextra`, zero warnings, zero external C++ libraries) plus the POSIX `gzip` executable on `PATH` for `.json.gz` inputs (invoked via `fork()`/`execvp("gzip", {"gzip", "-dc", path})` without shell expansion). Supports `--threads N` (including `--threads 1` for deterministic serial execution; defaults to `std::thread::hardware_concurrency()`).
   - **Exactness and overflow guard scope:** Strictly rejects floating-point literals; parses signed 64-bit integer/rational tokens; validates explicit 16-bit index limits (`R, m*n, n*p, m*p <= 65535`); clears per-factor denominators via exact LCM; enforces pre-multiplication `__int128` overflow guards on scaled numerators, term products, and worst-case accumulation sums bounded by `LIM = 10^35 << INT128_MAX (~1.7 * 10^38)`.
   - **Exhaustive verification results across all 51 archived certificates:**
     - `certificates/global_49/` (49 schemes): **`49 / 49` PASS**, **`497,444,863`** exact Brent equations, **`0`** mismatches, **`0`** empty terms.
     - `certificates/ternary_2/` (2 schemes): **`2 / 2` PASS**, **`2,219,400`** exact Brent equations, **`0`** mismatches, **`0`** empty terms.
     - Combined total: **`51 / 51` PASS**, **`499,664,263`** exact Brent equations, **`0`** mismatches.
     - Hostile negative controls (`--negtest`): **`7 / 7` REJECTED** (1-entry `+1` perturbation -> `24` mismatches; sign flip -> `48` mismatches; `2/3` denominator tweak -> `8` mismatches; dropped rank-1 term -> `35` mismatches; wrong ring label `ZT` on `Z[1/2]` -> ring mismatch; permuted `W` columns -> `28` mismatches; wrong convention `direct <-> trace` -> `952` mismatches).
2. **Pure-Python Obstruction & Histogram Verifier (`verification/verify_obstructions.py`):**
   - **Requirements:** **Python 3.10+** (PEP 604 `X | None` union-type annotations), zero third-party packages (stdlib only, exact `int` and `fractions.Fraction`). Uses explicit exception guards (zero bare `assert` statements), so all checks remain enforced under `python3 -O`.
   - Independently downloads and SHA-256-verifies all four upstream reference schemes, confirms the `491`-equation mod-4 XOR certificate + `rank(J)=2117` / `rank([J|b])=2118` / `dim(gauge)=139`, checks denominator-histogram preservation under an explicit `GL_4(Q)^3 x (Q*)^{96}` transform, and reproduces the exact reduced-denominator histograms for `4x4x4:48 Z[1/2]` (`128/1,128`), `4x4x6:72 Q` (`384/2,556`), and `6x6x6:151 Q` (`288/216/72`).
3. **SHA-256 Integrity Manifest (`SHA256SUMS`):**
   Covers every tracked repository file and passes `shasum -a 256 -c SHA256SUMS` 100%, with all 52 files under `certificates/` byte-identical to `v1.0.1` (`DOI 10.5281/zenodo.25771784`).
