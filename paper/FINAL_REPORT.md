# Forty-Nine Exact Matrix Multiplication Tensor World Records, Two Pure-Ternary Records, and Cyclic Trace-Invariant and Mod-4 Obstruction Theorems

- **Author:** Wayde Lyle (Independent, Isle of Man)
- **Date (UTC):** 2026-12-29
- **Companion Repository:** [`waydelyle/fmm-ternary-records`](https://github.com/waydelyle/fmm-ternary-records) (0 format overlap with all 49 global world records)
- **Manifest:** [`data/FINAL_PORTFOLIO.json`](../data/FINAL_PORTFOLIO.json)
- **Exact Verifiers:** [`verification/verify_tensors.cpp`](../verification/verify_tensors.cpp) (C++20 `__int128`), [`verification/verify_obstructions.py`](../verification/verify_obstructions.py) (pure Python 3 stdlib)

---

## Abstract

We present **49 exact, machine-verified worldwide all-field matrix multiplication tensor world records** across matrix dimensions up to `32` (9 classic formats with `max(m, n, p) <= 16` and 40 large formats with `17 <= max(m, n, p) <= 32`), saving **`-411`** exact scalar multiplications against the closed worldwide benchmark (**`-405`** strictly independent multiplications saved under leave-one-out mutual 32-cube closure across both characteristic-zero and `incl-F2` closures). Every global certificate is verified in zero-float exact 128-bit integer arithmetic across all **`497,444,863`** Brent equations with identically zero residuals and zero empty rank-1 terms. Of the 49 global records, **`69.4%`** lie in pure ternary, pure integer, or pure dyadic rings (**`2 ZT`, `7 Z`, `25 Z[1/2]`, `15 Q`**). Alongside the global portfolio, we publish **2 ring-specific pure-ternary (`ZT`) records** (`6x15x15:867 ZT` and `3x14x15:462 ZT`, `2,219,400` exact Brent equations; **`51` total certificates** and **`499,664,263` total exact Brent equations**).

On the obstruction side, we prove and verify two exact algebraic obstruction theorems explaining why standard denominator clearing and `GF(2) -> Z/4Z` lifting fail at `4x4x4` and related small formats:

1. **Cyclic Trace-Invariant Orbit Obstruction:** Pairwise cyclic traces `tr(T_r T_s)` are identically invariant under the full de Groote isotropy and rescaling group `GL(Qbar)^3 x (Qbar*)^R`. Any negative `p`-adic valuation `v_p(tr(T_r T_s)) < 0` unconditionally obstructs clearing denominators to `Z`, `Z_p`, or any ring of algebraic integers `O_K`. We verify exact obstructions on `4x4x4:48 Z[1/2]` (`128/1128` halves on axes 0 and 1), `4x4x6:72 Q` (`384/2556` halves on axes 0 and 1), and `6x6x6:151 Q` (`288` halves, `216` thirds, and `72` quarters on all three axes).
2. **AlphaTensor `4x4x4:47 (F_2)` Mod-4 Hensel Lift Obstruction Certificate:** An explicit `491`-equation `GF(2)` XOR Farkas witness ([`certificates/mod4_certificate.json`](../certificates/mod4_certificate.json)) summing to `(0, 0, 0)` on all `2,256` variables and `1` on the mod-4 Hensel RHS, paired with exact `GF(2)` linear algebra (`rank(J) = 2117`, `rank([J|b]) = 2118`, `dim(gauge) = 139 = nullity(J)` inside `ker(J)`).
3. **Qualified `4x4x4` Rank-48 `GF(2) -> Z/4Z` Liftability Survey:** An independently replicated deterministic clean-room survey of `403` distinct `F_2` rank-48 schemes finds `0/403` liftable to `Z/4Z` (`104/403` at observed maximum Jacobian rank `2159`, all `403` certified with explicit XOR obstructions), reported with full scope qualifications regarding archival provenance, positive-control equivalence, and sample-maximum vs universal-bound status.

---

## 1. Global World-Record Portfolio (49 Formats)

![World Records Overview](../figures/fig1_world_records_overview.png)

### 1.1 Portfolio Metrics

- **Global All-Field World Records:** `49` (`9` classic `<= 16`, `40` large `17..32`)
- **Total Multiplications Saved vs Closed Benchmark:** `-411` (identical against both `char-0` and `incl-F2` 32-cube closures)
- **Strictly Independent Multiplications Saved (LOO Mutual Closure):** `-405` (the sole mutual tightening among the 49 records is `8x10x29`, whose benchmark bound `1458` tightens to `1452` under leave-one-out closure using the remaining 48 records, leaving a strict `-6` independent gain at rank `1446`)
- **Coefficient Ring Split:**
  - Pure Ternary (`ZT`, entries in `{-1, 0, +1}`, valid over every commutative ring including `F_2`): **`2`** (`5x7x14:346`, `7x9x13:559`)
  - Pure Integer (`Z`, valid over every commutative ring): **`7`** (`14x28x32:6896`, `21x21x32:7416`, `10x14x26:2197`, `10x14x23:1976`, `10x14x17:1494`, `10x11x20:1380`, `4x12x31:980`)
  - Pure Dyadic (`Z[1/2]`, valid over every ring where `2` is invertible): **`25`**
  - Exact Rational (`Q`): **`15`**
  - Share in `ZT / Z / Z[1/2]`: **`34 / 49 = 69.4%`**
- **Total Exact Brent Equations Certified (Global 49):** **`497,444,863`** (`0` mismatches, `0` empty rank-1 terms)

### 1.2 All 9 Classic (`max dim <= 16`) Global World Records

| Format | New Rank | Ring | Closed Benchmark (`char-0` / `incl-F2`) | LOO Mutual | Saving | Omega (`prev -> new`) | Brent Equations | Certificate |
|---|---:|---|---:|---:|---:|---|---:|---|
| **`9x13x13`** | **972** | `Z[1/2]` | 977 / 977 | 977 | **-5** | `2.81877 -> 2.81667` | 2,313,441 | [`9x13x13_m972_Z12.json.gz`](../certificates/global_49/9x13x13_m972_Z12.json.gz) |
| **`5x13x15`** | **667** | `Z[1/2]` | 671 / 671 | 671 | **-4** | `2.83712 -> 2.83452` | 950,625 | [`5x13x15_m667_Z12.json.gz`](../certificates/global_49/5x13x15_m667_Z12.json.gz) |
| **`5x7x14`** | **346** | `ZT` | 349 / 349 | 349 | **-3 (-5 ZT)** | `2.83566 -> 2.83148` | 240,100 | [`5x7x14_m346_ZT.json.gz`](../certificates/global_49/5x7x14_m346_ZT.json.gz) |
| **`8x11x14`** | **796** | `Z[1/2]` | 798 / 798 | 798 | **-2** | `2.81692 -> 2.81586` | 1,517,824 | [`8x11x14_m796_Z12.json.gz`](../certificates/global_49/8x11x14_m796_Z12.json.gz) |
| **`7x12x16`** | **870** | `Q` | 872 / 872 | 872 | **-2** | `2.81983 -> 2.81887` | 1,806,336 | [`7x12x16_m870_Q.json.gz`](../certificates/global_49/7x12x16_m870_Q.json.gz) |
| **`4x11x13`** | **395** | `Z[1/2]` | 396 / 396 | 396 | **-1** | `2.82625 -> 2.82505` | 327,184 | [`4x11x13_m395_Z12.json.gz`](../certificates/global_49/4x11x13_m395_Z12.json.gz) |
| **`7x9x13`** | **559** | `ZT` | 560 / 560 | 560 | **-1** | `2.82999 -> 2.82919` | 670,761 | [`7x9x13_m559_ZT.json.gz`](../certificates/global_49/7x9x13_m559_ZT.json.gz) |
| **`9x11x13`** | **830** | `Z[1/2]` | 831 / 831 | 831 | **-1** | `2.81672 -> 2.81621` | 1,656,369 | [`9x11x13_m830_Z12.json.gz`](../certificates/global_49/9x11x13_m830_Z12.json.gz) |
| **`5x16x16`** | **863** | `Q` | 864 / 864 | 864 | **-1** | `2.83519 -> 2.83471` | 1,638,400 | [`5x16x16_m863_Q.json.gz`](../certificates/global_49/5x16x16_m863_Q.json.gz) |

Structural highlight: `5x7x14:346 ZT` saves `-3` multiplications below the all-field benchmark (`349 -> 346`) and `-5` below the pure-ternary benchmark (`351 -> 346`). Its contraction-adjacency graph is a single connected component on all three axes (`346 / 346 / 346`), proving that it cannot be obtained as a termwise direct-sum axis split even after compatible characteristic-zero basis changes.

### 1.3 All 40 Large (`17 <= max dim <= 32`) Global World Records

| # | Format | New Rank | Ring | Closed Bench | LOO Mutual | Saving (Bench / LOO) | Omega (`prev -> new`) | Brent Equations | Certificate |
|---:|---|---:|---|---:|---:|---:|---|---:|---|
| 1 | **`14x28x32`** | **6896** | `Z` | 6928 | 6928 | **-32 / -32** | `2.81127 -> 2.80980` | 157,351,936 | [`14x28x32_m6896_Z.json.gz`](../certificates/global_49/14x28x32_m6896_Z.json.gz) |
| 2 | **`10x14x26`** | **2197** | `Z` | 2226 | 2226 | **-29 / -29** | `2.82008 -> 2.81528` | 13,249,600 | [`10x14x26_m2197_Z.json.gz`](../certificates/global_49/10x14x26_m2197_Z.json.gz) |
| 3 | **`21x21x32`** | **7416** | `Z` | 7440 | 7440 | **-24 / -24** | `2.79901 -> 2.79799` | 199,148,544 | [`21x21x32_m7416_Z.json.gz`](../certificates/global_49/21x21x32_m7416_Z.json.gz) |
| 4 | **`8x10x26`** | **1294** | `Q` | 1312 | 1312 | **-18 / -18** | `2.81906 -> 2.81363` | 4,326,400 | [`8x10x26_m1294_Q.json.gz`](../certificates/global_49/8x10x26_m1294_Q.json.gz) |
| 5 | **`7x13x27`** | **1550** | `Q` | 1566 | 1566 | **-16 / -16** | `2.82691 -> 2.82296` | 6,036,849 | [`7x13x27_m1550_Q.json.gz`](../certificates/global_49/7x13x27_m1550_Q.json.gz) |
| 6 | **`5x20x32`** | **2052** | `Q` | 2068 | 2068 | **-16 / -16** | `2.83772 -> 2.83484` | 10,240,000 | [`5x20x32_m2052_Q.json.gz`](../certificates/global_49/5x20x32_m2052_Q.json.gz) |
| 7 | **`5x14x27`** | **1243** | `Q` | 1258 | 1258 | **-15 / -15** | `2.83813 -> 2.83337` | 3,572,100 | [`5x14x27_m1243_Q.json.gz`](../certificates/global_49/5x14x27_m1243_Q.json.gz) |
| 8 | **`5x21x24`** | **1609** | `Q` | 1624 | 1624 | **-15 / -15** | `2.83170 -> 2.82815` | 6,350,400 | [`5x21x24_m1609_Q.json.gz`](../certificates/global_49/5x21x24_m1609_Q.json.gz) |
| 9 | **`7x9x21`** | **847** | `Q` | 859 | 859 | **-12 / -12** | `2.81974 -> 2.81387` | 1,750,329 | [`7x9x21_m847_Q.json.gz`](../certificates/global_49/7x9x21_m847_Q.json.gz) |
| 10 | **`8x10x27`** | **1332** | `Q` | 1344 | 1344 | **-12 / -12** | `2.81461 -> 2.81111` | 4,665,600 | [`8x10x27_m1332_Q.json.gz`](../certificates/global_49/8x10x27_m1332_Q.json.gz) |
| 11 | **`5x15x30`** | **1438** | `Z[1/2]` | 1450 | 1450 | **-12 / -12** | `2.82923 -> 2.82600` | 5,062,500 | [`5x15x30_m1438_Z12.json.gz`](../certificates/global_49/5x15x30_m1438_Z12.json.gz) |
| 12 | **`8x10x29`** | **1446** | `Q` | 1458 | 1452 | **-12 / -6** | `2.81858 -> 2.81698` | 5,382,400 | [`8x10x29_m1446_Q.json.gz`](../certificates/global_49/8x10x29_m1446_Q.json.gz) |
| 13 | **`10x14x23`** | **1976** | `Z` | 1988 | 1988 | **-12 / -12** | `2.82088 -> 2.81863` | 10,368,400 | [`10x14x23_m1976_Z.json.gz`](../certificates/global_49/10x14x23_m1976_Z.json.gz) |
| 14 | **`5x14x20`** | **932** | `Z[1/2]` | 942 | 942 | **-10 / -10** | `2.83591 -> 2.83150` | 1,960,000 | [`5x14x20_m932_Z12.json.gz`](../certificates/global_49/5x14x20_m932_Z12.json.gz) |
| 15 | **`4x12x31`** | **980** | `Z` | 990 | 990 | **-10 / -10** | `2.83266 -> 2.82849` | 2,214,144 | [`4x12x31_m980_Z.json.gz`](../certificates/global_49/4x12x31_m980_Z.json.gz) |
| 16 | **`10x11x20`** | **1380** | `Z` | 1390 | 1390 | **-10 / -10** | `2.82102 -> 2.81821` | 4,840,000 | [`10x11x20_m1380_Z.json.gz`](../certificates/global_49/10x11x20_m1380_Z.json.gz) |
| 17 | **`5x15x29`** | **1407** | `Z[1/2]` | 1417 | 1417 | **-10 / -10** | `2.83273 -> 2.82996` | 4,730,625 | [`5x15x29_m1407_Z12.json.gz`](../certificates/global_49/5x15x29_m1407_Z12.json.gz) |
| 18 | **`8x10x30`** | **1488** | `Q` | 1498 | 1498 | **-10 / -10** | `2.81833 -> 2.81574` | 5,760,000 | [`8x10x30_m1488_Q.json.gz`](../certificates/global_49/8x10x30_m1488_Q.json.gz) |
| 19 | **`6x9x23`** | **772** | `Z[1/2]` | 780 | 780 | **-8 / -8** | `2.80412 -> 2.79978` | 1,542,564 | [`6x9x23_m772_Z12.json.gz`](../certificates/global_49/6x9x23_m772_Z12.json.gz) |
| 20 | **`7x9x23`** | **931** | `Z[1/2]` | 939 | 939 | **-8 / -8** | `2.82120 -> 2.81767` | 2,099,601 | [`7x9x23_m931_Z12.json.gz`](../certificates/global_49/7x9x23_m931_Z12.json.gz) |
| 21 | **`7x13x17`** | **1014** | `Z[1/2]` | 1022 | 1022 | **-8 / -8** | `2.83066 -> 2.82745` | 2,393,209 | [`7x13x17_m1014_Z12.json.gz`](../certificates/global_49/7x13x17_m1014_Z12.json.gz) |
| 22 | **`5x13x27`** | **1165** | `Q` | 1173 | 1173 | **-8 / -8** | `2.83820 -> 2.83545` | 3,080,025 | [`5x13x27_m1165_Q.json.gz`](../certificates/global_49/5x13x27_m1165_Q.json.gz) |
| 23 | **`10x14x17`** | **1494** | `Z` | 1502 | 1502 | **-8 / -8** | `2.82239 -> 2.82033` | 5,664,400 | [`10x14x17_m1494_Z.json.gz`](../certificates/global_49/10x14x17_m1494_Z.json.gz) |
| 24 | **`5x9x23`** | **690** | `Z[1/2]` | 697 | 697 | **-7 / -7** | `2.82914 -> 2.82478` | 1,071,225 | [`5x9x23_m690_Z12.json.gz`](../certificates/global_49/5x9x23_m690_Z12.json.gz) |
| 25 | **`7x13x18`** | **1057** | `Z[1/2]` | 1064 | 1064 | **-7 / -7** | `2.82512 -> 2.82245` | 2,683,044 | [`7x13x18_m1057_Z12.json.gz`](../certificates/global_49/7x13x18_m1057_Z12.json.gz) |
| 26 | **`5x9x21`** | **633** | `Z[1/2]` | 639 | 639 | **-6 / -6** | `2.82867 -> 2.82454` | 893,025 | [`5x9x21_m633_Z12.json.gz`](../certificates/global_49/5x9x21_m633_Z12.json.gz) |
| 27 | **`8x14x17`** | **1200** | `Z[1/2]` | 1206 | 1206 | **-6 / -6** | `2.81859 -> 2.81661` | 3,625,216 | [`8x14x17_m1200_Z12.json.gz`](../certificates/global_49/8x14x17_m1200_Z12.json.gz) |
| 28 | **`5x9x22`** | **662** | `Z[1/2]` | 667 | 667 | **-5 / -5** | `2.82824 -> 2.82497` | 980,100 | [`5x9x22_m662_Z12.json.gz`](../certificates/global_49/5x9x22_m662_Z12.json.gz) |
| 29 | **`7x11x17`** | **861** | `Z[1/2]` | 866 | 866 | **-5 / -5** | `2.82731 -> 2.82489` | 1,713,481 | [`7x11x17_m861_Z12.json.gz`](../certificates/global_49/7x11x17_m861_Z12.json.gz) |
| 30 | **`4x12x17`** | **546** | `Z[1/2]` | 550 | 550 | **-4 / -4** | `2.82348 -> 2.82021` | 665,856 | [`4x12x17_m546_Z12.json.gz`](../certificates/global_49/4x12x17_m546_Z12.json.gz) |
| 31 | **`4x12x18`** | **576** | `Z[1/2]` | 580 | 580 | **-4 / -4** | `2.82317 -> 2.82010` | 746,496 | [`4x12x18_m576_Z12.json.gz`](../certificates/global_49/4x12x18_m576_Z12.json.gz) |
| 32 | **`5x11x17`** | **636** | `Z[1/2]` | 640 | 640 | **-4 / -4** | `2.83375 -> 2.83100` | 874,225 | [`5x11x17_m636_Z12.json.gz`](../certificates/global_49/5x11x17_m636_Z12.json.gz) |
| 33 | **`6x8x21`** | **655** | `Z[1/2]` | 659 | 659 | **-4 / -4** | `2.81564 -> 2.81300` | 1,016,064 | [`6x8x21_m655_Z12.json.gz`](../certificates/global_49/6x8x21_m655_Z12.json.gz) |
| 34 | **`5x13x17`** | **750** | `Z[1/2]` | 754 | 754 | **-4 / -4** | `2.83637 -> 2.83410` | 1,221,025 | [`5x13x17_m750_Z12.json.gz`](../certificates/global_49/5x13x17_m750_Z12.json.gz) |
| 35 | **`7x9x20`** | **812** | `Q` | 816 | 816 | **-4 / -4** | `2.81743 -> 2.81536` | 1,587,600 | [`7x9x20_m812_Q.json.gz`](../certificates/global_49/7x9x20_m812_Q.json.gz) |
| 36 | **`7x9x22`** | **890** | `Q` | 894 | 894 | **-4 / -4** | `2.81817 -> 2.81631` | 1,920,996 | [`7x9x22_m890_Q.json.gz`](../certificates/global_49/7x9x22_m890_Q.json.gz) |
| 37 | **`6x11x22`** | **912** | `Z[1/2]` | 916 | 916 | **-4 / -4** | `2.81018 -> 2.80837` | 2,108,304 | [`6x11x22_m912_Z12.json.gz`](../certificates/global_49/6x11x22_m912_Z12.json.gz) |
| 38 | **`6x8x17`** | **536** | `Q` | 539 | 539 | **-3 / -3** | `2.81444 -> 2.81194` | 665,856 | [`6x8x17_m536_Q.json.gz`](../certificates/global_49/6x8x17_m536_Q.json.gz) |
| 39 | **`5x10x17`** | **581** | `Z[1/2]` | 584 | 584 | **-3 / -3** | `2.83307 -> 2.83078` | 722,500 | [`5x10x17_m581_Z12.json.gz`](../certificates/global_49/5x10x17_m581_Z12.json.gz) |
| 40 | **`7x12x17`** | **930** | `Z[1/2]` | 932 | 932 | **-2 / -2** | `2.82378 -> 2.82289` | 2,039,184 | [`7x12x17_m930_Z12.json.gz`](../certificates/global_49/7x12x17_m930_Z12.json.gz) |

### 1.4 Synthesis Methods

Three complementary exact construction families produced the 49 global records:

1. **Lane-Independent Oblique Shared-Factor Block Synthesis (46 global WRs: 8 classic, 38 large; `-352` saved / `-346` LOO):**
   Instead of expanding a large Kronecker product and projecting dense slices afterward (whose cost grows cubically with tensor size), this construction projects the outer block tensor along independent lane hyperplanes `(u_k, v_k)` *before* instantiating optimal inner child schemes, then merges 2-term and 3-term collinear shared factors across lanes while preserving exact rational, dyadic, integer, or ternary coefficients.
2. **Shared-U Pair Pure-Integer Block Synthesis (2 large `Z` WRs: `14x28x32:6896 Z` and `21x21x32:7416 Z`; `-56` saved; `356,500,480` Brent equations):**
   Starting from the `7x7x16:496 ZT` parent scheme (which decomposes into `448` singleton `U`-factors and `24` disjoint pairs sharing `U` up to sign), each singleton is lifted by an inner `2x4x2` (cost `14`) or `3x3x2` (cost `15`) block, while each shared-`U` pair merges its two right operands and invokes a `2x4x4` (cost `26`, saving `2` per pair) or `3x3x4` (cost `29`, saving `1` per pair) block, yielding `448*14 + 24*26 = 6896` (`-32` vs `6928`) and `448*15 + 24*29 = 7416` (`-24` vs `15*496 = 7440`), both with pure integer entries of maximum absolute value `2` and connected contraction graphs on all three axes (`6896/6896/6896` and `7416/7416/7416`).
3. **Depth-2 Oblique Hyperplane Projection (1 classic `ZT` WR: `5x7x14:346 ZT`; `-3` all-field / `-5 ZT`):**
   Obtained from a `6x7x15:420 ZT` parent via depth-2 oblique hyperplane projection followed by exact 3-mode rank reduction while maintaining strictly ternary coefficients `{-1, 0, +1}`.

---

## 2. Two Ring-Specific Pure-Ternary (`ZT`) Records

In addition to the 49 global all-field world records, we certify two non-excluded pure-ternary (`ZT`) improvements (kept strictly separate from the 49 global headline count):

| Format | Rank | Ring | Prior `Z`/`ZT` Closed | Global All-Field | Gain (`ZT`) | Brent Equations | Structure | Certificate |
|---|---:|---|---:|---:|---:|---:|---|---|
| **`6x15x15`** | **867** | `ZT` | 868 (`Z`/`ZT`) | 855 (`Q`) | **-1** | 1,822,500 | Shared-factor synthesis from flipped `3x5x5:58 ZT` (3 shared `V`-pairs) | [`6x15x15_m867_ZT.json`](../certificates/ternary_2/6x15x15_m867_ZT.json) |
| **`3x14x15`** | **462** | `ZT` | 468 (`ZT`) | 462 (`Z`) | **-6** (ties global) | 396,900 | Pure-ternary `231 + 231` direct split; matches global rank `462` in `ZT` | [`3x14x15_m462_ZT.json`](../certificates/ternary_2/3x14x15_m462_ZT.json) |

Combined with the 49 global records, the repository certifies **`51` exact tensor schemes** across **`499,664,263` exact Brent equations** (`0` mismatches).

---

## 3. Benchmark Closure & Transparent Exclusion of `4x17x32:1412 Q`

### 3.1 Full 32-Cube Closure & Extended Worldwide Sweep

Every candidate was tested against full fixed-point 32-cube closure (monotone restriction, 1-axis splitting, and Kronecker products with overshoot clamping and independent axis sorting) as well as leave-one-out (LOO) mutual closure across both `char-0` and conservative `incl-F2` tables. The live worldwide benchmark snapshot (`2026-12-29`) aggregates:

1. `fmm.univ-lille.fr` (`5,426` table rows; `5,599` dimension strings)
2. `dronperminov/FastMatrixMultiplication` (commit `0213dac7`, `680` format rows)
3. `compxed/fmm-4x4x6` (commit `b2cdf446`, `703` CSV rows)
4. `heht24-cyber/fmm-oblique-records` (commit `8822c8e8`, `58` rows)
5. `perminov-serendipitous-17-32` (`971` rows)
6. `solven-eu/matmulcatalog` (commit `3fdc31a8`, all 31 shards `d02..d32.json` totaling `20,922` non-commutative entries, strictly excluding commutative schemes)
7. `gsidebottom/mat_mul` (commit `a39a5b6c`)
8. `waydelyle/fmm-ternary-records` (companion repository, `0` format overlap with all 49 global WRs)

To guard against catalog ingestion lag, we performed an **extended worldwide sweep** beyond the primary catalog shards, inspecting `solven-eu/matmulcatalog/references/catalogs/upstream-repo-ranks.json` (20 indexed upstream repositories), `references/catalogs/upstream-refusals.json`, `drakestapleton/omega-fmm`, `riorio3/fmm-records-2026`, `ZortexHQ`, and `docs/cited-bounds.json`.

### 3.2 Excluded Candidates

1. **`4x17x32:1412 Q` (EXCLUDED):**
   Although our candidate `4x17x32:1412 Q` passed exact Brent verification (`4,734,976` equations, `0` errors) and beat the `d32.json` closed bound (`1422`), the extended upstream sweep against `upstream-repo-ranks.json` and `upstream-refusals.json` flagged an earlier `4x17x32` rank-`1398` scheme in `avivorly/matmul-explicit-schemes` (`r13/4x17x32-r1398.json`, commit `0c26c5c0`, pushed `2026-12-12`). That scheme had been omitted from `solven-eu/matmulcatalog`'s `d32.json` due to `upstream-refusals.json` metadata (`reason: "gate: exact=false, spot-check=true"`, `date: "2026-12-22"`). Direct exact rational verification confirmed `avivorly/matmul-explicit-schemes`'s rank-`1398 Q` tensor is 100% exact. Consequently, `4x17x32:1412 Q` is strictly excluded from `certificates/` and `data/FINAL_PORTFOLIO.json`.
2. **`3x8x18:318 Q` (EXCLUDED):**
   Excluded after a live upstream push in `compxed/fmm-4x4x6` (commit `29d1a23c`, `2026-12-29T22:04:56Z`) published an exact rank-`312 Z[1/2]` scheme.

All remaining **49 global records** survive every live primary, extended, and LOO mutual closure check with zero ties and zero dominations.

---

## 4. Exact Algebraic Obstruction Theorems

![Portfolio Ring Profile and Exact Algebraic Obstructions](../figures/fig2_obstructions_and_synthesis.png)

### 4.1 Theorem 1: Cyclic Trace-Invariant Orbit Obstruction

**Setup.** Represent an exact rank-`R` bilinear scheme for `<m, n, p>` in trace convention as `R` triples of matrices `(U_r, V_r, W_r)` of shapes `m x n`, `n x p`, and `p x m` over `Qbar`, satisfying
`tr(A B C) = sum_{r=1}^R tr(U_r^T A) tr(V_r^T B) tr(W_r^T C)`.
(Any direct-convention scheme `(U_r, V_r, W_r^{dir})` converts to trace convention via `W_r = (W_r^{dir})^T`.)

For each cyclic axis, define the square endomorphisms:
- Axis 0 (`m x m`): `T_r^{(0)} = U_r V_r W_r`
- Axis 1 (`n x n`): `T_r^{(1)} = V_r W_r U_r`
- Axis 2 (`p x p`): `T_r^{(2)} = W_r U_r V_r`

The de Groote isotropy and term-rescaling group `G = GL_m(Qbar) x GL_n(Qbar) x GL_p(Qbar) x (Qbar*)^R` acts on schemes by:
`(U_r, V_r, W_r) |-> (a_r P U_r Q^{-1}, b_r Q V_r R^{-1}, c_r R W_r P^{-1})`
where `(P, Q, R) in GL_m(Qbar) x GL_n(Qbar) x GL_p(Qbar)` and `a_r b_r c_r = 1` for every `r = 1, ..., R`.

**Theorem 1.** *For every axis `k in {0, 1, 2}` and every pair of indices `(r, s)`, the cyclic trace `tr(T_r^{(k)} T_s^{(k)})` is identically invariant under `G = GL_m(Qbar) x GL_n(Qbar) x GL_p(Qbar) x (Qbar*)^R`. In particular, if there exists a prime `p` (or place `v` of a number field `K`) and a pair `(r, s)` with negative `p`-adic valuation `v_p(tr(T_r^{(k)} T_s^{(k)})) < 0`, then the `G`-orbit of the scheme contains NO scheme with coefficients in `Z`, `Z_p`, or any ring of algebraic integers `O_K`.*

**Proof.** Under the action of `(P, Q, R; a, b, c) in G`, on axis 0 we have
`T'_r = (a_r P U_r Q^{-1})(b_r Q V_r R^{-1})(c_r R W_r P^{-1}) = (a_r b_r c_r) P (U_r V_r W_r) P^{-1} = P T_r^{(0)} P^{-1}`.
Therefore, for any pair `(r, s)`,
`tr(T'_r T'_s) = tr(P T_r^{(0)} P^{-1} P T_s^{(0)} P^{-1}) = tr(P T_r^{(0)} T_s^{(0)} P^{-1}) = tr(T_r^{(0)} T_s^{(0)})`
by cyclicity of trace. The identical conjugation argument holds on axes 1 (conjugation by `Q`) and 2 (conjugation by `R`).

Now suppose some representative `(U'_r, V'_r, W'_r)` in the `G`-orbit has all entries in a ring of algebraic integers `O_K` (or in `Z_p`, or in `Z`). Since `O_K` (resp. `Z_p`, `Z`) is closed under addition and multiplication, all matrix entries of `T'_r`, `T'_r T'_s`, and the scalar `tr(T'_r T'_s)` belong to `O_K` (resp. `Z_p`, `Z`). For any rational number `q = tr(T_r^{(k)} T_s^{(k)}) in Q`, `q in O_K` if and only if `q in Z` (since `Z` is integrally closed in `Q`), and `q in Z_p` if and only if `v_p(q) >= 0`. Hence `v_p(tr(T_r^{(k)} T_s^{(k)})) < 0` unconditionally excludes the entire `G`-orbit from `Z_p` and from every ring of algebraic integers `O_K`. Q.E.D.

**Machine-Verified Obstruction Instances (`verification/verify_obstructions.py`):**

| Reference Scheme | Format & Rank | Unordered Pairs `R(R-1)/2` | Non-Integral `tr(T_r T_s)` Counts | Obstructed Primes |
|---|---:|---:|---|---|
| Lille / AlphaEvolve (`4x4x4_tensor.mpl.bz2`) | `4x4x4`, `R=48` (`Z[1/2]`) | 1,128 | Axes 0 & 1: **`128`** halves (`denom = 2`); Axis 2: `0` | **`p = 2`** |
| `compxed/fmm-4x4x6` (`4x4x6_m72_Q.json`) | `4x4x6`, `R=72` (`Q`) | 2,556 | Axes 0 & 1: **`384`** halves (`denom = 2`); Axis 2: `0` | **`p = 2`** |
| `compxed/fmm-4x4x6` (`6x6x6_m151_Q.json`) | `6x6x6`, `R=151` (`Q`) | 11,325 | All 3 axes: **`288`** halves (`2`), **`216`** thirds (`3`), **`72`** quarters (`4`) | **`p = 2` and `p = 3`** |

In particular, no basis change or rescaling in `GL_4(Qbar)^3 x (Qbar*)^48` can clear denominators of the Lille `4x4x4:48 Z[1/2]` scheme to `Z`, `Z_2`, or any `O_K`.

---

### 4.2 Theorem 2: AlphaTensor `4x4x4:47 (F_2)` Mod-4 Hensel Lift Obstruction

**Setup.** Let `(U, V, W)` be a binary (`{0, 1}`-valued) matrix multiplication scheme for `<4, 4, 4>` of rank `R = 47` in trace convention, satisfying `T_int[a, b, c] = sum_{r=1}^{47} U[r, a] V[r, b] W[r, c] == T_MM[a, b, c] (mod 2)` for all `a, b, c in {0, ..., 15}`.

Any lift of `(U, V, W)` from `F_2` to `Z/4Z` has the unique form
`U' = U + 2 dU (mod 4)`, `V' = V + 2 dV (mod 4)`, `W' = W + 2 dW (mod 4)`
with `dU, dV, dW in F_2^{47 x 16}` (`3 * 47 * 16 = 2,256` binary variables). Expanding `U'[r, a] V'[r, b] W'[r, c] mod 4` kills all terms divisible by `4`, leaving:
`T_int[a, b, c] + 2 sum_{r=1}^{47} (dU[r,a] V[r,b] W[r,c] + U[r,a] dV[r,b] W[r,c] + U[r,a] V[r,b] dW[r,c]) == T_MM[a, b, c] (mod 4)`.
Dividing the even integer difference `T_int - T_MM` by `2` yields an exact linear system over `GF(2)`:
`J x = b (mod 2)`,
where `J in F_2^{4096 x 2256}` is the binary Jacobian and `b[256a + 16b + c] = ((T_int[a,b,c] - T_MM[a,b,c]) / 2) mod 2`.

**Theorem 2.** *AlphaTensor's `4x4x4` rank-47 `F_2` scheme (`factorizations_f2.npz`, member `4,4,4.npy`, SHA-256 `dbb26eb19bc009a311bb69d9b10b5f33c2dd0e1f40e7e92301c9a47b2a602fd0`) admits no Hensel lift to `Z/4Z` (and therefore no lift to `Z_2` or `Z`).*

**Proof (Explicit Farkas Certificate).** The file [`certificates/mod4_certificate.json`](../certificates/mod4_certificate.json) lists `491` distinct equation indices `S subset {0, ..., 4095}`. Direct XOR summation over `S` verifies:
- `sum_{idx in S} J[idx, :] == 0` identically across all `2,256` binary variables (`0` nonzeros on `dU`, `0` on `dV`, `0` on `dW`), and
- `sum_{idx in S} b[idx] == 1 (mod 2)`.

Hence `0 = 1 (mod 2)` would follow from any solution `x in F_2^{2256}`, so no mod-4 lift exists. Independent `GF(2)` Gaussian elimination over all `4,096` equations confirms:
- `rank(J) = 2117`
- `rank([J | b]) = 2118`
- `nullity(J) = 2256 - 2117 = 139`
- `dim(gauge) = 139`, with every infinitesimal `GL_4(F_2)^3` and per-term rescaling generator lying inside `ker(J)` (`ker(J)` is exhausted by gauge directions, so the scheme is infinitesimally rigid modulo gauge over `F_2`). Q.E.D.

---

### 4.3 `4x4x4` Rank-48 `GF(2) -> Z/4Z` Liftability Survey (Explicit Scope & Qualifications)

To test whether `4x4x4` rank-48 schemes over `F_2` admit mod-4 lifts, an independent deterministic clean-room survey generated **403 distinct `F_2` rank-48 schemes** starting from AlphaTensor's `4x4x4:47` seed across three flip-graph walk families (`51` split/flip schemes, `200` plus/flip schemes, and `152` longer flip walks with excursions to rank 49), verified all `4,096` mod-2 Brent equations for each scheme, and solved the `4,096 x 2,304` binary mod-4 Hensel lifting system `J x = b (mod 2)`.

**Observed Results:**
- **`0 / 403`** sampled `F_2` rank-48 schemes lift to `Z/4Z`: `rank([J | b]) = rank(J) + 1` in all 403 cases, and every single one of the 403 schemes is certified by an explicit XOR Farkas obstruction witness.
- Across the 403 sampled schemes, `rank(J)` lies in `[2141, 2159]`, with **`104 / 403`** attaining the observed maximum **`2159`**. The gauge tangent space dimension is `141` throughout.
- Positive control: binary Strassen-squared (`4x4x4:49 mod 2`) has `rank(J) = rank([J | b]) = 2101` and lifts cleanly to `Z/4Z` and `Z/8Z`.

**Three Mandatory Scope Qualifications:**
1. **Replication transparency:** An earlier 403-scheme exploratory sample was not archived at the per-scheme input/witness level; therefore, all counts and witnesses reported here refer exclusively to the independently replicated deterministic clean-room `0 / 403` survey (`104 / 403` at rank `2159`, all `403` individually XOR-certified).
2. **Positive-control equivalence:** Two named integral rank-49 schemes were tested as positive controls; both reduce modulo 2 to the exact same binary Strassen-squared tensor (`2101 / 2101`), so they constitute **one distinct binary positive control**.
3. **Observed maximum vs universal bound:** At points with `141` independent gauge directions, the general rank upper bound is `2304 - 141 = 2163`. The observed maximum `rank(J) = 2159` is strictly an empirical maximum across the 403 sampled schemes, NOT a proved universal rank bound and NOT an impossibility proof across the entire connected component of rank-48 `F_2` schemes.

---

## 5. Independent Verification Protocol & Controls

1. **C++20 Exact Brent Verifier (`verification/verify_tensors.cpp`):**
   Compiles with zero warnings under `clang++ -std=c++20 -O3 -Wall -Wextra` and requires zero external libraries. Strictly rejects floating-point literals, clears per-factor denominators by exact LCM, proves `__int128` overflow safety (`worst_sum < 10^35 << 1.7 * 10^38`) before accumulation, and exhaustively checks every single one of the `(m*n)*(n*p)*(m*p)` Brent equations across all 51 certificates:
   - Global 49 certificates: **`49 / 49` PASS**, **`497,444,863`** exact Brent equations, **`0`** mismatches, **`0`** empty terms.
   - Ring-specific `ZT` 2 certificates: **`2 / 2` PASS**, **`2,219,400`** exact Brent equations, **`0`** mismatches, **`0`** empty terms.
   - Hostile negative controls (`--negtest`): **`7 / 7` REJECTED** (1-entry `+1` perturbation -> `24` mismatches; sign flip -> `48` mismatches; `2/3` denominator tweak -> `8` mismatches; dropped rank-1 term -> `35` mismatches; wrong ring label `ZT` on `Z[1/2]` -> ring mismatch; permuted `W` columns -> `28` mismatches; wrong convention `direct <-> trace` -> `952` mismatches).
2. **Pure-Python Obstruction Verifier (`verification/verify_obstructions.py`):**
   Zero third-party dependencies. Independently downloads and SHA-256-verifies all four upstream reference schemes, confirms the `491`-equation mod-4 XOR certificate + `rank(J)=2117` / `rank([J|b])=2118` / `dim(gauge)=139`, confirms exact `GL_4(Q)^3 x (Q*)^48` gauge invariance of cyclic traces, and reproduces the exact denominator histograms for `4x4x4:48 Z[1/2]` (`128/1128`), `4x4x6:72 Q` (`384/2556`), and `6x6x6:151 Q` (`288/216/72`).
3. **SHA-256 Integrity Manifest (`SHA256SUMS`):**
   Covers every tracked repository file and passes `shasum -a 256 -c SHA256SUMS` 100%.
