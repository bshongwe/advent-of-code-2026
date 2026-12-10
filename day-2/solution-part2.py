"""
Advent of Code 2026 - Day 2: Fulminating Farmland (Part 2)
"""

from collections import Counter


def solve_rearranged_robot_distance(filename):
    """
    Rearrange the program so each instruction moves the robot as far as possible,
    then calculate the total distance traveled
    """
    with open(filename, 'r') as f:
        program = f.read().strip()

    # Waypoints repeat in this pattern; each color's position is its index
    pattern = 'roygbv'
    cycle_length = len(pattern)

    # Count how many instructions of each color are available
    remaining = Counter(program)

    # Robot starts at a red waypoint (index 0)
    current = 0
    total_distance = 0
    rearranged = []

    for _ in range(len(program)):
        # Try the longest distances first: 6, 5, 4, 3, 2, 1
        for distance in range(cycle_length, 0, -1):
            target = (current + distance) % cycle_length
            color = pattern[target]

            if remaining[color] > 0:
                remaining[color] -= 1
                total_distance += distance
                rearranged.append(color)
                current = target
                break

    print(f"Program length: {len(program)} instructions")
    if len(rearranged) <= 50:
        print(f"Rearranged program: {''.join(rearranged)}")

    return total_distance


# Run solution
result = solve_rearranged_robot_distance('solution.csv')
print(f"\nTotal Distance: {result}")