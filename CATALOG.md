# Phase 1 catalogue

The 31 December 2026 audit surveyed 135 formats. It chose one scheme per
format with a retained comparison, including restricted-class improvements.
This yields 102 entries. The repository also preserves 15 earlier or alternative
files. Two of those historical formats have no retained comparison.

The **class** column describes the file. **Compared in** specifies the baseline.
ZT restricts coefficients to 0 and ±1, Z allows integers, and Q allows rationals.
The 50 Q comparisons include integer schemes. The remaining 52 compare only
within Z or ZT here. For instance, the 836-product ZT scheme for 4 × 12 × 26
improves a ZT baseline of 840, while a general integer scheme uses 829.

The reference column records the external upper bound in the local audit
snapshot. The survey included [Perminov](https://github.com/dronperminov/FastMatrixMultiplication),
[Sedoglavic](https://github.com/sedoglavic/fmm_digest),
[Serafin](https://github.com/lserafin/fmm-17-32), Paprzycki and matmulcatalog.
The audit screened for ties, prior results and selected block constructions.
It cannot exclude every possible construction. The verifier checks identities
only. The origin column reports search ancestry where available. Formats can
share an ancestor and need not represent independent discoveries.

## Sources and modifications

- **Paprzycki** — Bartosz Paprzycki (2026), [Exact matrix multiplication schemes](https://github.com/compxed/fmm-4x4x6/tree/b737de4bb372f74c121c99edc162b3a1073f8aa5).
  See the [notice](https://github.com/compxed/fmm-4x4x6/blob/main/NOTICE.md) and [source credits](https://github.com/compxed/fmm-4x4x6/blob/main/SOURCES.md).
- **Orly** — Aviv Orly (2026), [matmul-explicit-schemes](https://github.com/avivorly/matmul-explicit-schemes),
  via [matmulcatalog](https://github.com/solven-eu/matmulcatalog) (Benoit Chatain Lacelle and contributors).
  See [source 99](https://github.com/solven-eu/matmulcatalog/blob/6224ab33791f4f4a/REFERENCES.md#99-orly-2026-explicit-schemes),
  the [catalogue notice](https://github.com/solven-eu/matmulcatalog/blob/6224ab33791f4f4a/NOTICE)
  and the [catalogue paper](https://arxiv.org/abs/2606.13408).
- The above original coefficient data are credited under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  Third-party inputs retain their own terms. The search adapted blocks by
  restricting dimensions, eliminating dependent terms and applying local
  bilinear transformations. Aligned subspace and interpolation entries use
  the indicated smaller building blocks. A parent label alone does not establish
  a complete derivation. The 6 × 6 × 13 seed lacks a recorded rank.

## Selected schemes

| Coefficients | Class | Compared in | Reference | Products | Saved | Recorded origin |
|---|---|---|---:|---:|---:|---|
| [3x5x23](schemes/3x5x23_m257_ZT.json) | ZT | ZT | 259 | 257 | 2 | Paprzycki 3x5x24 / 264 |
| [3x9x21](schemes/3x9x21_m413_ZT.json) | ZT | Q | 415 | 413 | 2 | Paprzycki 3x9x21 / 414 |
| [3x10x22](schemes/3x10x22_m478_ZT.json) | ZT | Q | 480 | 478 | 2 | Paprzycki 3x10x23 / 492 |
| [3x11x21](schemes/3x11x21_m509_ZT.json) | ZT | ZT | 510 | 509 | 1 | Paprzycki 3x11x24 / 552 |
| [3x11x22](schemes/3x11x22_m524_ZT.json) | ZT | ZT | 536 | 524 | 12 | Paprzycki 3x11x24 / 552 |
| [3x12x23](schemes/3x12x23_m603_Z.json) | Z | Z | 607 | 603 | 4 | Paprzycki 3x12x25 / 636 |
| [3x12x24](schemes/3x12x24_m620_Z.json) | Z | Q | 622 | 620 | 2 | Paprzycki 3x12x25 / 636 |
| [3x13x25](schemes/3x13x25_m709_ZT.json) | ZT | ZT | 710 | 709 | 1 | Paprzycki 3x13x26 / 726 |
| [3x14x30](schemes/3x14x30_m894_Z.json) | Z | Q | 896 | 894 | 2 | Paprzycki 3x14x31 / 912 |
| [4x6x25](schemes/4x6x25_m431_ZT.json) | ZT | Q | 433 | 431 | 2 | Paprzycki 4x6x25 / 433 |
| [4x6x26](schemes/4x6x26_m446_Z.json) | Z | Q | 449 | 446 | 3 | Paprzycki 4x6x29 / 505 |
| [4x6x28](schemes/4x6x28_m476_ZT.json) | ZT | Q | 477 | 476 | 1 | Paprzycki 4x6x29 / 486 |
| [4x7x17](schemes/4x7x17_m343_ZT.json) | ZT | Q | 344 | 343 | 1 | Paprzycki 4x7x18 / 360 |
| [4x7x24](schemes/4x7x24_m479_ZT.json) | ZT | Q | 483 | 479 | 4 | Paprzycki 4x7x26 / 521 |
| [4x7x25](schemes/4x7x25_m495_Z.json) | Z | Q | 504 | 495 | 9 | Paprzycki 4x7x31 / 598 |
| [4x7x26](schemes/4x7x26_m515_Z.json) | Z | Q | 521 | 515 | 6 | Paprzycki 4x7x31 / 598 |
| [4x7x27](schemes/4x7x27_m533_Z.json) | Z | Q | 540 | 533 | 7 | Paprzycki 4x7x31 / 598 |
| [4x7x28](schemes/4x7x28_m556_Z.json) | Z | Q | 558 | 556 | 2 | Paprzycki 4x7x31 / 598 |
| [4x11x19](schemes/4x11x19_m574_Z.json) | Z | Z | 575 | 574 | 1 | Orly 4x11x20 / 593 |
| [4x12x25](schemes/4x12x25_m805_ZT.json) | ZT | ZT | 811 | 805 | 6 | Orly 4x12x27 / 865 |
| [4x12x26](schemes/4x12x26_m836_ZT.json) | ZT | ZT | 840 | 836 | 4 | Orly 4x12x27 / 865 |
| [4x16x25](schemes/4x16x25_m1049_Z.json) | Z | Z | 1055 | 1049 | 6 | Orly 4x16x26 / 1074 |
| [4x17x24](schemes/4x17x24_m1057_Z.json) | Z | Q | 1066 | 1057 | 9 | Orly 4x18x24 / 1096 |
| [4x17x28](schemes/4x17x28_m1237_Z.json) | Z | Q | 1240 | 1237 | 3 | Orly 4x18x28 / 1280 |
| [4x18x23](schemes/4x18x23_m1071_Z.json) | Z | Z | 1074 | 1071 | 3 | Orly 4x18x24 / 1096 |
| [4x19x22](schemes/4x19x22_m1083_Z.json) | Z | Z | 1091 | 1083 | 8 | Orly 4x19x24 / 1148 |
| [4x19x23](schemes/4x19x23_m1116_Z.json) | Z | Q | 1120 | 1116 | 4 | Orly 4x19x24 / 1148 |
| [4x21x25](schemes/4x21x25_m1340_Z.json) | Z | Z | 1351 | 1340 | 11 | Orly 4x22x25 / 1400 |
| [5x6x12](schemes/5x6x12_m256_ZT.json) | ZT | ZT | 258 | 256 | 2 | Paprzycki 5x6x12 / 258 |
| [5x7x18](schemes/5x7x18_m441_Z.json) | Z | Q | 446 | 441 | 5 | Paprzycki 5x7x24 / 582 |
| [5x7x19](schemes/5x7x19_m462_Z.json) | Z | Q | 471 | 462 | 9 | Paprzycki 5x7x24 / 582 |
| [5x7x20](schemes/5x7x20_m487_Z.json) | Z | Q | 493 | 487 | 6 | Paprzycki 5x7x24 / 582 |
| [5x7x21](schemes/5x7x21_m516_Z.json) | Z | Q | 522 | 516 | 6 | Paprzycki 5x7x24 / 582 |
| [5x7x22](schemes/5x7x22_m533_Z.json) | Z | Q | 546 | 533 | 13 | Paprzycki 5x7x30 / 726 |
| [5x7x23](schemes/5x7x23_m563_Z.json) | Z | Q | 567 | 563 | 4 | Paprzycki 5x7x30 / 726 |
| [5x7x25](schemes/5x7x25_m610_Z.json) | Z | Q | 616 | 610 | 6 | Paprzycki 5x7x30 / 726 |
| [5x7x26](schemes/5x7x26_m632_Z.json) | Z | Q | 637 | 632 | 5 | Paprzycki 5x7x30 / 726 |
| [5x7x27](schemes/5x7x27_m656_Z.json) | Z | Q | 661 | 656 | 5 | Paprzycki 5x7x30 / 726 |
| [5x7x28](schemes/5x7x28_m677_Z.json) | Z | Q | 684 | 677 | 7 | Paprzycki 5x7x30 / 726 |
| [5x7x29](schemes/5x7x29_m698_Z.json) | Z | Q | 705 | 698 | 7 | Paprzycki 5x7x34 / 806 |
| [5x7x30](schemes/5x7x30_m723_Z.json) | Z | Q | 726 | 723 | 3 | Paprzycki 5x7x34 / 806 |
| [5x7x31](schemes/5x7x31_m744_Z.json) | Z | Q | 749 | 744 | 5 | Paprzycki 5x7x31 / 747 |
| [5x7x32](schemes/5x7x32_m767_Z.json) | Z | Q | 772 | 767 | 5 | Paprzycki 5x7x32 / 772 |
| [5x7x33](schemes/5x7x33_m791_Z.json) | Z | Q | 795 | 791 | 4 | Paprzycki 5x7x33 / 795 |
| [5x7x35](schemes/5x7x35_m840_Z.json) | Z | Q | 841 | 840 | 1 | Paprzycki 5x7x40 / 960 |
| [5x7x36](schemes/5x7x36_m856_Z.json) | Z | Q | 861 | 856 | 5 | Paprzycki 5x7x40 / 960 |
| [5x7x37](schemes/5x7x37_m884_Z.json) | Z | Q | 885 | 884 | 1 | Paprzycki 5x7x40 / 960 |
| [5x7x38](schemes/5x7x38_m902_Z.json) | Z | Q | 910 | 902 | 8 | Paprzycki 5x7x40 / 960 |
| [5x7x39](schemes/5x7x39_m932_Z.json) | Z | Q | 933 | 932 | 1 | Paprzycki 5x7x41 / 979 |
| [5x7x40](schemes/5x7x40_m949_Z.json) | Z | Q | 960 | 949 | 11 | Paprzycki 5x7x41 / 979 |
| [5x7x41](schemes/5x7x41_m978_Z.json) | Z | Q | 982 | 978 | 4 | Paprzycki 5x7x44 / 1054 |
| [5x7x42](schemes/5x7x42_m999_Z.json) | Z | Q | 1004 | 999 | 5 | Paprzycki 5x7x44 / 1054 |
| [5x7x43](schemes/5x7x43_m1023_ZT.json) | ZT | Q | 1026 | 1023 | 3 | Paprzycki 5x7x44 / 1054 |
| [5x8x27](schemes/5x8x27_m749_Z.json) | Z | Z | 754 | 749 | 5 | Paprzycki 5x8x32 / 872 |
| [5x8x28](schemes/5x8x28_m773_Z.json) | Z | Q | 774 | 773 | 1 | Paprzycki 5x8x32 / 872 |
| [5x8x31](schemes/5x8x31_m847_Z.json) | Z | Q | 852 | 847 | 5 | Paprzycki 5x8x36 / 936 |
| [5x9x21](schemes/5x9x21_m646_ZT.json) | ZT | ZT | 658 | 646 | 12 | Paprzycki 5x10x23 / 754 |
| [5x9x23](schemes/5x9x23_m715_ZT.json) | ZT | ZT | 725 | 715 | 10 | Paprzycki 5x10x23 / 754 |
| [5x10x21](schemes/5x10x21_m718_ZT.json) | ZT | ZT | 727 | 718 | 9 | Paprzycki 5x10x23 / 754 |
| [5x10x22](schemes/5x10x22_m736_ZT.json) | ZT | Q | 740 | 736 | 4 | Paprzycki 5x10x23 / 754 |
| [5x11x20](schemes/5x11x20_m764_Z.json) | Z | Z | 766 | 764 | 2 | Paprzycki 5x11x24 / 840 |
| [5x11x21](schemes/5x11x21_m786_ZT.json) | ZT | ZT | 804 | 786 | 18 | Paprzycki 5x11x24 / 840 |
| [5x12x23](schemes/5x12x23_m932_Z.json) | Z | Z | 934 | 932 | 2 | Parent 5x12x24 / 952 |
| [5x12x24](schemes/5x12x24_m954_ZT.json) | ZT | ZT | 960 | 954 | 6 | Paprzycki 5x12x25 / 972 |
| [5x15x31](schemes/5x15x31_m1531_Z.json) | Z | Z | 1542 | 1531 | 11 | Orly 5x15x32 / 1554 |
| [5x16x17](schemes/5x16x17_m925_Z.json) | Z | Z | 930 | 925 | 5 | Paprzycki 5x16x18 / 952 |
| [5x16x23](schemes/5x16x23_m1222_Z.json) | Z | Z | 1224 | 1222 | 2 | Orly 6x16x23 / 1335 |
| [5x19x21](schemes/5x19x21_m1343_Z.json) | Z | Z | 1344 | 1343 | 1 | Orly 5x20x21 / 1386 |
| [6x6x13](schemes/6x6x13_m318_ZT.json) | ZT | ZT | 319 | 318 | 1 | Catalogue seed 6x7x13 / ? |
| [6x13x26](schemes/6x13x26_m1305_ZT.json) | ZT | ZT | 1331 | 1305 | 26 | Paprzycki 6x13x28 / 1344 |
| [6x13x27](schemes/6x13x27_m1328_ZT.json) | ZT | ZT | 1344 | 1328 | 16 | Paprzycki 6x13x28 / 1344 |
| [6x14x23](schemes/6x14x23_m1229_Z.json) | Z | Z | 1254 | 1229 | 25 | Orly 6x16x23 / 1335 |
| [6x15x22](schemes/6x15x22_m1240_Z.json) | Z | Z | 1242 | 1240 | 2 | Orly 6x16x22 / 1280 |
| [6x15x23](schemes/6x15x23_m1289_Z.json) | Z | Z | 1319 | 1289 | 30 | Orly 6x16x23 / 1335 |
| [6x17x19](schemes/6x17x19_m1242_Z.json) | Z | Z | 1256 | 1242 | 14 | Orly 6x17x20 / 1294 |
| [6x19x21](schemes/6x19x21_m1522_Z.json) | Z | Z | 1542 | 1522 | 20 | Orly 6x19x22 / 1568 |
| [6x27x31](schemes/6x27x31_m3042_Z.json) | Z | Z | 3062 | 3042 | 20 | Paprzycki 6x28x31 / 3090 |
| [7x8x16](schemes/7x8x16_m597_ZT.json) | ZT | ZT | 598 | 597 | 1 | Paprzycki 7x8x17 / 616 |
| [7x11x23](schemes/7x11x23_m1175_Z.json) | Z | Z | 1191 | 1175 | 16 | Orly 8x11x24 / 1281 |
| [7x11x24](schemes/7x11x24_m1200_Z.json) | Z | Z | 1230 | 1200 | 30 | Orly 8x11x24 / 1281 |
| [7x11x29](schemes/7x11x29_m1467_Z.json) | Z | Z | 1479 | 1467 | 12 | Orly 7x11x30 / 1490 |
| [7x12x22](schemes/7x12x22_m1199_Z.json) | Z | Z | 1209 | 1199 | 10 | Orly 8x12x22 / 1280 |
| [7x12x23](schemes/7x12x23_m1251_Z.json) | Z | Z | 1267 | 1251 | 16 | Orly 8x12x23 / 1336 |
| [7x13x24](schemes/7x13x24_m1428_Z.json) | Z | Z | 1446 | 1428 | 18 | Orly 8x13x24 / 1527 |
| [7x13x31](schemes/7x13x31_m1819_ZT.json) | ZT | ZT | 1859 | 1819 | 40 | Paprzycki 7x14x31 / 1868 |
| [7x14x30](schemes/7x14x30_m1857_ZT.json) | ZT | ZT | 1868 | 1857 | 11 | Paprzycki 7x14x31 / 1868 |
| [7x15x30](schemes/7x15x30_m1980_ZT.json) | ZT | ZT | 1995 | 1980 | 15 | Paprzycki 7x15x31 / 1995 |
| [8x11x21](schemes/8x11x21_m1182_ZT.json) | ZT | ZT | 1206 | 1182 | 24 | Orly 8x11x22 / 1224 |
| [8x11x23](schemes/8x11x23_m1255_Z.json) | Z | Q | 1266 | 1255 | 11 | Orly 8x11x24 / 1281 |
| [8x13x23](schemes/8x13x23_m1501_Z.json) | Z | Z | 1516 | 1501 | 15 | Orly 8x13x24 / 1527 |
| [8x14x23](schemes/8x14x23_m1608_Z.json) | Z | Z | 1612 | 1608 | 4 | Paprzycki 8x14x24 / 1645 |
| [8x15x19](schemes/8x15x19_m1425_Z.json) | Z | Z | 1434 | 1425 | 9 | Orly 8x15x20 / 1464 |
| [11x11x22](schemes/11x11x22_m1653_ZT.json) | ZT | ZT | 1683 | 1653 | 30 | Paprzycki 11x11x24 / 1704 |
| [13x13x26](schemes/13x13x26_m2657_ZT.json) | ZT | ZT | 2691 | 2657 | 34 | Paprzycki 13x13x27 / 2691 |
| [13x14x28](schemes/13x14x28_m2999_Q.json) | Q | Q | 3001 | 2999 | 2 | Aligned subspace 4x4x4 / 48 |
| [14x23x23](schemes/14x23x23_m4303_Q.json) | Q | Q | 4304 | 4303 | 1 | Aligned subspace 4x4x4 / 48 |
| [15x27x28](schemes/15x27x28_m6389_ZT.json) | ZT | ZT | 6468 | 6389 | 79 | Paprzycki 15x28x28 / 6513 |
| [16x22x23](schemes/16x22x23_m4616_Q.json) | Q | Q | 4618 | 4616 | 2 | Interpolation 2x3x3 / 15 |
| [17x22x25](schemes/17x22x25_m5264_Q.json) | Q | Q | 5266 | 5264 | 2 | Aligned subspace 4x4x4 / 48 |
| [17x22x26](schemes/17x22x26_m5482_Q.json) | Q | Q | 5484 | 5482 | 2 | Aligned subspace 4x4x4 / 48 |
| [17x26x26](schemes/17x26x26_m6436_Q.json) | Q | Q | 6437 | 6436 | 1 | Aligned subspace 4x4x4 / 48 |
| [17x26x27](schemes/17x26x27_m6768_Z.json) | Z | Z | 6897 | 6768 | 129 | Paprzycki 17x27x27 / 6897 |

## v1.1 addition

| Coefficients | Class | Compared in | Previous best here | Products | Saved | Surveyed reference |
|---|---|---|---:|---:|---:|---:|
| [5x7x26](schemes/5x7x26_m618_ZT.json) | ZT | Z | 632 | 618 | 14 | 637 |

The [632-product integer scheme](schemes/5x7x26_m632_Z.json) from Phase 1 was the previous best for
5 × 7 × 26 in this repository. The 618-product scheme is ternary, so it improves that count in every
coefficient class, and it is the best count known to us for this format. It is also the r = 26 witness
of the [+20/+22 family certificate](proofs/mod48_zt20_22/PROOF_TABLE_MOD48_ZT20_22.md).

## v1.2 additions

| Scheme | Class | Previous best here | Products | Saved | Surveyed reference |
|---|---|---|---:|---:|---:|
| [5x7x27](schemes/5x7x27_m641_ZT.json) | ZT | 643 | 641 | 2 | 661 |
| [5x7x29](schemes/5x7x29_m687_ZT.json) | ZT | 688 | 687 | 1 | 705 |
| [5x7x31](schemes/5x7x31_m733_ZT.json) | ZT | 734 | 733 | 1 | 749 |
| [5x7x35](schemes/5x7x35_m825_ZT.json) | ZT | 827 | 825 | 2 | 841 |
| [5x7x37](schemes/5x7x37_m871_ZT.json) | ZT | 873 | 871 | 2 | 885 |
| [5x7x41](schemes/5x7x41_m964_ZT.json) | ZT | 965 | 964 | 1 | 982 |

The previous best values are the ternary witnesses of the
[+20/+22 family certificate](proofs/mod48_zt20_22/PROOF_TABLE_MOD48_ZT20_22.md).
All six new schemes improve both those witnesses and the surveyed catalogue values,
and are the best counts known to us for these formats. The Phase 1 rows above are kept as historical entries.
