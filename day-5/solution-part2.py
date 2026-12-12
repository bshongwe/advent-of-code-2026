"""
Advent of Code 2026 - Day 5: Rhythmic Factory (Part 2)
"""

MAX_VALUE = 9999  # The screen can only display four digits


def press(value, button):
    """
    Apply one button press to the displayed value and return the new value
    (a press that would exceed four digits does nothing)
    """
    if button == 'oct':
        result = int(oct(value)[2:])

    elif button == 'bksp':
        text = str(value)
        result = int(text[:-1]) if len(text) > 1 else 0

    elif button.startswith('*'):
        result = value * int(button[1:])

    elif button.startswith('/'):
        result = value // int(button[1:])

    elif '->' in button:
        old, new = button.split('->')
        result = int(str(value).replace(old, new))

    # Plain number button: append it (0 is replaced instead of appended to)
    elif value == 0:
        result = int(button)
    else:
        result = int(str(value) + button)

    # Safety feature: the button does nothing if it would exceed four digits
    if result > MAX_VALUE:
        return value
    return result


def solve_microwave(filename):
    """
    Find every number reachable with any number of button presses
    and return their sum
    """
    with open(filename, 'r') as f:
        text = f.read()

    # Buttons look like [9] [*9] [/2] [1->9] [oct] [bksp]
    buttons = [b.strip('[]') for b in text.split()]
    print(f"Buttons: {buttons}")

    # Start with the screen showing 0, then keep expanding until nothing new appears
    reachable = {0}
    frontier = {0}
    rounds = 0

    while frontier:
        next_frontier = set()

        for value in frontier:
            for button in buttons:
                result = press(value, button)
                if result not in reachable:
                    next_frontier.add(result)

        reachable |= next_frontier
        frontier = next_frontier
        rounds += 1

    print(f"Search finished after {rounds} rounds")
    print(f"Distinct reachable numbers: {len(reachable)}")
    return sum(reachable)


# Run solution
result = solve_microwave('solution.csv')
print(f"\nSum of Reachable Numbers: {result}")