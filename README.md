# İzhar FMM

[![Verify](https://github.com/izharmedya/izhar-fmm/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/izharmedya/izhar-fmm/actions/workflows/verify.yml)
[![Code license: MIT](https://img.shields.io/badge/code-MIT-333333)](LICENSE)
[![Data license: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-555555)](LICENSE-DATA)

**Multiply a 5 × 7 matrix by a 7 × n matrix in at most 23n + 20 scalar products for every positive integer n.** All coefficients are −1, 0 or 1.

[Verify locally](#verify-it-yourself) · [Proof and 48 schemes](proofs/uniform.md) · [Version history](HISTORY.md) · [Catalogue](CATALOG.md) · [Cite](#cite)

## A bound for every width

[Version 1.4](HISTORY.md) reduces the product count at 12 widths compared with v1.3. The largest drop is at width 18, from 431 to 428. These improvements also apply whenever the final block has one of those widths. The uniform bound remains **23n + 20**.

| Matrix format | v1.3 | v1.4 | Saved |
|:---|---:|---:|---:|
| 5 × 7 × 16 | 385 | [**383**](schemes/5x7x16_m383_ZT.json) | 2 |
| 5 × 7 × 18 | 431 | [**428**](schemes/5x7x18_m428_ZT.json) | 3 |
| 5 × 7 × 20 | 476 | [**474**](schemes/5x7x20_m474_ZT.json) | 2 |
| 5 × 7 × 23 | 546 | [**544**](schemes/5x7x23_m544_ZT.json) | 2 |
| 5 × 7 × 24 | 570 | [**568**](schemes/5x7x24_m568_ZT.json) | 2 |

At width 26 our [ternary scheme](schemes/5x7x26_m614_ZT.json) still uses 614 products. With rational coefficients, [Paprzycki’s 598-product scheme](https://github.com/compxed/fmm-4x4x6/blob/47b4552b11aaec30545937fc7ae61d17ea776402/schemes/rectangular_windows/5x7x26_m598_Q.json.gz) uses fewer products at width 26 and requires fractions.

### How the blocks fit together

Take a matrix with 74 columns. Split it after column 48, multiply both parts by the same left matrix, then place the two results side by side.

![A 48-column block costs 1,104 products. The remaining 26 columns cost 614. Together they cost 1,718.](assets/width-74.svg)

The [48-column block](proofs/mod48_zt20_22/witnesses/r48_5x7x48_m1104_ZT.json) costs exactly 23 × 48 products.
Write **n = 48q + r** with **1 ≤ r ≤ 48**. Use q full blocks and the [verified scheme for r](proofs/uniform.md).
Each full block adds exactly 1,104 products, so the excess over 23n comes entirely from the final block. The [certificate](proofs/uniform.md) checks that this excess is at most 20.

> These are upper bounds on scalar products. Establishing optimality, discovery priority or a speedup on specific hardware requires separate evidence.

## Verify it yourself

Run the exact checks offline with Python 3.10 or later. The verifier uses only the standard library.

```sh
git clone https://github.com/izharmedya/izhar-fmm.git
cd izhar-fmm
python3 verify.py
```

[GitHub Actions](https://github.com/izharmedya/izhar-fmm/actions/workflows/verify.yml) runs the same command on each push and pull request.
The [verifier](verify.py) checks file hashes, dimensions, coefficients and every tensor entry for **155 schemes** and **two sets of 48 proof files**. Some files represent the same algorithm.
It also checks the [uniform bound](proofs/uniform.md) using the best files from the published versions. The final line of a successful run reads

```text
5x7xn verified: 614 products at n=26, at most 23n + 20 for all n >= 1
```

## Phase 1 catalogue

The [December 2026 survey](CATALOG.md) lists **102 improvements** across the original comparison set. Of these, **50** beat the surveyed rational bounds and **52** improve bounds within restricted coefficient classes. The repository now contains 155 schemes for 110 formats.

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
İzhar Medya (2027). İzhar FMM: exact bilinear schemes for rectangular matrix multiplication.
Version 1.4.0. https://github.com/izharmedya/izhar-fmm
```

See [CITATION.cff](CITATION.cff), and please also credit the original sources of any adapted scheme. Code is under the [MIT License](LICENSE). The schemes and catalogue are under [CC BY 4.0](LICENSE-DATA), with upstream attribution preserved.
