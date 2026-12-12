from pathlib import Path
from collections import deque

with open(Path(__file__).parent / "input.txt") as f:
    regions = f.read().strip().split("\n\n")

def find_distances(grid, start):
    queue = deque([(start, 0)])
    visited = {start}
    distances = {}

    while queue:
        (r, c), steps = queue.popleft()

        if grid[r][c] == "S":
            distances[(r, c)] = steps

        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr = r + dr
            nc = c + dc
            
            if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
                continue

            if  grid[nr][nc] == "#" or (nr, nc) in visited:
                continue

            visited.add((nr, nc))
            queue.append(((nr, nc), steps + 1))

    print("Found shelters:", len(distances))
    return distances

def solve_region(grid):
    robots = []
    shelters = []

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] =="@":
                robots.append((r, c))
            elif grid[r][c] == "S":
                shelters.append((r, c))
    distances = []

    for robot in robots:
        distances.append(find_distances(grid, robot))
    best = float("inf")

    def assign(robot_index, used_shelters, total):
        nonlocal best

        if robot_index == len(robots):
            best = min(best, total)
            return

        if total >= best:
            return
        
        for shelter_index in range(len(shelters)):
            if shelter_index in used_shelters:
                continue
            shelter = shelters[shelter_index]

            if shelter not in distances[robot_index]:
                continue

            used_shelters.add(shelter_index)
            assign(robot_index + 1, used_shelters, total + distances[robot_index][shelter])
            used_shelters.remove(shelter_index)

    assign(0, set(), 0)
    if best == float("inf"):
        print("No valid assignmet found!")
    return best
answer = 1

for region in regions:
    grid = region.splitlines()
    result = solve_region(grid)

    print("Region:", result)
    answer *= result

print("Answer:", answer)