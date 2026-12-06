from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

with open(input_file) as f:
    grid = [line.strip() for line in f if line.strip()]

rows = len(grid)
cols = len(grid[0])

total = 0

for d in range(1, min(rows, cols)):
    for r in range(rows - d):
        for c in range(cols - d):
            if(
                grid[r][c] == "#" and
                grid[r][c + d] == "#" and
                grid[r + d][c] == "#" and
                grid[r + d][c + d] == "#"
            ):
                total += 1

print(total)