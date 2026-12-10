from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

with open(input_file, "r") as f:
    lines = [line.strip() for line in f if line.strip()]

locations = {}
rules = []

for line in lines:
    parts = line.split()
    name = parts[0]

    if parts[1] == "at":
        x, y = map(int, parts[3].split(","))
        locations[name] = (x, y)


    elif parts[2] == "between":
        first = parts[3]
        second = parts[5]
        rules.append(("between", name, first, second))

    elif parts[3] == "from":
        dx, dy = map(int, parts[2].split(","))
        reference = parts[4]
        rules.append(("offset", name, dx, dy, reference))

changed = True

while changed:
    changed = False

    for rule in rules:
        if rule[0] == "offset":
            _, name, dx, dy, reference = rule

            if name not in locations and reference in locations:
                x = locations[reference][0] + dx
                y = locations[reference][1] + dy

                locations[name] = (x, y)
                changed = True

        elif rule[0] == "between":
            _, name, first, second = rule
            if name not in locations and first in locations and second in locations:
                x = (locations[first][0] + locations[second][0]) // 2
                y = (locations[first][1] + locations[second][1]) // 2
                locations[name] = (x, y)
                changed = True

print("SHOVEL exists:", "SHOVEL" in locations)
print("Known locations:", len(locations))

if "SHOVEL" in locations:
    print("SHOVEL:", locations["SHOVEL"])
else:
    print("SHOVEL coordinates could not be calculated.")
