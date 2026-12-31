# İzhar FMM

[![Verify](https://github.com/izharmedya/izhar-fmm/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/izharmedya/izhar-fmm/actions/workflows/verify.yml)
[![Code license: MIT](https://img.shields.io/badge/code-MIT-333333)](LICENSE)
[![Data license: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-555555)](LICENSE-DATA)

**Multiply a 5 × 7 matrix by a 7 × 26 matrix in 618 scalar products.**
The [exact algorithm](schemes/5x7x26_m618_ZT.json) uses only additions and subtractions to form and combine those products.
It saves **19** against the [surveyed count of 637](https://github.com/compxed/fmm-4x4x6/blob/b737de4bb372f74c121c99edc162b3a1073f8aa5/construction/cyclic_families/residues.csv) and **14** against our [earlier 632](schemes/5x7x26_m632_Z.json).

[Verify locally](#verify-it-yourself) · [Read the proof](proofs/mod48_zt20_22/PROOF_TABLE_MOD48_ZT20_22.md) · [Browse the catalogue](CATALOG.md) · [Version history](HISTORY.md) · [Cite](#cite)

## A bound for every width

For **every positive integer n**, a 5 × 7 matrix can be multiplied by a 7 × n matrix with the following product counts. All coefficients belong to {−1, 0, 1}.

| Width | At most | Example |
|:---|:---|:---|
| Even | **23n + 20** | [26 columns](schemes/5x7x26_m618_ZT.json) · 618 products |
| Odd | **23n + 22** | [23 columns](proofs/mod48_zt20_22/witnesses/r23_5x7x23_m551_ZT.json) · 551 products |

### How the blocks fit together

Take a matrix with 74 columns. Split it after column 48, multiply both parts by the same left matrix, then place the two results side by side.

![A 48-column block costs 1,104 products. The remaining 26 columns cost 618. Together they cost 1,722.](assets/width-74.svg)

The [48-column block](proofs/mod48_zt20_22/witnesses/r48_5x7x48_m1104_ZT.json) costs exactly 23 × 48 products.
Write **n = 48q + r** with **1 ≤ r ≤ 48**. Use q full blocks and the [verified scheme for r](proofs/mod48_zt20_22/witnesses/).
Adding 48 columns preserves parity, so the same two bounds hold at every width.

[Six further improvements](HISTORY.md#v12--odd-width-5--7--n-improvements) bring **43 of 48** widths within 23n + 20. Only widths 23 and 43 still use the full +22 in this construction.

> These are upper bounds on scalar products. Establishing optimality, discovery priority or a speedup on specific hardware requires separate evidence.

## Verify it yourself

Run the exact checks offline with Python 3.10 or later. The verifier uses only the standard library.

```sh
git clone https://github.com/izharmedya/izhar-fmm.git
cd izhar-fmm
python3 verify.py
```

[GitHub Actions](https://github.com/izharmedya/izhar-fmm/actions/workflows/verify.yml) runs the same command on each push and pull request.
The [verifier](verify.py) checks file hashes, dimensions, coefficients and every tensor entry for **124 schemes** and **two sets of 48 proof files**. Some files represent the same algorithm.
It also checks the six later improvements. The final line of a successful run reads

```text
5x7xn verified: 618 products at n=26, at most 23n + 20 (even), 23n + 22 (odd)
```

## Phase 1 catalogue

The [December 2026 survey](CATALOG.md) lists **102 improvements** across the original comparison set. Of these, **50** beat the surveyed rational bounds and **52** improve bounds within restricted coefficient classes. The repository now contains 124 schemes for 104 formats.

<details>
<summary>Explore 15 selected savings and eight example comparisons</summary>

<p align="center">
  <a href="assets/savings.png"><img src="assets/savings.png" width="610" alt="Products saved for 15 matrix formats. The largest savings are 13 over the rationals and 129 with integer coefficients."></a>
</p>

*Each group has its own scale. White bars compare rational bounds. Grey bars compare integer or ternary bounds. [View the vector chart](assets/savings.svg).*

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

</details>

<details>
<summary>How to read a coefficient file and check the identity</summary>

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

</details>

## Construction and attribution

See [sources and modifications](CATALOG.md#sources-and-modifications) for the
Phase 1 selection, including Aviv Orly’s schemes via matmulcatalog.

İzhar Medya directed the search with Neon, an AI agent running Gemini in Google Antigravity. Codex assisted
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

The [proof tables](proofs/mod48_zt20_22/PROOF_TABLE_MOD48_ZT20_22.md) also credit small schemes from [Perminov’s collection](https://github.com/dronperminov/FastMatrixMultiplication). The 48-column block comes from Paprzycki’s work.

## Cite

```text
İzhar Medya (2026). İzhar FMM: exact bilinear schemes for rectangular matrix multiplication.
Version 1.2.0. https://github.com/izharmedya/izhar-fmm
```

See [CITATION.cff](CITATION.cff), and please also credit the original sources of any adapted scheme. Code is under the [MIT License](LICENSE). The schemes and catalogue are under [CC BY 4.0](LICENSE-DATA), with upstream attribution preserved.
