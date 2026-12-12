from pathlib import Path
import heapq

SIZE = 19
MIDDLE = 9
DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def read_rooms():
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    rooms = {}
    i = 0

    while i < len(lines):
        if not lines[i].startswith("Room "):
            i += 1
            continue

        name = lines[i].split('"')[1]
        i += 1

        while not lines[i].strip():
            i += 1

        layout = lines[i:i + SIZE]
        i += SIZE

        while not lines[i].strip():
            i += 1

        maze = lines[i:i + SIZE]
        i += SIZE
        rooms[name] = (layout, maze)
    return rooms

def get_doors():
    return [(0, MIDDLE), (MIDDLE, SIZE - 1), (SIZE - 1, MIDDLE), (MIDDLE, 0)]

def mundane_distances(maze):
    doors = get_doors()
    result = [[float("inf")] * 4 for _ in range(4)]

    for start in range(4):
        sr, sc = doors[start]
        distances = [[-1] * SIZE for _ in range(SIZE)]
        distances[sr][sc] = 0
        queue = [(sr, sc)]

        for r, c in queue:
            for dr, dc in DIRECTIONS:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < SIZE and 0 <= nc < SIZE:
                    if maze[nr][nc] == "." and distances[nr][nc] == -1:
                        distances[nr][nc] = distances[r][c] + 1
                        queue.append((nr, nc))

        for end in range(4):
            er, ec = doors[end]
            if distances[er][ec] != -1:
                result[start][end] = distances[er][ec]
    return result

def get_node(r, c, direction):
    return (r * SIZE + c) * 4 + direction

def recursive_distances(layout, room_distances):
    total = SIZE * SIZE * 4
    graph = [[] for _ in range(total)]

    for r in range(SIZE):
        for c in range(SIZE):
            distances = room_distances[layout[r][c]]

            for a in range(4):
                for b in range(4):
                    if a != b and distances[a][b] != float("inf"):
                        graph[get_node(r, c, a)].append((get_node(r, c, b), distances[a][b]))

            if c + 1 < SIZE:
                graph[get_node(r, c, 1)].append((get_node(r, c + 1, 3), 1))
                graph[get_node(r, c + 1, 3)].append((get_node(r, c, 1), 1))

            if r + 1 < SIZE:
                graph[get_node(r, c, 2)].append((get_node(r + 1, c, 0), 1))
                graph[get_node(r + 1, c, 0)].append((get_node(r, c, 2), 1))

    outside = [get_node(0, MIDDLE, 0),
               get_node(MIDDLE, SIZE - 1, 1),
               get_node(SIZE - 1, MIDDLE, 2),
               get_node(MIDDLE, 0, 3)]
    
    result = [[float("inf")] * 4 for _ in range(4)]

    for start in range(4):
        distances = [float("inf")] * total
        distances[outside[start]] = 0
        queue = [(0, outside[start])]

        while queue:
            distance, current = heapq.heappop(queue)

            if distance != distances[current]:
                continue

            for neighbor, cost in graph[current]:
                new_distance = distance + cost

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    heapq.heappush(queue, (new_distance, neighbor))

        for end in range(4):
            result[start][end] = distances[outside[end]]
    return result

def solve():
    rooms = read_rooms()
    distances = {}

    for name, (layout, maze) in rooms.items():
        distances[name] = mundane_distances(maze)

    for step in range(8):
        new_distances = {}

        for name, (layout, maze) in rooms.items():
            new_distances[name] = recursive_distances(layout, distances)
        distances = new_distances
        print("Expansion", step + 1, "completed")

    answer = distances["T"][3][1]
    print("Answer:", answer)
solve()