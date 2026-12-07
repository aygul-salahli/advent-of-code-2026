from pathlib import Path
from collections import deque
from math import isqrt

input_file = Path(__file__).parent / "input.txt"

with open(input_file) as f:
    lines = [line.strip() for line in f if line.strip()]

connections = {}

for line in lines:
    light, neighbors = line.split("-")
    light = int(light)
    neighbors = [int(x) for x in neighbors.split(",")]

    if light not in connections:
        connections[light] = set()

    for neighbor in neighbors:
        connections[light].add(neighbor)

        if neighbor not in connections:
            connections[neighbor] = set()

        connections[neighbor].add(light)

side = isqrt(len(connections))
center_distance = 2 * (side // 2)
corners = []

for light in connections:
    if len(connections[light]) == 2:
        corners.append(light)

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
corner_distances = []

for corner in corners:
    corner_distances.append(bfs(corner))

for light in connections:
    if all(distances[light] == center_distance for distances in corner_distances):
        print("Center light:", light)
        break
    