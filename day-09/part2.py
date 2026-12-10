
from pathlib import Path
import numpy as np

from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix, vstack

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
shape_from_connections = {frozenset(value): key for key, value in connections.items()}
cells = []

for r in range(rows):
    for c in range(cols):
        if grid[r][c] != "#":
            cells.append((r, c))

cell_number = {cell: i for i, cell in enumerate(cells)}
number_of_cells = len(cells)    

edges = []
edge_directions = []

for r, c in cells:
    current = cell_number[(r, c)]

    for direction in ["E", "S"]:
        dr, dc = directions[direction]
        nr = r + dr
        nc = c + dc

        if (nr, nc) in cell_number:
            neighbour = cell_number[(nr, nc)]
            edges.append((current, neighbour))
            edge_directions.append(direction)

number_of_edges = len(edges)
lower = np.zeros(number_of_edges)
upper = np.ones(number_of_edges)

for i, (a, b) in enumerate(edges):
    r1, c1 = cells[a]
    r2, c2 = cells[b]

    tile_a = grid[r1][c1]
    tile_b = grid[r2][c2]

    direction = edge_directions[i]

    if tile_a != ".":
        if direction not in connections[tile_a]:
            upper[i] = 0
        else:
            lower[i] = 1

    if tile_b != ".":
        other_direction = opposite[direction]

        if other_direction not in connections[tile_b]:
            upper[i] = 0
        else:
            lower[i] = 1

    if lower[i] > upper[i]:
        raise ValueError("Known tiles have conflicting connections.")

base_matrix = lil_matrix((number_of_cells, number_of_edges))

for i, (a, b) in enumerate(edges):
    base_matrix[a, i] = 1
    base_matrix[b, i] = 1
base_matrix = base_matrix.tocsr()
base_constraint = LinearConstraint(base_matrix, np.full(number_of_cells, 2), np.full(number_of_cells, 2))

def find_components(selected_edges):
    graph = [[] for _ in range(number_of_cells)]

    for i, (a, b) in enumerate(edges):
        if selected_edges[i]:
            graph[a].append(b)
            graph[b].append(a)

    visited = set()
    components = []

    for start in range(number_of_cells):
        if start in visited:
            continue

        component = []
        stack = [start]
        visited.add(start)

        while stack:
            current = stack.pop()
            component.append(current)

            for neighbour in graph[current]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    stack.append(neighbour)
        components.append(component)
    return components

extra_constraints = []

while True:
    all_constraints = [base_constraint]

    if extra_constraints:
        cut_matrix = vstack([item[0] for item in extra_constraints]).tocsr()
        cut_lower = np.array([item[1] for item in extra_constraints])
        cut_upper = np.full(len(extra_constraints), np.inf)
        cut_constraint = LinearConstraint(cut_matrix, cut_lower, cut_upper)
        all_constraints.append(cut_constraint)

    result = milp(c=np.zeros(number_of_edges),
                  integrality=np.ones(number_of_edges),
                  bounds=Bounds(lower, upper),
                  constraints=all_constraints,
                  options={"presolve": True})

    if not result.success:
        raise RuntimeError(result.message)
    
    selected = result.x > 0.5
    components = find_components(selected)
    print("Number of separate circuits:", len(components))

    if len(components) == 1:
        break

    largest = max(components, key=len)

    for component in components:
        if component == largest:
            continue

        component_set = set(component)
        crossing_edges = []

        for i, (a, b) in enumerate(edges):
            if (a in component_set) != (b in component_set):
                crossing_edges.append(i)

        cut = lil_matrix((1, number_of_edges))

        for i in crossing_edges:
            cut[0, i] = 1

        extra_constraints.append((cut.tocsr(), 2))

cell_connections = [set() for _ in range(number_of_cells)]

for i, (a, b) in enumerate(edges):
    if selected[i]:
        direction = edge_directions[i]
        cell_connections[a].add(direction)
        cell_connections[b].add(opposite[direction])

total = 0

for i, cell in enumerate(cells):
    r, c = cell
    shape = frozenset(cell_connections[i])
    tile = shape_from_connections[shape]
    position_factor = 1 + r + 1000 * c
    total += costs[tile] * position_factor
print("Answer:", total)
