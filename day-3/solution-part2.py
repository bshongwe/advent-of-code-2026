"""
Advent of Code 2026 - Day 3: Foggy Forest (Part 2)
"""

def solve_count_rotated_squares(filename):
    """
    Count the number of squares (at any rotation) whose four corners are all trees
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

    tree_list = list(trees)
    total_hits = 0

    # Treat every ordered pair of trees (A, B) as one edge of a potential square
    for (ar, ac) in tree_list:
        for (br, bc) in tree_list:
            if (ar, ac) == (br, bc):
                continue

            # Edge vector from A to B
            dr, dc = br - ar, bc - ac

            # Rotate the edge vector by 90 degrees to find the other two corners
            cr, cc = br - dc, bc + dr
            er, ec = ar - dc, ac + dr

            if (cr, cc) in trees and (er, ec) in trees:
                total_hits += 1

    # Each square is found 4 times (once for each of its 4 edges)
    square_count = total_hits // 4

    print(f"Map size: {rows} x {cols}")
    print(f"Number of trees: {len(trees)}")
    return square_count


# Run solution
result = solve_count_rotated_squares('solution.csv')
print(f"\nTotal Squares (with rotation): {result}")