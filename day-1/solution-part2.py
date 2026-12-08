"""
Advent of Code 2026 - Day 1: Dusty Shed (Part 2)
"""

from collections import Counter


def solve_least_common_ids(filename):
    """
    Find the three least common IDs in the input and multiply them together.
    """
    with open(filename, "r") as f:
        lines = [line.rstrip("\n") for line in f.readlines()]

    # Skip any empty lines and convert IDs to integers.
    ids = [int(line.strip()) for line in lines if line.strip()]

    # Count how many times each ID appears.
    counts = Counter(ids)

    # most_common() sorts from most to least common, so the last 3 are the least common.
    bottom_three = counts.most_common()[-3:]

    # Multiply the three IDs together.
    result = 1
    for rank, (id_value, count) in enumerate(bottom_three, 1):
        print(f"Rank {rank}: ID {id_value} appears {count} times")
        result *= id_value

    ids_only = [id_value for id_value, _ in bottom_three]
    print(f"\n{' x '.join(map(str, ids_only))} = {result}")
    return result


# Run solution
result = solve_least_common_ids("solution.csv")
print(f"\nFinal Answer: {result}")
