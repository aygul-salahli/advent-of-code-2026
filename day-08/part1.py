from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

with open(input_file, "r") as f:
    lines = f.readlines()

seed = lines[0].strip().split(": ")[1]
password_start = int(lines[1].strip().split(": ")[1])
password_length = int(lines[2].strip().split(": ")[1])

text = seed
step = 1

while len(text) < password_start + password_length -1:
    part = text[step - 1:step - 1 + step]
    text += part[::-1]
    step += 1
password = text[password_start - 1:password_start - 1 + password_length]
print("Password:", password)

