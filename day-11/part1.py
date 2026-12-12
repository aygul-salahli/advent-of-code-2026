from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    instructions = f.readlines()

acc = 2026

for line in instructions:
    line = line.strip()

    if not line:
        continue

    parts = line.split(" if ")
    instruction = parts[0]

    if len(parts) == 2:
        condition = parts[1].split()
        operator = condition[1]
        number = int(condition[2])

        if operator == "<" and not acc < number:
            continue

        if operator == ">" and not acc > number:
            continue

    operation = instruction.split(" = ")[1].split()

    if operation[0] == "acc":
        acc = acc + int(operation[2])
    else:
        acc = int(operation[0]) - acc
print("Answer:", acc)
