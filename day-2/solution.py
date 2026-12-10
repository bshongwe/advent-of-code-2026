"""
Advent of Code 2026 - Day 2: Fulminating Farmland
"""

def solve_robot_distance(filename):
    """
    Calculate the total distance the robot travels following the program
    """
    with open(filename, 'r') as f:
        program = f.read().strip()

    # Waypoints repeat in this pattern; each color's position is its index
    pattern = 'roygbv'
    cycle_length = len(pattern)

    # Robot starts at a red waypoint (index 0)
    current = 0
    total_distance = 0

    for step, color in enumerate(program, 1):
        target = pattern.index(color)

        # Distance to the next waypoint of the target color (a full loop if same color)
        distance = (target - current) % cycle_length
        if distance == 0:
            distance = cycle_length

        total_distance += distance
        current = target

    print(f"Program length: {len(program)} instructions")
    return total_distance


# Run solution
result = solve_robot_distance('solution.csv')
print(f"\nTotal Distance: {result}")