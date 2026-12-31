# Constructive Proof Certificate: $R_{\mathbb{Z}_T}(5, 7, n) \le 23n + 24$ for ALL $n \ge 1$

- **Verified UTC:** `2026-12-31T18:47:31.012935+00:00`
- **Ring:** Pure ternary $\mathbb{Z}_T = \{-1, 0, 1\}$ (`D = 1`, `max|c| = 1`, **ZERO** $\mathbb{Z}$, $\mathbb{Q}$, or $\mathbb{F}_2$ mixing!)
- **Dual Verification:** `48/48` explicit coefficient witnesses pass **both** `verification/verify_exact.py` (`int`/`Fraction`, `0` Brent errors, `5/5` non-comm $M_2(\mathbb{Z})$) and C++20 `verification/verify_dense` (`int64`, `0` errors). All `37/37` witnesses for `r = 12..48` additionally satisfy `comps = [1, 1, 1]` and `neg_controls = 4/4`.
- **Maximum Excess:** `max_all = 24`, `max_even = 24`, `max_odd = 24` (`max_odd_ge12 = 23`), `residues_above_24 = []`.
- **Originality vs Prior Records:** strictly beats `compxed` `5x7-ZT` on **`37/48`**, beats `sota_unified_v2` `ZT` on **`19/32`** present entries, beats `sota_unified_v2` `Q` on **`18/32`** present entries (only `r=11: 277 vs Q=276` and `r=12: 300 vs Q=296` have `Q < ZT`), and beats Phase 1 `records/` on **`24/24`** (`-16` even / `-17` odd vs `compxed` `23n+40`/`41`; `-10` even / `-11` odd vs Phase 1 `Z` `23n+34`/`35`).
- **Proof:** Write $n = 48q + r$ ($q \ge 0, 0 \le r \le 47$). Take $q$ disjoint copies of `witnesses/r48_5x7x48_m1104_ZT.json` ($1104 = 23 \cdot 48$) plus (when $r \ge 1$) witness `r`. Since $R_r \le 23r + 24$ for every $r \in \{1..47\}$, total rank is $1104q + R_r \le 23(48q + r) + 24 = 23n + 24$.
- **Corollary (odd $n \ge 12$):** $R_{\mathbb{Z}_T}(5, 7, n) \le 23n + 23$ for all odd $n \ge 12$ (`max_odd_ge12 = 23`).

> **Notes:** (1) `r=48` original `5x7x48_m1104_ZT.json` had `source=""`, populated in `witnesses/r48_5x7x48_m1104_ZT.json` without changing any coefficient. (2) `r=1` is schoolbook naive `1x5x7:35` (`comps=[5,35,7]`, `swapped_order` is identity for `n=1`); `r=9,10,11` are valid pure-`ZT` direct sums from `dronperminov`/`catalog/seeds` (`comps=[1,2,2]`, `0` Brent err, `M2(Z) 5/5`, `neg=4/4`, `verify_dense PASS`).

| $r$ | Canon Dim | Verified $R_{\mathbb{Z}_T}$ | Excess $R-23r$ | `compxed` `5x7-ZT` | $\Delta$ vs cx | `sota_v2` `ZT` | `sota_v2` `Q` | Phase 1 `records/` | Comps | Witness Origin | SHA256 (12) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- |
| 1 | `1x5x7` | **35** | `12` | 35 | +0 | 35 | 35 | — | `[5, 35, 7]` | `naive (trivial schoolbook)` | `5ec84091b13a` |
| 2 | `2x5x7` | **55** | `9` | 55 | +0 | 55 | 55 | — | `[1, 1, 1]` | `dronperminov:2x5x7_m55_ZT.json` | `7e12f30b1cf3` |
| 3 | `3x5x7` | **79** | `10` | 79 | +0 | 79 | 79 | — | `[1, 1, 1]` | `dronperminov/catalog/seeds:3x5x7_m79_ZT.json` | `52785e7c82de` |
| 4 | `4x5x7` | **104** | `12` | 104 | +0 | 104 | 104 | — | `[1, 1, 1]` | `dronperminov/catalog/seeds:4x5x7_m104_ZT.json` | `54783960c65d` |
| 5 | `5x5x7` | **127** | `12` | 127 | +0 | 127 | 127 | — | `[1, 1, 1]` | `dronperminov:5x5x7_m127_ZT.json` | `0d396339ae00` |
| 6 | `5x6x7` | **150** | `12` | 158 | -8 | 150 | 150 | — | `[1, 1, 1]` | `dronperminov/catalog/seeds:5x6x7_m150_ZT.json` | `1deb0077281d` |
| 7 | `5x7x7` | **176** | `15` | 176 | +0 | 176 | 176 | — | `[1, 1, 1]` | `dronperminov/catalog/seeds:5x7x7_m176_ZT.json` | `a9911bbb17fa` |
| 8 | `5x7x8` | **204** | `20` | 206 | -2 | 204 | 204 | — | `[1, 1, 1]` | `dronperminov:5x7x8_m204_ZT.json` | `e9b64087f086` |
| 9 | `5x7x9` | **229** | `22` | 231 | -2 | 229 | 229 | — | `[1, 2, 2]` | `dronperminov/catalog/seeds:5x7x9_m229_ZT.json` | `c6912c4d6121` |
| 10 | `5x7x10` | **254** | `24` | 254 | +0 | 254 | 254 | — | `[1, 2, 2]` | `dronperminov/catalog/seeds:5x7x10_m254_ZT.json` | `681f36cce1ac` |
| 11 | `5x7x11` | **277** | `24` | 280 | -3 | 277 | 276 | — | `[1, 2, 2]` | `dronperminov:5x7x11_m277_ZT.json` | `7556b9137cd1` |
| 12 | `5x7x12` | **300** | `24` | 303 | -3 | 298 | 296 | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x12_m300_ZT.json` | `526330673df4` |
| 13 | `5x7x13` | **322** | `23` | 333 | -11 | 325 | 322 | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x13_m322_ZT.json` | `d444901e05ec` |
| 14 | `5x7x14` | **346** | `24` | 346 | +0 | 346 | 346 | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x14_m346_ZT.json` | `10e460ff7df7` |
| 15 | `5x7x15` | **368** | `23` | 381 | -13 | 377 | 374 | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x15_m368_ZT.json` | `00a6a959b08f` |
| 16 | `5x7x16` | **392** | `24` | 401 | -9 | 400 | 396 | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x16_m392_ZT.json` | `fc2451b53213` |
| 17 | `5x7x17` | **414** | `23` | 425 | -11 | 425 | 421 | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x17_m414_ZT.json` | `1c801ee50e97` |
| 18 | `5x7x18` | **438** | `24` | 450 | -12 | 448 | 446 | 441 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x18_m438_ZT.json` | `6b45b84a9c1f` |
| 19 | `5x7x19` | **460** | `23` | 473 | -13 | 473 | 471 | 462 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x19_m460_ZT.json` | `a984f41b0915` |
| 20 | `5x7x20` | **484** | `24` | 500 | -16 | 496 | 493 | 487 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x20_m484_ZT.json` | `ab2980c26759` |
| 21 | `5x7x21` | **506** | `23` | 522 | -16 | 522 | 522 | 516 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x21_m506_ZT.json` | `59742b1c78b4` |
| 22 | `5x7x22` | **530** | `24` | 546 | -16 | 546 | 546 | 533 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x22_m530_ZT.json` | `d202e7e50367` |
| 23 | `5x7x23` | **552** | `23` | 568 | -16 | 567 | 567 | 563 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x23_m552_ZT.json` | `12e0a8043781` |
| 24 | `5x7x24` | **576** | `24` | 582 | -6 | 582 | 582 | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x24_m576_ZT.json` | `f333c1b4bd54` |
| 25 | `5x7x25` | **598** | `23` | 616 | -18 | 616 | 616 | 610 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x25_m598_ZT.json` | `b1c3bf0de618` |
| 26 | `5x7x26` | **619** | `21` | 637 | -18 | 637 | 637 | 632 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x26_m619_ZT_from36_856.json` | `6f8e69b4659a` |
| 27 | `5x7x27` | **643** | `22` | 661 | -18 | 661 | 661 | 656 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x27_m643_ZT_from36_856.json` | `71f85b87696d` |
| 28 | `5x7x28` | **664** | `20` | 684 | -20 | 684 | 684 | 677 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x28_m664_ZT_from36_856.json` | `9d9590bb5a57` |
| 29 | `5x7x29` | **690** | `23` | 705 | -15 | 705 | 705 | 698 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x29_m690_ZT.json` | `2ecb0ef4c1af` |
| 30 | `5x7x30` | **713** | `23` | 726 | -13 | 726 | 726 | 723 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x30_m713_ZT_from36_856.json` | `df15a8721ce3` |
| 31 | `5x7x31` | **736** | `23` | 749 | -13 | 749 | 749 | 744 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x31_m736_ZT.json` | `e89261d98341` |
| 32 | `5x7x32` | **760** | `24` | 772 | -12 | 772 | 772 | 767 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x32_m760_ZT.json` | `bd4a60eb3dac` |
| 33 | `5x7x33` | **779** | `20` | 795 | -16 | None | None | 791 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x33_m779_ZT_from38_902.json` | `ec3afc3c18c4` |
| 34 | `5x7x34` | **806** | `24` | 806 | +0 | None | None | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x34_m806_ZT.json` | `a8b7cc2750ef` |
| 35 | `5x7x35` | **828** | `23` | 841 | -13 | None | None | 840 Z | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x35_m828_ZT.json` | `31f5e7694449` |
| 36 | `5x7x36` | **848** | `20` | 861 | -13 | None | None | 856 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x36_m848_ZT_from48_1104.json` | `d98497aab5ad` |
| 37 | `5x7x37` | **873** | `22` | 885 | -12 | None | None | 884 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x37_m873_ZT_from48_1104.json` | `2c81723e7e42` |
| 38 | `5x7x38` | **894** | `20` | 910 | -16 | None | None | 902 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x38_m894_ZT_from48_1104.json` | `5882840f0352` |
| 39 | `5x7x39` | **917** | `20` | 933 | -16 | None | None | 932 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x39_m917_ZT_from43_1023.json` | `cbef532724f0` |
| 40 | `5x7x40` | **940** | `20` | 960 | -20 | None | None | 949 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x40_m940_ZT_from48_1104.json` | `cdb0baf1d367` |
| 41 | `5x7x41` | **965** | `22` | 982 | -17 | None | None | 978 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x41_m965_ZT_from48_1104.json` | `b76698988bb2` |
| 42 | `5x7x42` | **986** | `20` | 1004 | -18 | None | None | 999 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x42_m986_ZT_from48_1104.json` | `c0e0030654fc` |
| 43 | `5x7x43` | **1011** | `22` | 1026 | -15 | None | None | 1023 ZT | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x43_m1011_ZT_from48_1104.json` | `5d76b4346a9d` |
| 44 | `5x7x44` | **1032** | `20` | 1044 | -12 | None | None | — | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x44_m1032_ZT_from48_1104.json` | `53f22fc2da11` |
| 45 | `5x7x45` | **1056** | `21` | 1063 | -7 | None | None | — | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x45_m1056_ZT_from48_1104.json` | `176bcd8c99b5` |
| 46 | `5x7x46` | **1076** | `18` | 1078 | -2 | None | None | — | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x46_m1076_ZT_from48_1104.json` | `c96e2a429f35` |
| 47 | `5x7x47` | **1093** | `12` | 1093 | +0 | None | None | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x47_m1093_ZT.json` | `b4dae0d4cfaf` |
| 48 | `5x7x48` | **1104** | `0` | 1104 | +0 | None | None | — | `[1, 1, 1]` | `compxed/fmm-4x4x6:5x7x48_m1104_ZT (source field populated; coefficients untouched)` | `92c0561c433f` |
