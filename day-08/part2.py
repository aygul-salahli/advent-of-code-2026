from pathlib import Path
from math import isqrt

input_file = Path(__file__).parent / "input.txt"

with open(input_file, "r") as f:
    lines = f.readlines()

seed = lines[0].strip().split(": ")[1]
password_start = int(lines[1].strip().split(": ")[1])
password_length = int(lines[2].strip().split(": ")[1])

password_start += 100000000000000

def get_character(position):
    while position > len(seed):
        value = position - len(seed)
        step = (isqrt(1 + 8 * value) - 1) // 2
        
        if step * (step + 1) // 2 < value:
            step += 1

        previous_length = len(seed) + (step - 1) * step // 2
        offset = position - previous_length
        position = 2 * step - offset

    return seed[position - 1]

password = ""

for i in range(password_length):
    password += get_character(password_start + i)

print("Password:", password)