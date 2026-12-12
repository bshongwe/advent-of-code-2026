"""
Advent of Code 2026 - Day 4: Perilous Pier
"""

def min_instructions(barcode):
    """
    Find the smallest period p such that the barcode can be produced by
    repeating a p-length instruction list (? matches any color)
    """
    n = len(barcode)

    for period in range(1, n + 1):
        valid = True

        # For each position in the instruction list, track the color it must be
        for start in range(period):
            required = None

            for i in range(start, n, period):
                ch = barcode[i]
                if ch == '?':
                    continue
                if required is None:
                    required = ch
                elif required != ch:
                    valid = False
                    break

            if not valid:
                break

        if valid:
            return period

    return n


def solve_barcodes(filename):
    """
    Calculate the total number of instructions needed to reprint every barcode
    """
    with open(filename, 'r') as f:
        barcodes = [line.strip() for line in f.readlines() if line.strip()]

    total = 0

    for idx, barcode in enumerate(barcodes, 1):
        cost = min_instructions(barcode)
        if len(barcodes) <= 20:
            print(f"Barcode {idx}: {barcode} -> {cost}")
        total += cost

    print(f"\nNumber of barcodes: {len(barcodes)}")
    return total


# Run solution
result = solve_barcodes('solution.csv')
print(f"Total Instructions: {result}")