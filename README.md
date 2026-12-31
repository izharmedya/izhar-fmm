# İzhar FMM

Exact bilinear algorithms for 28 rectangular matrix products. For example, the
[5 × 10 × 22 scheme](schemes/5x10x22_m736_ZT.json) multiplies a 5 × 10 matrix by a
10 × 22 matrix using 736 products of linear forms. All its coefficients are 0 or ±1.

## Verify all 28 schemes

Run from a checkout with Python 3.10 or later. Only the standard library is required.

```sh
python3 verify.py
```

The verifier checks SHA-256 digests, dimensions, product counts, coefficient classes,
least common denominators and all 517,894,180 entries of the multiplication tensors.
A successful run ends with `Verified 28 schemes`.

## Results as of 31 December 2026

The comparison uses a survey of public catalogues. Each file establishes an upper
bound on the number of bilinear products. Optimality and publication priority remain
open. Addition counts, scalar multiplications and runtime are separate metrics.

**ZT** uses 0 and ±1. **Z** allows other integers. All 21 integer schemes reduce
modulo any prime. The seven **Q** schemes use fractions and require the common
denominator D to be invertible. The last column links to related upstream data.

### Rational bounds

| Format and coefficients | Class | D | Prior | Products | Saved | Related scheme |
|---|---|---:|---:|---:|---:|---|
| [17x22x26](schemes/17x22x26_m5482_Q.json) | Q | 3640 | 5488 | **5482** | 6 | [17x22x26 · 5488](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/17x22x26_m5488_Q.json.gz) |
| [5x10x22](schemes/5x10x22_m736_ZT.json) | ZT | 1 | 740 | **736** | 4 | [5x10x23 · 754](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/variants/5x10x23_m754_ZT.json.gz) |
| [5x7x28](schemes/5x7x28_m680_ZT.json) | ZT | 1 | 684 | **680** | 4 | [5x7x29 · 705](https://github.com/compxed/fmm-4x4x6/blob/main/schemes/5x7x29_m705_ZT.json.gz) |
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

The AI-assisted search used slice projection, pair elimination and ternary flips
for integer coefficients, and aligned block subspaces with exact elimination for
rational coefficients. A separate checker was written to validate the exported data.

These adaptations build on Bartosz Paprzycki (2026),
[Exact matrix multiplication schemes](https://github.com/compxed/fmm-4x4x6),
whose coefficient data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
See the upstream [attribution notice](https://github.com/compxed/fmm-4x4x6/blob/main/NOTICE.md)
and [third-party credits](https://github.com/compxed/fmm-4x4x6/blob/main/SOURCES.md).
The linked upstream files identify related constructions and comparison points.
