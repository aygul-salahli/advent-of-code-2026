from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

with open(input_file, "r") as f:
    grid = [line.strip() for line in f if line.strip()]

rows = len(grid)
cols = len(grid[0])

directions = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
opposite = {"N": "S", "S": "N", "E": "W", "W": "E"}
connections = {"|": {"N", "S"},
               "-": {"E", "W"},
               "F": {"E", "S"},
               "7": {"W", "S"},
               "L": {"N", "E"},
               "J": {"N", "W"}}
costs = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
shapes = set(connections)

possible = {}

for r in range(rows):
    for c in range(cols):
        tile = grid[r][c]

        if tile == "#":
            possible[(r, c)] = {"#"}

        elif tile == ".":
            possible[(r, c)] = shapes.copy()

        else:
            possible[(r, c)] = [tile]

def connects(tile, direction):
    if tile == "#":
        return False
    return direction in connections[tile]

changed = True

while changed:
    changed = False

    for r in range(rows):
        for c in range(cols):
            current = possible[(r, c)]
            valid_shapes = []

            for shape in current:
                valid = True

                for direction, (dr, dc) in directions.items():
                    nr = r + dr
                    nc = c + dc

                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                        if connects(shape, direction):
                            valid = False
                            break
                    else:
                        neighbor = possible[(nr, nc)]
                        found = False   

                        for neighbor_shape in neighbor:
                            if connects(shape, direction) == connects(neighbor_shape, opposite[direction]):
                                found = True
                                break

                        if not found:
                            valid = False
                            break   

                if valid:
                    valid_shapes.append(shape)

            if valid_shapes != current:
                possible[(r, c)] = valid_shapes
                changed = True  

total = 0

for (r, c), shapes_left in possible.items():
    if len(shapes_left) == 1:
        tile = shapes_left[0]

        if tile in costs:
            position_factor = 1 + r + 1000 * c
            total += costs[tile] * position_factor
print("Total printing time:", total)