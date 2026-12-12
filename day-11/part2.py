
from pathlib import Path

def merge(intervals):
    intervals.sort()
    result = []

    for start, end in intervals:
        if not result or start > result[-1][1] + 1:
            result.append([start, end])
        else:
            result[-1][1] = max(result[-1][1], end)

    return result

def solve():
    input_file = Path(__file__).parent / "input.txt"
    with open(input_file, "r") as file:
        lines = [line.strip() for line in file if line.strip()]
    possible = [[2026, 2026]]

    for line in reversed(lines):
        parts = line.split(" if ")
        operation = parts[0].split(" = ", 1)[1].strip()
        condition = None

        if len(parts) > 1:
            condition = parts[1].split()
        new_possible = []

        for start, end in possible:
            if operation.startswith("acc + "):
                x = int(operation[len("acc + "):])
                changed = [start - x, end - x]

            else:
                x = int(operation.split(" - ", 1)[0])
                changed = [x - end, x - start]

            if condition is None:
                new_possible.append(changed)
                continue

            sign = condition[1]
            limit = int(condition[2])

            if sign == "<":
                true_min = float("-inf")
                true_max = limit - 1
                false_min = limit
                false_max = float("inf")

            else:
                true_min = limit + 1
                true_max = float("inf")
                false_min = float("-inf")
                false_max = limit

            a = max(changed[0], true_min)
            b = min(changed[1], true_max)

            if a <= b:
                new_possible.append([a, b])

            a = max(start, false_min)
            b = min(end, false_max)

            if a <= b:
                new_possible.append([a, b])

        possible = merge(new_possible)

    answer = sum(end - start + 1 for start, end in possible)
    print("Answer:", answer)
solve()