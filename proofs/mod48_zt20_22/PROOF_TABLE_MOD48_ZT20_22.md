# Constructive Proof Certificate: $R_{\mathbb{Z}_T}(5, 7, n) \le 23n + 20$ (even) / $23n + 22$ (odd) for ALL $n \ge 1$

- **Verified UTC:** `2026-12-31T18:59:10.958162+00:00`
- **Ring:** Pure ternary $\mathbb{Z}_T = \{-1, 0, 1\}$ (`D = 1`, `max|c| = 1`, **ZERO** $\mathbb{Z}$, $\mathbb{Q}$, or $\mathbb{F}_2$ mixing!)
- **Dual Verification:** `48/48` explicit coefficient witnesses pass **both** `verification/verify_exact.py` and C++20 `verification/verify_dense` (`int64`, `0` err); all `40/40` for `r = 9..48` satisfy `comps = [1, 1, 1]` and `neg_controls = 4/4`.
- **Tightest Bottlenecks:** even `ex=20` at `[(8, 204), (10, 250), (12, 296), (14, 342), (16, 388), (18, 434), (22, 526), (24, 572), (26, 618), (28, 664), (32, 756), (34, 802), (36, 848), (38, 894), (40, 940), (42, 986), (44, 1032)]` | odd `ex=22` at `[(23, 551), (27, 643), (35, 827), (37, 873), (41, 965), (43, 1011)]`.
- **Originality:** strictly beats `compxed` `5x7-ZT` on **`40/48`**, `sota_unified_v2` `ZT` on **`24/32`**, `sota_unified_v2` `Q` on **`23/32`** (`Q < ZT` list: `[]`), and Phase 1 `records/` on **`24/24`** (`-20` even / `-19` odd vs `compxed 23n+40/41`; `-14` even / `-13` odd vs Phase 1 `Z 23n+34/35`).

| $r$ | Canon Dim | $R_{\mathbb{Z}_T}$ | `ex` | $\Delta$ vs `zt24` | `compxed` `5x7-ZT` | $\Delta$ vs cx | `sota_v2` `ZT` | `sota_v2` `Q` | Phase 1 | Comps | Origin | SHA256 (12) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- |
| 1 | `1x5x7` | **35** | `12` | +0 | 35 | +0 | 35 | 35 | — | `[5, 35, 7]` | `naive (trivial schoolbook)` | `5ec84091b13a` |
| 2 | `2x5x7` | **55** | `9` | +0 | 55 | +0 | 55 | 55 | — | `[1, 1, 1]` | `dronperminov:2x5x7_m55_ZT.json` | `7e12f30b1cf3` |
| 3 | `3x5x7` | **79** | `10` | +0 | 79 | +0 | 79 | 79 | — | `[1, 1, 1]` | `dronperminov/catalog/seeds:3x5x7_m79_ZT.json` | `52785e7c82de` |
| 4 | `4x5x7` | **104** | `12` | +0 | 104 | +0 | 104 | 104 | — | `[1, 1, 1]` | `dronperminov/catalog/seeds:4x5x7_m104_ZT.json` | `54783960c65d` |
| 5 | `5x5x7` | **127** | `12` | +0 | 127 | +0 | 127 | 127 | — | `[1, 1, 1]` | `dronperminov:5x5x7_m127_ZT.json` | `0d396339ae00` |
| 6 | `5x6x7` | **150** | `12` | +0 | 158 | -8 | 150 | 150 | — | `[1, 1, 1]` | `dronperminov/catalog/seeds:5x6x7_m150_ZT.json` | `1deb0077281d` |
| 7 | `5x7x7` | **176** | `15` | +0 | 176 | +0 | 176 | 176 | — | `[1, 1, 1]` | `dronperminov/catalog/seeds:5x7x7_m176_ZT.json` | `a9911bbb17fa` |
| 8 | `5x7x8` | **204** | `20` | +0 | 206 | -2 | 204 | 204 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x8_m204_ZT_zt20.json` | `387fe3bcc462` |
| 9 | `5x7x9` | **227** | `20` | -2 | 231 | -4 | 229 | 229 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x9_m227_ZT_zt20.json` | `b72612a239a2` |
| 10 | `5x7x10` | **250** | `20` | -4 | 254 | -4 | 254 | 254 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x10_m250_ZT_zt20.json` | `388b1bce0711` |
| 11 | `5x7x11` | **274** | `21` | -3 | 280 | -6 | 277 | 276 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x11_m274_ZT_zt20.json` | `8b4971105644` |
| 12 | `5x7x12` | **296** | `20` | -4 | 303 | -7 | 298 | 296 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x12_m296_ZT_zt20.json` | `c608ad579913` |
| 13 | `5x7x13` | **318** | `19` | -4 | 333 | -15 | 325 | 322 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x13_m318_ZT_zt20.json` | `0bdec0c9fa6b` |
| 14 | `5x7x14` | **342** | `20` | -4 | 346 | -4 | 346 | 346 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x14_m342_ZT_zt20.json` | `de3cb178f619` |
| 15 | `5x7x15` | **364** | `19` | -4 | 381 | -17 | 377 | 374 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x15_m364_ZT_zt20.json` | `0f3f8b4b2c67` |
| 16 | `5x7x16` | **388** | `20` | -4 | 401 | -13 | 400 | 396 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x16_m388_ZT_zt20.json` | `189c45e6c8ff` |
| 17 | `5x7x17` | **410** | `19` | -4 | 425 | -15 | 425 | 421 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x17_m410_ZT_zt20.json` | `de8160456b55` |
| 18 | `5x7x18` | **434** | `20` | -4 | 450 | -16 | 448 | 446 | 441 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x18_m434_ZT_zt20.json` | `92b701e61347` |
| 19 | `5x7x19` | **456** | `19` | -4 | 473 | -17 | 473 | 471 | 462 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x19_m456_ZT_zt20.json` | `27351c26f36e` |
| 20 | `5x7x20` | **478** | `18` | -6 | 500 | -22 | 496 | 493 | 487 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x20_m478_ZT_zt20.json` | `9d20f2d49fdc` |
| 21 | `5x7x21` | **502** | `19` | -4 | 522 | -20 | 522 | 522 | 516 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x21_m502_ZT_zt20.json` | `739b147d73c2` |
| 22 | `5x7x22` | **526** | `20` | -4 | 546 | -20 | 546 | 546 | 533 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x22_m526_ZT_zt20.json` | `bb73d8feeeba` |
| 23 | `5x7x23` | **551** | `22` | -1 | 568 | -17 | 567 | 567 | 563 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x23_m551_ZT_zt20.json` | `5709304dc377` |
| 24 | `5x7x24` | **572** | `20` | -4 | 582 | -10 | 582 | 582 | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x24_m572_ZT_zt20.json` | `be933ab11abb` |
| 25 | `5x7x25` | **595** | `20` | -3 | 616 | -21 | 616 | 616 | 610 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x25_m595_ZT_zt20.json` | `10670397c2f1` |
| 26 | `5x7x26` | **618** | `20` | -1 | 637 | -19 | 637 | 637 | 632 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x26_m618_ZT_zt20.json` | `cb547283f0e5` |
| 27 | `5x7x27` | **643** | `22` | +0 | 661 | -18 | 661 | 661 | 656 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x27_m643_ZT_from36_856.json` | `71f85b87696d` |
| 28 | `5x7x28` | **664** | `20` | +0 | 684 | -20 | 684 | 684 | 677 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x28_m664_ZT_from36_856.json` | `9d9590bb5a57` |
| 29 | `5x7x29` | **688** | `21` | -2 | 705 | -17 | 705 | 705 | 698 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x29_m688_ZT_zt20.json` | `d1a4145f486b` |
| 30 | `5x7x30` | **709** | `19` | -4 | 726 | -17 | 726 | 726 | 723 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x30_m709_ZT_zt20.json` | `3e4b1bba78aa` |
| 31 | `5x7x31` | **734** | `21` | -2 | 749 | -15 | 749 | 749 | 744 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x31_m734_ZT_zt20.json` | `3534c105fbf1` |
| 32 | `5x7x32` | **756** | `20` | -4 | 772 | -16 | 772 | 772 | 767 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x32_m756_ZT_zt20.json` | `97cb760bfada` |
| 33 | `5x7x33` | **779** | `20` | +0 | 795 | -16 | None | None | 791 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x33_m779_ZT_from38_902.json` | `ec3afc3c18c4` |
| 34 | `5x7x34` | **802** | `20` | -4 | 806 | -4 | None | None | — | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x34_m802_ZT_zt20.json` | `55b594dba927` |
| 35 | `5x7x35` | **827** | `22` | -1 | 841 | -14 | None | None | 840 Z | `[1, 1, 1]` | `phase2/zt20_cascade_out:5x7x35_m827_ZT_zt20.json` | `773bd836b8d0` |
| 36 | `5x7x36` | **848** | `20` | +0 | 861 | -13 | None | None | 856 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x36_m848_ZT_from48_1104.json` | `d98497aab5ad` |
| 37 | `5x7x37` | **873** | `22` | +0 | 885 | -12 | None | None | 884 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x37_m873_ZT_from48_1104.json` | `2c81723e7e42` |
| 38 | `5x7x38` | **894** | `20` | +0 | 910 | -16 | None | None | 902 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x38_m894_ZT_from48_1104.json` | `5882840f0352` |
| 39 | `5x7x39` | **917** | `20` | +0 | 933 | -16 | None | None | 932 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x39_m917_ZT_from43_1023.json` | `cbef532724f0` |
| 40 | `5x7x40` | **940** | `20` | +0 | 960 | -20 | None | None | 949 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x40_m940_ZT_from48_1104.json` | `cdb0baf1d367` |
| 41 | `5x7x41` | **965** | `22` | +0 | 982 | -17 | None | None | 978 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x41_m965_ZT_from48_1104.json` | `b76698988bb2` |
| 42 | `5x7x42` | **986** | `20` | +0 | 1004 | -18 | None | None | 999 Z | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x42_m986_ZT_from48_1104.json` | `c0e0030654fc` |
| 43 | `5x7x43` | **1011** | `22` | +0 | 1026 | -15 | None | None | 1023 ZT | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x43_m1011_ZT_from48_1104.json` | `5d76b4346a9d` |
| 44 | `5x7x44` | **1032** | `20` | +0 | 1044 | -12 | None | None | — | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x44_m1032_ZT_from48_1104.json` | `53f22fc2da11` |
| 45 | `5x7x45` | **1056** | `21` | +0 | 1063 | -7 | None | None | — | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x45_m1056_ZT_from48_1104.json` | `176bcd8c99b5` |
| 46 | `5x7x46` | **1076** | `18` | +0 | 1078 | -2 | None | None | — | `[1, 1, 1]` | `phase2/v1_mod48_out:5x7x46_m1076_ZT_from48_1104.json` | `c96e2a429f35` |
| 47 | `5x7x47` | **1093** | `12` | +0 | 1093 | +0 | None | None | — | `[1, 1, 1]` | `phase2/fold48_out:fold48_5x7x47_m1093_ZT.json` | `b4dae0d4cfaf` |
| 48 | `5x7x48` | **1104** | `0` | +0 | 1104 | +0 | None | None | — | `[1, 1, 1]` | `compxed/fmm-4x4x6:5x7x48_m1104_ZT (source field populated; coefficients untouched)` | `92c0561c433f` |
