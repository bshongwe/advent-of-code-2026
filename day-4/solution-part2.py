"""
Advent of Code 2026 - Day 4: Perilous Pier (Part 2)
"""

def min_instructions(barcode):
    """
    Find the smallest period p such that the barcode can be produced by
    repeating a p-length instruction list (? matches any color)
    """
    n = len(barcode)

    # Positions of every readable (non-?) color
    known = [(i, ch) for i, ch in enumerate(barcode) if ch != '?']

    # A fully illegible barcode needs just one instruction
    if not known:
        return 1

    # Any period larger than the last known index is always valid
    last_known_index = known[-1][0]

    for period in range(1, last_known_index + 2):
        required = [None] * period
        valid = True

        for i, ch in known:
            slot = i % period
            if required[slot] is None:
                required[slot] = ch
            elif required[slot] != ch:
                valid = False
                break

        if valid:
            return period

    # Safety net: this line is always reachable, so the function never returns None
    return last_known_index + 1


def solve_giant_barcode(filename):
    """
    Remove all newlines to form one giant barcode, then find the fewest
    instructions required to reprint it
    """
    with open(filename, 'r') as f:
        barcode = ''.join(line.strip() for line in f.readlines())

    if not barcode:
        raise ValueError(f"{filename} is empty, check that it contains your puzzle input")

    print(f"Giant barcode length: {len(barcode)}")
    return min_instructions(barcode)


# Run solution
result = solve_giant_barcode('solution.csv')
print(f"\nFewest Instructions: {result}")