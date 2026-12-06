from pathlib import Path
input_file = Path(__file__).parent / "input.txt"

with open(input_file, "r") as f:
    barcodes = [line.strip() for line in f if line.strip()]

def find_min_pattern_length(barcode):
    n = len(barcode)
    for k in range(1, n + 1):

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
        # İlk uyğun k ən qısa pattern-dir
        if valid:
            return k


total = 0

for barcode in barcodes:
    minimum = find_min_pattern_length(barcode)
    total += minimum

print("Total:", total)
