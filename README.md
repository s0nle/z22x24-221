# A new lower bound: z(22,24;3,3) ≥ 221

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25431369.svg)](https://doi.org/10.5281/zenodo.25431369)

This repository contains a 22×24 matrix of 0s and 1s with 221 ones and no 3×3 all-ones submatrix. It shows that z(22,24;3,3) ≥ 221, improving the previous lower bound of 220. The best known upper bound is 224.

## Definition

z(22,24;3,3) is the largest number of 1s in a 22×24 matrix of 0s and 1s with no 3×3 all-ones submatrix. The 3 rows and 3 columns of the submatrix can be any rows and columns. They don't have to be next to each other.

## The grid

```
001010101100000101101100
100001000101000110101011
010101110000010010000110
100001011000101000111110
110010001000110101001001
011000000001100001110111
110100101010000110110000
010011101111100000000010
101010001011010010000110
000011100010011011110001
110000100101010001011100
000100001101111011100000
011011010001010100100000
101101101001001001000001
101111010100100011010000
000101001110010100010101
000010110001100110000101
011000011100001010011011
011001000010101110001100
110110010110001000100101
001100110000110000101001
101000100110111100000010
```

- Row sums: 10, 10, 9, 11, 10, 10, 10, 10, 10, 11, 10, 10, 9, 10, 11, 10, 9, 11, 10, 11, 9, 10
- Column sums: 10, 10, 10, 8, 9, 10, 10, 8, 10, 10, 8, 9, 10, 10, 8, 9, 10, 8, 10, 8, 8, 10, 8, 10

## How to check it

```
python verify.py
```

It needs only Python 3. It tests every set of three columns and every set of three rows, and prints `22x24 ones=221 K33-free=True`.

## Prior bounds

The first grid with 220 ones that we know of is by B. Borsik, [Z22_24_3_3_220.txt](https://github.com/balazsborsik/Zarankiewicz/blob/main/output/K33/graphs/Z22_24_3_3_220.txt), published in November 2025. (Added on 26 December 2026; an earlier version of this page did not mention it.)

The bounds 220 ≤ z(22,24;3,3) ≤ 224 are also given by Jason Davies, [zarankiewicz-numbers](https://github.com/jasondavies/zarankiewicz-numbers) (the README table and [z24-k33/README.md](https://github.com/jasondavies/zarankiewicz-numbers/blob/main/z24-k33/README.md)). His lower bound comes from deleting two rows of a cyclic 24×24 square with 240 ones. The upper bound is computer-assisted.

The public sources were last checked on 19 December 2026. No earlier grid with 221 or more ones was found.

## How it was found

The grid was found on 19 December 2026 at 01:12 Pacific time by simulated annealing. **The starting point is Jason Davies's work:** the search began from a 220-one grid made by deleting a row of the public [23×24 grid with 230 ones](https://github.com/jasondavies/zarankiewicz-numbers/blob/main/z23x24-k33/witness-230.txt).

The new grid is not just a smaller or larger known grid:

- Deleting any column leaves at most 213 ones, so it is not the known 22×23 grid with 216 ones plus a column.
- Every row of the 23×24 grid has exactly 10 ones, so deleting a row from it gives only 220.

## Method

The grid came from a systematic search over 35 open cases of z(m,n;3,3), run on a laptop CPU with no GPU.

- **Search:** simulated annealing, written in C. Most moves swap a 1 and a 0 in the same row or column, and the rest flip a single entry. Grids are scored by their number of ones minus a penalty for each all-ones 3×3 submatrix.
- **Running time:** 8 workers per case, for about 13 minutes on most cases, including 22×24, and 30 minutes on seven others. On 22×24, 1 of the 8 workers reached 221.
- **Checking:** every saved grid was checked by an exact checker in both orientations.
- **Follow-up search for 222:** annealing again, plus exact repair (remove up to 3 ones and refill optimally) and SAT searches, both with imposed cyclic symmetry and over large windows of the grid. The SAT methods follow descriptions in [joaoamaro70/zarankiewicz](https://github.com/joaoamaro70/zarankiewicz).

## What is not claimed

This is not an exact value: 222, 223 and 224 remain open. A longer follow-up search found no grid with 222 ones. It found only one grid with 221 ones, counting grids that differ only by the order of their rows and columns as the same.

## Author

Son Le, Undergraduate, University of California, Santa Cruz

## Citation

Son Le (2026). *A new lower bound for the Zarankiewicz number z(22,24;3,3)* (version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25431369

## License

[MIT](LICENSE)
