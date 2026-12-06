from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
colors = "roygbv"

def total_distance(program):
    pos = 0         
    total = 0
    for ch in program:
        target = colors.index(ch)
        step = (target - pos) % 6 or 6
        total += step
        pos = target
    return total

with open(input_file) as f:
    program = f.read().strip()

print(total_distance(program))