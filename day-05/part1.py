from pathlib import Path
input_file = Path(__file__).parent / "input.txt"
with open(input_file) as f:
    buttons = [x.strip("[]") for x in f.read().split()]

def press(number, button):
    if button.isdigit():
        return int(str(number) + button) if number != 0 else int(button)

    if button.startswith("*"):
        return number * int(button[1:])

    if button.startswith("/"):
        return number // int(button[1:])

    if button == "oct":
        return int(oct(number)[2:]) if number else 0

    if button == "bksp":
        return number // 10

    if "->" in button:
        a,b = button.split("->")
        return int(str(number).replace(a, b))

reachable = {0}
current = {0}

for a in range(3):
    next_numbers = set()

    for number in current:
        for button in buttons:
            result = press(number, button)
            next_numbers.add(result)

    reachable.update(next_numbers)
    current = next_numbers

answer = sum(reachable)

print("Distinct numbers:", len(reachable))
print("Answer:", answer)