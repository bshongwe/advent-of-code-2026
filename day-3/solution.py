"""
Advent of Code 2026 - Day 3: Foggy Forest
"""

def solve_count_squares(filename):
    """
    Count the number of grid-aligned squares whose four corners are all trees
    """
    with open(filename, 'r') as f:
        grid = [line.rstrip('\n') for line in f.readlines() if line.strip()]

    rows = len(grid)
    cols = max(len(line) for line in grid)

    # Store tree positions in a set for fast lookup
    trees = set()
    for r, line in enumerate(grid):
        for c, ch in enumerate(line):
            if ch == '#':
                trees.add((r, c))

    square_count = 0

    # Treat each tree as the top-left corner of a potential square
    for (r, c) in trees:
        # Try every possible side length that fits inside the grid
        for k in range(1, min(rows - r, cols - c)):
            if ((r, c + k) in trees and
                (r + k, c) in trees and
                (r + k, c + k) in trees):
                square_count += 1

    print(f"Map size: {rows} x {cols}")
    print(f"Number of trees: {len(trees)}")
    return square_count


# Run solution
result = solve_count_squares('solution.csv')
print(f"\nTotal Squares: {result}")