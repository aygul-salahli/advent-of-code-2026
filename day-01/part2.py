from collections import Counter
from math import prod
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

with open(input_file) as f:
    ids = [line.strip() for line in f if line.strip()]

counts = Counter(ids)

bottom3 = counts.most_common()[-3:]

print(bottom3)
print(prod(int(i) for i, _ in bottom3))