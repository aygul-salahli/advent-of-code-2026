from collections import Counter
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

order = "roygbv"

with open(input_file) as f:
    program = f.read().strip()

def way(program):
    counts = Counter(program)
    pos, total = 0, 0
    for k in range(6):
        c = order[(0 - k) % 6]
        n = counts[c]
        if n:
            total += ((order.index(c) - pos) % 6 or 6) + 6 * (n - 1)
            pos = order.index(c)
    return total
print(way(program))