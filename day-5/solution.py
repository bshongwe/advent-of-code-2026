"""
Advent of Code 2026 - Day 5: Rhythmic Factory
"""

def press(value, button):
    """
    Apply one button press to the displayed value and return the new value
    """
    if button == 'oct':
        return int(oct(value)[2:])

    if button == 'bksp':
        text = str(value)
        return int(text[:-1]) if len(text) > 1 else 0

    if button.startswith('*'):
        return value * int(button[1:])

    if button.startswith('/'):
        return value // int(button[1:])

    if '->' in button:
        old, new = button.split('->')
        return int(str(value).replace(old, new))

    # Plain number button: append it (0 is replaced instead of appended to)
    if value == 0:
        return int(button)
    return int(str(value) + button)


def solve_microwave(filename, max_presses=3):
    """
    Find every number reachable with at most max_presses button presses
    and return their sum
    """
    with open(filename, 'r') as f:
        text = f.read()

    # Buttons look like [9] [*9] [/2] [1->9] [oct] [bksp]
    buttons = [b.strip('[]') for b in text.split()]
    print(f"Buttons: {buttons}")

    # Start with the screen showing 0
    reachable = {0}
    frontier = {0}

    for step in range(1, max_presses + 1):
        next_frontier = set()

        for value in frontier:
            for button in buttons:
                result = press(value, button)
                if result not in reachable:
                    next_frontier.add(result)

        reachable |= next_frontier
        frontier = next_frontier
        print(f"After {step} press(es): {len(reachable)} distinct numbers")

    return sum(reachable)


# Run solution
result = solve_microwave('solution.csv')
print(f"\nSum of Reachable Numbers: {result}")