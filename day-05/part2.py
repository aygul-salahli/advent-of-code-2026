from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

with open(input_file) as f:
    buttons = [x.strip("[]") for x in f.read().split()]

def press(number, button):
    if button.isdigit():
        return int(str(number) + button) if number !=0 else int(button)

    elif button.startswith("*"):
        return number * int(button[1:])

    elif button.startswith("/"):
        return number // int(button[1:])

    elif button == "oct":
        return int(oct(number)[2:]) if number else 0

    elif button == "bksp":
        return number // 10

    elif "->" in button:
        a,b = button.split("->")
        return int(str(number).replace(a, b))

    return number

    return result if result <= 9999 else number

visited = {0}
queue = [0]

while queue:
    number = queue.pop(0)

    for button in buttons:
        new_number = press(number, button)
        if new_number not in visited:
            visited.add(new_number)
            queue.append(new_number)

answer = sum(visited)

print("Reachable numbers:", len(visited))
print("Answer:", answer)
