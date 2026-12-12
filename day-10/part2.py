from pathlib import Path
from collections import deque

with open(Path(__file__).parent / "input.txt") as f:
    regions = f.read().strip().split("\n\n")

def solve_region(grid):
    robots = []
    shelters = set()

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == "@":
                robots.append((r, c))
            elif grid[r][c] == "S":
                shelters.add((r, c))

    start = tuple(sorted(robots))
    queue = deque([(start, 0)])
    visited = {start}
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while queue:
        positions, steps = queue.popleft()

        if all(position in shelters for position in positions):
            return steps

        for dr, dc in directions:
            new_positions = []

            for r, c in positions:
                nr = r + dr
                nc = c + dc

                if grid[nr][nc] == "#":
                    new_positions.append((r, c))
                else:
                    new_positions.append((nr, nc))

            if len(set(new_positions)) != len(new_positions):
                continue

            new_state = tuple(sorted(new_positions))

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, steps + 1))

    return float("inf")
answer = 1

for region in regions:
    grid = region.splitlines()
    result = solve_region(grid)
    
    print("Region:", result)
    answer *= result

print("Answer:", answer)