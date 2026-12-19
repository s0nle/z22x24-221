"""Check the grid in Z_22_24_221.txt: 22 rows, 24 columns, 221 ones, no 3x3 all-ones submatrix."""
import sys
from itertools import combinations

with open(sys.argv[1] if len(sys.argv) > 1 else "Z_22_24_221.txt") as f:
    rows = f.read().split()

if len(rows) != 22 or any(len(r) != 24 for r in rows):
    sys.exit("FAILED: the grid is not 22x24")
if set("".join(rows)) - {"0", "1"}:
    sys.exit("FAILED: the grid has characters other than 0 and 1")

cols = ["".join(c) for c in zip(*rows)]


def k33_free(lines):
    """True if no three lines have ones together in three or more places."""
    return all(
        sum(x == y == z == "1" for x, y, z in zip(a, b, c)) <= 2
        for a, b, c in combinations(lines, 3)
    )


ones = "".join(rows).count("1")
free = k33_free(cols) and k33_free(rows)
print(f"22x24 ones={ones} K33-free={free}")
sys.exit(0 if ones == 221 and free else 1)
