import fileinput
from itertools import permutations
from collections import Counter


COLORS = 'roygbv'
LOOKUP = COLORS * 2


def compute_dist(tape):
    dist = 0
    cur = 0
    for c in tape:
        step = LOOKUP[cur:].index(c)
        if step == 0:
            step = 6

        dist += step
        cur = (cur + step) % len(COLORS)

    return dist


# Read problem input.
PROGRAM = list(fileinput.input())[0].strip()

# Solve part 1.
print("Part 1:", compute_dist(PROGRAM))

# Solve part 2.
count = Counter(PROGRAM)
best = 0

# Intuition: the longest path will always group the same waypoints
# together because that maximizes the number of times distance 6
# is summed repeatedly. This search space is small enough to just
# try all orderings of these groups.
#
# After actually reasoning this through, we can solve for `rvbgyo` being
# the best because we start at waypoint `r` and then want to maximize
# the distance of the "jump" when we swap to another waypoint, which
# is 5 when going in reverse order (thus `r`, then `oygbv` reversed).
for perm in permutations(COLORS, len(COLORS)):
    program = ''
    for p in perm:
        program += p * count[p]

    print(program, compute_dist(program))
    best = max(best, compute_dist(program))

print("Part 2:", best)
