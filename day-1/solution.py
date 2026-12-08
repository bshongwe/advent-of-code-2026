"""
Advent of Code 2026 - Day 1: Dusty Shed
"""

from collections import Counter


def solve_top_three_ids(filename):
    """
    Find the three most common IDs in the input and multiply them together.
    """
    with open(filename, "r") as f:
        lines = [line.rstrip("\n") for line in f.readlines()]

    # Skip any empty lines and convert IDs to integers.
    ids = [int(line.strip()) for line in lines if line.strip()]

    # Count how many times each ID appears.
    counts = Counter(ids)

    # Get the three most common IDs.
    top_three = counts.most_common(3)

    # Multiply the three IDs together.
    result = 1
    for rank, (id_value, count) in enumerate(top_three, 1):
        print(f"Rank {rank}: ID {id_value} appears {count} times")
        result *= id_value

    ids_only = [id_value for id_value, _ in top_three]
    print(f"\n{' x '.join(map(str, ids_only))} = {result}")
    return result


# Run solution
result = solve_top_three_ids("solution.csv")
print(f"\nFinal Answer: {result}")
