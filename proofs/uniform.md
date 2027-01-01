# A uniform ternary bound for 5 × 7 × n

For every positive integer n, multiplying a 5 × 7 matrix by a 7 × n matrix takes at most **23n + 20 scalar products** with coefficients in {−1, 0, 1}.

## Proof

Write n = 48q + r with q = floor((n − 1)/48) and 1 ≤ r ≤ 48.
Split the right matrix into q blocks of 48 columns and a final block of r columns. Multiply each by the same left matrix and concatenate the outputs.
The 48-column scheme costs 1,104 = 23 × 48 products. Each final block costs at most 23r + 20 by the table below.
The total is therefore at most 1,104q + 23r + 20 = 23n + 20. The construction preserves the coefficient set and the order of multiplication.

For widths below 7, the files store dimensions in increasing order. Cyclic permutation and transposition of the matrix multiplication tensor give the requested shape with the same coefficients and count. These are permutations of the three index sets in the scalar coefficient identity, so the resulting bilinear scheme still multiplies left inputs by right inputs in order.

## Exact certificates

Each product count links to a coefficient file. The last column gives products minus 23r. Run `python3 verify.py` from the repository root to check the identities, table and bound.

| Width r | Products | Excess |
|---:|---:|---:|
| 1 | [35](../proofs/mod48_zt20_22/witnesses/r01_1x5x7_m35_ZT.json) | 12 |
| 2 | [55](../proofs/mod48_zt20_22/witnesses/r02_2x5x7_m55_ZT.json) | 9 |
| 3 | [79](../proofs/mod48_zt20_22/witnesses/r03_3x5x7_m79_ZT.json) | 10 |
| 4 | [104](../proofs/mod48_zt20_22/witnesses/r04_4x5x7_m104_ZT.json) | 12 |
| 5 | [127](../proofs/mod48_zt20_22/witnesses/r05_5x5x7_m127_ZT.json) | 12 |
| 6 | [150](../proofs/mod48_zt20_22/witnesses/r06_5x6x7_m150_ZT.json) | 12 |
| 7 | [176](../proofs/mod48_zt20_22/witnesses/r07_5x7x7_m176_ZT.json) | 15 |
| 8 | [204](../proofs/mod48_zt20_22/witnesses/r08_5x7x8_m204_ZT.json) | 20 |
| 9 | [227](../proofs/mod48_zt20_22/witnesses/r09_5x7x9_m227_ZT.json) | 20 |
| 10 | [250](../proofs/mod48_zt20_22/witnesses/r10_5x7x10_m250_ZT.json) | 20 |
| 11 | [273](../schemes/5x7x11_m273_ZT.json) | 20 |
| 12 | [296](../proofs/mod48_zt20_22/witnesses/r12_5x7x12_m296_ZT.json) | 20 |
| 13 | [318](../proofs/mod48_zt20_22/witnesses/r13_5x7x13_m318_ZT.json) | 19 |
| 14 | [342](../proofs/mod48_zt20_22/witnesses/r14_5x7x14_m342_ZT.json) | 20 |
| 15 | [364](../proofs/mod48_zt20_22/witnesses/r15_5x7x15_m364_ZT.json) | 19 |
| 16 | [383](../schemes/5x7x16_m383_ZT.json) | 15 |
| 17 | [410](../proofs/mod48_zt20_22/witnesses/r17_5x7x17_m410_ZT.json) | 19 |
| 18 | [428](../schemes/5x7x18_m428_ZT.json) | 14 |
| 19 | [456](../proofs/mod48_zt20_22/witnesses/r19_5x7x19_m456_ZT.json) | 19 |
| 20 | [474](../schemes/5x7x20_m474_ZT.json) | 14 |
| 21 | [502](../proofs/mod48_zt20_22/witnesses/r21_5x7x21_m502_ZT.json) | 19 |
| 22 | [522](../schemes/5x7x22_m522_ZT.json) | 16 |
| 23 | [544](../schemes/5x7x23_m544_ZT.json) | 15 |
| 24 | [568](../schemes/5x7x24_m568_ZT.json) | 16 |
| 25 | [595](../proofs/mod48_zt20_22/witnesses/r25_5x7x25_m595_ZT.json) | 20 |
| 26 | [614](../schemes/5x7x26_m614_ZT.json) | 16 |
| 27 | [641](../schemes/5x7x27_m641_ZT.json) | 20 |
| 28 | [660](../schemes/5x7x28_m660_ZT.json) | 16 |
| 29 | [687](../schemes/5x7x29_m687_ZT.json) | 20 |
| 30 | [709](../proofs/mod48_zt20_22/witnesses/r30_5x7x30_m709_ZT.json) | 19 |
| 31 | [733](../schemes/5x7x31_m733_ZT.json) | 20 |
| 32 | [753](../schemes/5x7x32_m753_ZT.json) | 17 |
| 33 | [779](../proofs/mod48_zt20_22/witnesses/r33_5x7x33_m779_ZT.json) | 20 |
| 34 | [798](../schemes/5x7x34_m798_ZT.json) | 16 |
| 35 | [825](../schemes/5x7x35_m825_ZT.json) | 20 |
| 36 | [844](../schemes/5x7x36_m844_ZT.json) | 16 |
| 37 | [871](../schemes/5x7x37_m871_ZT.json) | 20 |
| 38 | [892](../schemes/5x7x38_m892_ZT.json) | 18 |
| 39 | [917](../proofs/mod48_zt20_22/witnesses/r39_5x7x39_m917_ZT.json) | 20 |
| 40 | [937](../schemes/5x7x40_m937_ZT.json) | 17 |
| 41 | [963](../schemes/5x7x41_m963_ZT.json) | 20 |
| 42 | [984](../schemes/5x7x42_m984_ZT.json) | 18 |
| 43 | [1008](../schemes/5x7x43_m1008_ZT.json) | 19 |
| 44 | [1029](../schemes/5x7x44_m1029_ZT.json) | 17 |
| 45 | [1055](../schemes/5x7x45_m1055_ZT.json) | 20 |
| 46 | [1076](../proofs/mod48_zt20_22/witnesses/r46_5x7x46_m1076_ZT.json) | 18 |
| 47 | [1093](../proofs/mod48_zt20_22/witnesses/r47_5x7x47_m1093_ZT.json) | 12 |
| 48 | [1104](../proofs/mod48_zt20_22/witnesses/r48_5x7x48_m1104_ZT.json) | 0 |

The table combines [the original certificates](mod48_zt20_22/PROOF_TABLE_MOD48_ZT20_22.md) with [later improvements](../HISTORY.md). Small blocks include schemes from [Perminov](https://github.com/dronperminov/FastMatrixMultiplication). The 48-column block comes from [Paprzycki](https://github.com/compxed/fmm-4x4x6). The uniform bound concerns product counts only.
