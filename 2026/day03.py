import fileinput
from itertools import combinations


def is_square(trees, a, b):
    """
    Do points a, b form the top edge of a square?
    """
    if a not in trees:
        return False
    if b not in trees:
        return False

    dx = b[0] - a[0]
    dy = b[1] - a[1]

    c = (a[0] - dy, a[1] + dx)
    d = (c[0] + dx, c[1] + dy)

    if c not in trees:
        return False
    if d not in trees:
        return False

    return True


# Read problem input.
TREES = set()
for y, line in enumerate(fileinput.input()):
    for x, c in enumerate(line.strip()):
        if c == '#':
            TREES.add((x, y))


# Solve problem.
part_1 = 0
part_2 = 0

for a, b in combinations(TREES, 2):
    if b[0] < a[0]:
        continue

    if is_square(TREES, a, b):
        if b[0] == a[0]:
            part_1 += 1

        # Don't double-count cases where (a, b) is forming
        # forming the left edge of a grid-aligned square.
        if a[1] != b[1]:
            part_2 += 1

print("Part 1:", part_1)
print("Part 2:", part_2)

