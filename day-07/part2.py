from pathlib import Path
import sympy as sp

input_file = Path(__file__).parent / "input.txt"

locations = {}
rules = []
names = set()

with open(input_file, "r") as f:
    lines = f.readlines()

for line in lines:
    parts = line.split()

    if len(parts) < 4:
        continue

    name = parts[0]
    names.add(name)

    if parts[2] == "at":
        x, y = map(int, parts[3].split(","))
        locations[name] = (x, y)

    elif parts[2] == "between":
        first = parts[3]
        second = parts[5]

        names.add(first)
        names.add(second)
        rules.append(("between", name, first, second))

    elif parts[3] == "from":
        dx, dy = map(int, parts[2].split(","))
        reference = parts[4]
        names.add(reference)
        rules.append(("offset", name, dx, dy, reference))

names = sorted(names)
index = {name: i for i, name in enumerate(names)}
equations = []

for name, (x, y) in locations.items():
    equations.append(({name:1}, x, y))

for rule in rules:
    if rule[0] == "offset":
        _, name, dx, dy, reference = rule
        equations.append(({name:1, reference: -1}, dx, dy))

    elif rule[0] == "between":
        _, name, first, second = rule
        equations.append(({name: 2, first: -1, second: -1}, 0, 0))

def solve_axis(axis):
    A = sp.zeros(len(equations), len(names))
    B = sp.zeros(len(equations), 1)

    for row, (coefficients, x, y) in enumerate(equations):

        for name, coefficient in coefficients.items():
            A[row, index[name]] += coefficient

        B[row] = x if axis == 0 else y

    solution, parameters = A.gauss_jordan_solve(B)

    return solution[index["X"]]

x = solve_axis(0)
y = solve_axis(1)

print("X coordinates:", x, y)
print(f"Answer: {x},{y}")