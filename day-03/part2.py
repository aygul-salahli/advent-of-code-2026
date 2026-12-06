from pathlib import Path
from itertools import combinations

input_file = Path(__file__).parent / "input.txt"

with open(input_file) as f:
    grid = [line.strip() for line in f if line.strip()]

trees = {
    (r, c)
    for r, row in enumerate(grid)
    for c, value in enumerate(row)
    if value == "#"
}

squares = set()

for A, B in combinations(trees, 2):
    r1, c1 = A
    r2, c2 = B

    dr = r2 - r1
    dc = c2 - c1
    
    for rr, cc in [(-dc, dr), (dc, -dr)]:
        C = (r1 + rr, c1 + cc)
        D = (r2 + rr, c2 + cc)

    if C in trees and D in trees:
        square = frozenset((A, B, C, D))
        squares.add(square)

print(len(squares))
