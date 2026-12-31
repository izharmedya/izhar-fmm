# İzhar FMM

**AI-assisted search improved 102 matrix multiplication bounds in our December 2026 survey.**
50 improvements hold over the rationals and 52 apply within restricted coefficient classes.

[Browse the catalogue](CATALOG.md) · [Verify all 124 schemes](#verify-it-yourself) · [Cite this project](#cite)

[![Verify](https://github.com/izharmedya/izhar-fmm/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/izharmedya/izhar-fmm/actions/workflows/verify.yml)
[![Code license: MIT](https://img.shields.io/badge/code-MIT-333333)](LICENSE)
[![Data license: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-555555)](LICENSE-DATA)

For example, multiplying a 5 × 7 matrix by a 7 × 22 matrix takes **533 products**
with [this scheme](schemes/5x7x22_m533_Z.json), down from 546 in the survey.

<p align="center">
  <a href="assets/savings.png"><img src="assets/savings.png" width="610" alt="Products saved for 15 matrix formats. The largest savings are 13 over the rationals and 129 with integer coefficients."></a>
</p>

*Each group has its own scale. White bars compare rational bounds. Grey bars compare integer or ternary bounds. [View the vector chart](assets/savings.svg).*

## Highlights

| Format | Previous reference | New count | Saved | Class |
|---|---:|---:|---:|---|
| [5 × 7 × 22](schemes/5x7x22_m533_Z.json) | 546 | **533** | 13 | Z (compared in Q) |
| [5 × 7 × 40](schemes/5x7x40_m949_Z.json) | 960 | **949** | 11 | Z (compared in Q) |
| [8 × 11 × 23](schemes/8x11x23_m1255_Z.json) | 1,266 | **1,255** | 11 | Z (compared in Q) |
| [4 × 7 × 25](schemes/4x7x25_m495_Z.json) | 504 | **495** | 9 | Z (compared in Q) |
| [4 × 17 × 24](schemes/4x17x24_m1057_Z.json) | 1,066 | **1,057** | 9 | Z (compared in Q) |
| [5 × 7 × 19](schemes/5x7x19_m462_Z.json) | 471 | **462** | 9 | Z (compared in Q) |
| [17 × 26 × 27](schemes/17x26x27_m6768_Z.json) | 6,897 | **6,768** | 129 | Z (compared in Z) |
| [15 × 27 × 28](schemes/15x27x28_m6389_ZT.json) | 6,468 | **6,389** | 79 | ZT (compared in ZT) |

These examples come from the [catalogue](CATALOG.md). **Q** allows fractions, **Z** allows integers, and **ZT** uses only −1, 0 and 1. **Compared in Q** means the previous reference comes from methods that allow fractions. **Compared in Z** or **ZT** means the improvement applies only within that restricted class.

> The exact identities establish upper bounds. Novelty, discovery priority, optimality and runtime gains require separate evidence.

## What is this?

A matrix is a grid of numbers. Multiplying two matrices combines their rows and columns, and computers do it constantly for graphics, simulations and AI. Each format, such as 5 × 7 × 22, describes multiplying a 5 × 7 matrix by a 7 × 22 matrix. The files here are recipes that give the exact same product. Fewer multiplications can make large matrix products faster, particularly when a recipe is applied repeatedly to smaller blocks, although real-world speed also depends on additions and the implementation. The repository contains 124 such recipes for 104 formats; the [catalogue](CATALOG.md) selects 102 of them for comparison.

## How it was made

İzhar Medya directed the search. **Neon**, an AI agent running Gemini in Google Antigravity, started largely from published schemes and smaller building blocks, then searched for ways to remove redundant products or rewrite the coefficients. Several formats share a common starting point. The [catalogue credits](CATALOG.md#sources-and-modifications) Bartosz Paprzycki's catalogue and schemes, Aviv Orly's schemes via matmulcatalog, and the other public catalogues used for comparison.

Every scheme is an exact algebraic identity. [`verify.py`](verify.py) checks each one using only the Python standard library, so anyone can repeat the check offline.

## Verify it yourself

From a local checkout, run the following command with Python 3.10 or later.

```sh
python3 verify.py
```

The check compares every coefficient file against [SHA256SUMS](SHA256SUMS), validates dimensions, coefficient classes and denominators, and tests all 1,037,621,967 entries of the multiplication tensors. A successful run prints `Verified 124 schemes` followed by the residue check. The proof witnesses in [`proofs/`](proofs/) are not part of this run; see [Family bounds](#family-bounds--v11). GitHub Actions runs the same check on every push and pull request.

## Cite

```text
İzhar Medya (2026). İzhar FMM: exact bilinear schemes for rectangular matrix multiplication.
Version 1.2.0. https://github.com/izharmedya/izhar-fmm
```

See [CITATION.cff](CITATION.cff), and please also credit the original sources of any adapted scheme. Code is under the [MIT License](LICENSE). The schemes and catalogue are under [CC BY 4.0](LICENSE-DATA), with upstream attribution preserved.

---

## Technical details and version history

**124 exact bilinear schemes for 104 rectangular matrix formats.**
The [Phase 1 catalogue](CATALOG.md) lists 102 selected schemes with their
coefficients, comparison classes, reference counts and recorded origins.
[Run the verifier](#verify-it-yourself) to check every coefficient file offline.

## v1.2 · Odd-width 5 × 7 × n improvements

The second round adds six ternary schemes. All six improve the best values previously
published in this repository, including the witnesses in
[proofs/mod48_zt20_22](proofs/mod48_zt20_22/PROOF_TABLE_MOD48_ZT20_22.md).
After these changes, 43 of the 48 residue widths need at most 23n + 20 ternary products,
and 46 of 48 need at most 23n + 21. Only n = 23 (551) and n = 43 (1,011) remain at 23n + 22.
The same savings carry over to every larger width with the same residue modulo 48,
by appending copies of the 1,104-product 5 × 7 × 48 block. The uniform bounds from v1.1
remain valid: R_ZT(5, 7, n) ≤ 23n + 20 for even n and ≤ 23n + 22 for odd n.

| Coefficients | Class | Previous best here (v1.1) | Products | Saved | Surveyed catalogue (ZT) | Saved vs survey | Phase 1 integer scheme | Products relative to 23n |
|---|---|---:|---:|---:|---:|---:|---:|---|
| [5x7x27](schemes/5x7x27_m641_ZT.json) | ZT | [643](proofs/mod48_zt20_22/witnesses/r27_5x7x27_m643_ZT.json) | **641** | 2 | 661 | 20 | [656](schemes/5x7x27_m656_Z.json) | 23n + 20 |
| [5x7x29](schemes/5x7x29_m687_ZT.json) | ZT | [688](proofs/mod48_zt20_22/witnesses/r29_5x7x29_m688_ZT.json) | **687** | 1 | 705 | 18 | [698](schemes/5x7x29_m698_Z.json) | 23n + 20 |
| [5x7x31](schemes/5x7x31_m733_ZT.json) | ZT | [734](proofs/mod48_zt20_22/witnesses/r31_5x7x31_m734_ZT.json) | **733** | 1 | 749 | 16 | [744](schemes/5x7x31_m744_Z.json) | 23n + 20 |
| [5x7x35](schemes/5x7x35_m825_ZT.json) | ZT | [827](proofs/mod48_zt20_22/witnesses/r35_5x7x35_m827_ZT.json) | **825** | 2 | 841 | 16 | [840](schemes/5x7x35_m840_Z.json) | 23n + 20 |
| [5x7x37](schemes/5x7x37_m871_ZT.json) | ZT | [873](proofs/mod48_zt20_22/witnesses/r37_5x7x37_m873_ZT.json) | **871** | 2 | 885 | 14 | [884](schemes/5x7x37_m884_Z.json) | 23n + 20 |
| [5x7x41](schemes/5x7x41_m964_ZT.json) | ZT | [965](proofs/mod48_zt20_22/witnesses/r41_5x7x41_m965_ZT.json) | **964** | 1 | 982 | 18 | [978](schemes/5x7x41_m978_Z.json) | 23n + 21 |

The surveyed catalogue column is the [compxed 5x7-ZT residue table](https://github.com/compxed/fmm-4x4x6/blob/b737de4bb372f74c121c99edc162b3a1073f8aa5/construction/cyclic_families/residues.csv).
Where the survey also records a rational bound for these widths (n = 27, 29 and 31), it equals the surveyed ternary value.
All six schemes are the best counts known to us for their formats. Earlier files remain available.

## v1.1 · 5 × 7 × 26 in 618 products and family bounds

This update adds one scheme, [5 × 7 × 26 with 618 ternary products](schemes/5x7x26_m618_ZT.json).
The previous best for this format in this repository was the [632-product integer scheme](schemes/5x7x26_m632_Z.json),
and the surveyed catalogue value was 637. The new scheme uses only coefficients in {−1, 0, 1},
so 618 is the best count known to us for 5 × 7 × 26. It saves 14 products against 632 and 19 against 637.
The earlier 632 file stays in the repository.

### Family bounds · v1.1

Two constructive certificates give upper bounds on R_ZT(5, 7, n), the number of ternary products
(coefficients in {−1, 0, 1}) needed to multiply a 5 × 7 matrix by a 7 × n matrix, for every n ≥ 1.
Each certificate lists 48 explicit witnesses, one for each residue of n modulo 48, including the
1,104-product block for 5 × 7 × 48. Writing n = 48q + r, the construction uses q copies of that block
plus the witness for r.

| Certificate | Bound | Witnesses |
|---|---|---|
| [proofs/mod48_zt24](proofs/mod48_zt24/PROOF_TABLE_MOD48_ZT24.md) | R_ZT(5, 7, n) ≤ 23n + 24 for all n ≥ 1 | 48/48 |
| [proofs/mod48_zt20_22](proofs/mod48_zt20_22/PROOF_TABLE_MOD48_ZT20_22.md) | R_ZT(5, 7, n) ≤ 23n + 20 for even n, and ≤ 23n + 22 for odd n, for all n ≥ 1 | 48/48 |

The +24 certificate also gives R_ZT(5, 7, n) ≤ 23n + 23 for odd n ≥ 12.
The +20/+22 certificate improves the +24 one, and its witnesses include the 618-product scheme for 5 × 7 × 26.
According to that certificate, its witnesses strictly beat the compxed 5x7-ZT residue table on 40 of 48 residues.

All 96 witnesses pass the exact check in [`verify.py`](verify.py), and each proof folder carries its own
[SHA256SUMS](proofs/mod48_zt20_22/SHA256SUMS). The CI run checks the files in `schemes/`; the witnesses were
checked separately with the same algorithm. Small witnesses come from published schemes: r = 1 is the schoolbook
product, and several small residues are ternary schemes from Perminov's
[FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication) collection, as noted in each certificate.
The 5 × 7 × 48 block is from Paprzycki's repository.

**Round 2 update (v1.2):** with the [six improved odd-width schemes](#v12--odd-width-5--7--n-improvements), 43 of 48 residue widths need at most 23n + 20 ternary products and 46 of 48 need at most 23n + 21. Only n = 23 (551) and n = 43 (1,011) remain at 23n + 22.

Because the 618-product scheme lowers the cost at width 26, the residue argument in
[the v1.0 family section](#5--7-family--v10--31-december-2026) now gives 23k + 33 integer products for even k
and 23k + 35 for odd k. The ternary bounds above are stronger.

## Phase 1 · v1.0

This update adds 61 schemes to [v0.3](https://github.com/izharmedya/izhar-fmm/tree/b2e1b3ac2f4f5f9d1ae66906ce8ca4a87121dee3).
They cover 53 additional formats and lower the product count at eight existing
formats. Some reductions use a broader coefficient class. Earlier files remain
available for reproducibility. For example, 5 × 7 × 22 now takes
[533 integer products](schemes/5x7x22_m533_Z.json), down from
[534](schemes/5x7x22_m534_Z.json).

Of the 102 selected schemes, 50 improve the surveyed rational bounds and
52 improve bounds within restricted coefficient classes. These comparisons
use the 31 December 2026 survey. The exact identities establish upper bounds.
Novelty, discovery priority, optimality and runtime gains require separate evidence.

## Six improvements in v0.3

Version 0.3
saves one product at each of six widths compared with
[v0.2](https://github.com/izharmedya/izhar-fmm/tree/5f729bdb8f36ff34901e853801a00fdc92937203).
For odd widths, the uniform integer bound improves from 23k + 36 to **23k + 35**.

| Width k | Previous construction | New integer scheme |
|---:|---:|---:|
| 27 | [657](schemes/5x7x27_m657_Z.json) | [656](schemes/5x7x27_m656_Z.json) |
| 28 | [678](schemes/5x7x28_m678_Z.json) | [677](schemes/5x7x28_m677_Z.json) |
| 35 | 841 (34 + 1 columns) | [840](schemes/5x7x35_m840_Z.json) |
| 39 | 933 (34 + 5 columns) | [932](schemes/5x7x39_m932_Z.json) |
| 41 | [979](schemes/5x7x41_m979_Z.json) | [978](schemes/5x7x41_m978_Z.json) |
| 42 | [1,000](schemes/5x7x42_m1000_Z.json) | [999](schemes/5x7x42_m999_Z.json) |

At k = 28 the [680-product ternary scheme](schemes/5x7x28_m680_ZT.json)
remains available for applications restricted to coefficients in {−1, 0, 1}.

## 5 × 7 family · v1.0 · 31 December 2026

The reference column uses Bartosz Paprzycki’s [5x7-ZT residue table](https://github.com/compxed/fmm-4x4x6/blob/b737de4bb372f74c121c99edc162b3a1073f8aa5/construction/cyclic_families/residues.csv).
Savings are relative to that fixed construction. Z permits larger coefficients than ZT.
For example, at k = 23 the reference uses 568 products and a [separate ZT construction](https://github.com/compxed/fmm-4x4x6/tree/b737de4bb372f74c121c99edc162b3a1073f8aa5/construction/paired_blocks)
uses 567. No table here establishes world records or optimality.

| Coefficients | Class | Reference | Products | Saved | Products − 23k |
|---|---|---:|---:|---:|---:|
| [5x7x18](schemes/5x7x18_m441_Z.json) | Z | 450 | **441** | 9 | 27 |
| [5x7x19](schemes/5x7x19_m462_Z.json) | Z | 473 | **462** | 11 | 25 |
| [5x7x20](schemes/5x7x20_m487_Z.json) | Z | 500 | **487** | 13 | 27 |
| [5x7x21](schemes/5x7x21_m516_Z.json) | Z | 522 | **516** | 6 | 33 |
| [5x7x22](schemes/5x7x22_m533_Z.json) | Z | 546 | **533** | 13 | 27 |
| [5x7x23](schemes/5x7x23_m563_Z.json) | Z | 568 | **563** | 5 | 34 |
| [5x7x25](schemes/5x7x25_m610_Z.json) | Z | 616 | **610** | 6 | 35 |
| [5x7x26](schemes/5x7x26_m632_Z.json) | Z | 637 | **632** | 5 | 34 |
| [5x7x27](schemes/5x7x27_m656_Z.json) | Z | 661 | **656** | 5 | 35 |
| [5x7x28](schemes/5x7x28_m677_Z.json) | Z | 684 | **677** | 7 | 33 |
| [5x7x29](schemes/5x7x29_m698_Z.json) | Z | 705 | **698** | 7 | 31 |
| [5x7x30](schemes/5x7x30_m723_Z.json) | Z | 726 | **723** | 3 | 33 |
| [5x7x31](schemes/5x7x31_m744_Z.json) | Z | 749 | **744** | 5 | 31 |
| [5x7x32](schemes/5x7x32_m767_Z.json) | Z | 772 | **767** | 5 | 31 |
| [5x7x33](schemes/5x7x33_m791_Z.json) | Z | 795 | **791** | 4 | 32 |
| [5x7x35](schemes/5x7x35_m840_Z.json) | Z | 841 | **840** | 1 | 35 |
| [5x7x36](schemes/5x7x36_m856_Z.json) | Z | 861 | **856** | 5 | 28 |
| [5x7x37](schemes/5x7x37_m884_Z.json) | Z | 885 | **884** | 1 | 33 |
| [5x7x38](schemes/5x7x38_m902_Z.json) | Z | 910 | **902** | 8 | 28 |
| [5x7x39](schemes/5x7x39_m932_Z.json) | Z | 933 | **932** | 1 | 35 |
| [5x7x40](schemes/5x7x40_m949_Z.json) | Z | 960 | **949** | 11 | 29 |
| [5x7x41](schemes/5x7x41_m978_Z.json) | Z | 982 | **978** | 4 | 35 |
| [5x7x42](schemes/5x7x42_m999_Z.json) | Z | 1004 | **999** | 5 | 33 |
| [5x7x43](schemes/5x7x43_m1023_ZT.json) | ZT | 1026 | **1023** | 3 | 34 |

### An integer upper bound for every positive width

Write k = 48q + r with 0 ≤ r < 48. Split the right matrix into q blocks of
48 columns and one remainder. Each block uses the same left matrix and
produces its own output columns. Use [Paprzycki’s 1,104-product block](https://github.com/compxed/fmm-4x4x6/blob/b737de4bb372f74c121c99edc162b3a1073f8aa5/construction/cyclic_families/blocks/5x7x48_m1104_ZT.json.gz)
for each full block. For the last r columns take the row above if available,
otherwise use the cited residue table with zero cost for r = 0 and one
exception. For r = 15, combine [Perminov’s 298-product width-12 scheme](https://github.com/dronperminov/FastMatrixMultiplication/blob/0c8ebc335fdf9a01a11aa85d78f226d7652d98f2/schemes/results/ZT/5x7x12_m298_ZT.json)
with the 79-product width-3 block from the table. This costs 377 instead of 381.

The total is 1,104q + cost(r) = 23k + cost(r) − 23r. The largest excess among
even residues is 34 and among odd residues is 35. Since k and r have the same
parity, **23k + 34 products suffice for even k and 23k + 35 for odd k** over
the integers. For k = 73 the construction uses 1,104 + 610 = 1,714 products.
The checker verifies the arithmetic for all 48 residues using the cited external
costs. To verify the external coefficients, see the [upstream checker](https://github.com/compxed/fmm-4x4x6/tree/b737de4bb372f74c121c99edc162b3a1073f8aa5/construction/cyclic_families).

## Original 28 schemes · historical comparisons

The following tables retain the original comparison baselines. In a later review,
[compxed](https://github.com/compxed/fmm-4x4x6/commit/46048852ae2506e7fffd8d10bed0cb417bcb9593)
also achieved 2,930 for 13×14×27. For 5×14×31 an unequal Strassen split
(2+3) × (7+7) × (15+16) gives 1,437 integer products using published blocks
(2×240 + 2×231 + 2×168 + 159), improving on the 1,438 below.


The comparison uses a survey of public catalogues. Each file establishes an upper
bound on the number of bilinear products. Optimality and publication priority remain
open. Addition counts, scalar multiplications and runtime are separate metrics.

**ZT** uses 0 and ±1. **Z** allows other integers. All 110 integer schemes reduce
modulo any prime. The seven **Q** schemes use fractions and require the common
denominator D to be invertible. The last column links to related upstream data.

### Rational bounds

| Format and coefficients | Class | D | Prior | Products | Saved | Related scheme |
|---|---|---:|---:|---:|---:|---|
| [17x22x26](schemes/17x22x26_m5482_Q.json) | Q | 3640 | 5488 | **5482** | 6 | [17x22x26 · 5488](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/17x22x26_m5488_Q.json.gz) |
| [5x10x22](schemes/5x10x22_m736_ZT.json) | ZT | 1 | 740 | **736** | 4 | [5x10x23 · 754](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/5x10x23_m754_ZT.json.gz) |
| [5x7x28](schemes/5x7x28_m677_Z.json) | Z | 684 | **677** | 7 | 33 |
| [13x14x28](schemes/13x14x28_m2999_Q.json) | Q | 12 | 3001 | **2999** | 2 | [13x14x28 · 3001](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/13x14x28_m3001_Q.json.gz) |
| [16x22x23](schemes/16x22x23_m4616_Q.json) | Q | 4 | 4618 | **4616** | 2 | [16x22x23 · 4618](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/16x22x23_m4618_Q.json.gz) |
| [17x22x25](schemes/17x22x25_m5264_Q.json) | Q | 4 | 5266 | **5264** | 2 | [17x22x25 · 5266](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/17x22x25_m5266_Q.json.gz) |
| [3x10x22](schemes/3x10x22_m478_ZT.json) | ZT | 1 | 480 | **478** | 2 | [3x10x23 · 492](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/3x10x23_m492_ZT.json.gz) |
| [5x8x31](schemes/5x8x31_m850_ZT.json) | ZT | 1 | 852 | **850** | 2 | [5x8x32 · 872](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/5x8x32_m872_ZT.json.gz) |
| [13x14x27](schemes/13x14x27_m2930_Q.json) | Q | 4 | 2931 | **2930** | 1 | [13x14x27 · 2931](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/13x14x27_m2931_Q.json.gz) |
| [14x23x23](schemes/14x23x23_m4303_Q.json) | Q | 4 | 4304 | **4303** | 1 | [14x23x23 · 4304](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/14x23x23_m4304_Q.json.gz) |
| [17x26x26](schemes/17x26x26_m6436_Q.json) | Q | 2 | 6437 | **6436** | 1 | [17x26x26 · 6437](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/17x26x26_m6437_Q.json.gz) |
| [3x12x24](schemes/3x12x24_m621_ZT.json) | ZT | 1 | 622 | **621** | 1 | [3x12x25 · 636](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/3x12x25_m636_ZT.json.gz) |
| [3x14x30](schemes/3x14x30_m895_ZT.json) | ZT | 1 | 896 | **895** | 1 | [3x14x31 · 912](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/3x14x31_m912_ZT.json.gz) |
| [4x6x28](schemes/4x6x28_m476_ZT.json) | ZT | 1 | 477 | **476** | 1 | [4x6x29 · 486](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/4x6x29_m486_ZT.json.gz) |

### Additional integer bounds

| Format and coefficients | Class | D | Prior | Products | Saved | Related scheme |
|---|---|---:|---:|---:|---:|---|
| [11x11x22](schemes/11x11x22_m1653_ZT.json) | ZT | 1 | 1683 | **1653** | 30 | [11x11x23 · 1683](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/11x11x23_m1683_ZT.json.gz) |
| [6x13x27](schemes/6x13x27_m1328_ZT.json) | ZT | 1 | 1344 | **1328** | 16 | [6x13x28 · 1344](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/6x13x28_m1344_ZT.json.gz) |
| [5x11x21](schemes/5x11x21_m787_ZT.json) | ZT | 1 | 801 | **787** | 14 | [5x11x22 · 806](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/5x11x22_m806_ZT.json.gz) |
| [3x11x22](schemes/3x11x22_m524_ZT.json) | ZT | 1 | 536 | **524** | 12 | [3x11x23 · 539](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/3x11x23_m539_ZT.json.gz) |
| [5x14x31](schemes/5x14x31_m1438_Z.json) | Z | 1 | 1450 | **1438** | 12 | [5x14x32 · 1464](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/5x14x32_m1464_Z.json.gz) |
| [5x9x23](schemes/5x9x23_m715_ZT.json) | ZT | 1 | 725 | **715** | 10 | [5x10x23 · 754](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/5x10x23_m754_ZT.json.gz) |
| [5x12x24](schemes/5x12x24_m954_ZT.json) | ZT | 1 | 960 | **954** | 6 | [5x12x25 · 972](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/5x12x25_m972_ZT.json.gz) |
| [5x10x21](schemes/5x10x21_m722_ZT.json) | ZT | 1 | 727 | **722** | 5 | [5x10x22 · 740](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/5x10x22_m740_ZT.json.gz) |
| [5x16x17](schemes/5x16x17_m926_Z.json) | Z | 1 | 930 | **926** | 4 | [5x16x18 · 952](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/5x16x18_m952_Z.json.gz) |
| [3x5x23](schemes/3x5x23_m257_ZT.json) | ZT | 1 | 259 | **257** | 2 | [3x5x24 · 264](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/3x5x24_m264_ZT.json.gz) |
| [5x6x12](schemes/5x6x12_m256_ZT.json) | ZT | 1 | 258 | **256** | 2 | [5x6x13 · 270](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/5x6x13_m270_ZT.json.gz) |
| [3x13x25](schemes/3x13x25_m709_ZT.json) | ZT | 1 | 710 | **709** | 1 | [3x13x26 · 726](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/3x13x26_m726_ZT.json.gz) |
| [6x6x13](schemes/6x6x13_m318_ZT.json) | ZT | 1 | 319 | **318** | 1 | [6x6x14 · 329](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/6x6x14_m329_ZT.json.gz) |
| [7x8x16](schemes/7x8x16_m597_ZT.json) | ZT | 1 | 598 | **597** | 1 | [7x8x17 · 616](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/7x8x17_m616_ZT.json.gz) |


The first table compares against [Paprzycki’s catalogue](https://github.com/compxed/fmm-4x4x6/blob/main/catalogue/results.csv).
The second uses integer bounds from the survey, including restrictions of larger formats,
block splits and tensor products. For example, setting one column to zero in the
11 × 11 × 23 scheme gives the prior bound of 1,683. The 6 × 6 × 13 comparison uses
[the 319-product construction](https://github.com/waydelyle/fmm-ternary-records).
Other references include [Perminov](https://github.com/dronperminov/FastMatrixMultiplication/blob/master/docs/ranks.md),
[Sedoglavic](https://github.com/sedoglavic/fmm_digest) and
[MatMulCatalog](https://github.com/solven-eu/matmulcatalog).
The verifier checks the supplied coefficients. Historical comparisons depend on the survey.

## Reading the coefficients

For format (n,m,p), row t of u and v defines two linear forms on A and B.
Multiply them in that order and add the product to each output with the weight
from row t of w. All indices start at zero. A and B use row-major order and
the output uses column-major order. The exact identity is

```text
sum_t u[t,i*m+j] v[t,h*p+k] w[t,l*n+s] = [i=s] [j=h] [k=l].
```

The checker multiplies each factor by D and compares against D³ times this
identity. It packs output coefficients into a Python integer in a power-of-two
base larger than every possible absolute coefficient difference. If the packed
difference is zero, reduction modulo the base forces the first difference to
vanish. Dividing by the base and repeating proves equality in every position.

## Construction and attribution

See [sources and modifications](CATALOG.md#sources-and-modifications) for the
Phase 1 selection, including Aviv Orly’s schemes via matmulcatalog.

İzhar Medya directed the search with Gemini in Antigravity. Codex assisted
with independent verification and release preparation. The 5 × 7 additions adapt
[Paprzycki’s cyclic blocks](https://github.com/compxed/fmm-4x4x6/blob/b737de4bb372f74c121c99edc162b3a1073f8aa5/construction/cyclic_families/blocks.csv)
through column restrictions, elimination of dependent terms and local changes
of basis or flips. Related widths share intermediate schemes.

The AI-assisted search used slice projection, pair elimination and ternary flips
for integer coefficients, and aligned block subspaces with exact elimination for
rational coefficients. A separate checker was written to validate the exported data.

These adaptations build on Bartosz Paprzycki (2026),
[Exact matrix multiplication schemes](https://github.com/compxed/fmm-4x4x6),
whose coefficient data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
See the upstream [attribution notice](https://github.com/compxed/fmm-4x4x6/blob/main/NOTICE.md)
and [third-party credits](https://github.com/compxed/fmm-4x4x6/blob/main/SOURCES.md).
The linked upstream files identify related constructions and comparison points.
