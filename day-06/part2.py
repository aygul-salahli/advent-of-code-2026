from pathlib import Path
from collections import deque

input_file = Path(__file__).parent / "input.txt"

with open(input_file) as f:
    lines = [line.strip() for line in f if line.strip()]

connections = {}

for line in lines:
    light, neighbors = line.split("-")
    light = int(light)
    neighbors = [int(x) for x in neighbors.split(",")]

    connections.setdefault(light, set())

    for neighbor in neighbors:
        connections[light].add(neighbor)
        connections.setdefault(neighbor, set())
        connections[neighbor].add(light)

def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in connections[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances

corners = [light for light in connections if len(connections[light]) == 2]

top_left = 753
top_right = 285
bottom_left = 1000

d1 = bfs(top_left)
d2 = bfs(top_right)
d3 = bfs(bottom_left)

def get_grid_position(light):
    row = (d1[light] + d3[light] - 40) // 2
    col = (d1[light] + d2[light] - 40) // 2
    return row, col

row, col = get_grid_position(2026)

x = row + 20
y = 66 - col

print("Coordinates:", (x, y))