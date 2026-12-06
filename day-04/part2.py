import pathlib
input_file = pathlib.Path(__file__).parent / "input.txt"

with open(input_file, "r") as f:
    barcodes = ''.join(f.read().split())

def min_instructions(barcode):
    n = len(barcode)

    for k in range(1, n+1):
        pattern = [None] * k
        valid = True

        for i, color in enumerate(barcode):
            if color == "?":
                continue  
              
            position = i % k

            if pattern[position] is None:
                pattern[position] = color

            elif pattern[position] != color:
                valid = False
                break

        if valid:
            return k

minimum = min_instructions(barcodes)
print("Minimum instructions:", minimum)