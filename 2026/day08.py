import fileinput


# Read problem input.
for i, line in enumerate(fileinput.input()):
    if i == 0:
        SEED = line.strip().split()[-1]
    elif i == 1:
        START = int(line.split()[-1])
    elif i == 2:
        LENGTH = int(line.split()[-1])


def rev(seed, n):
    """
    Recursively invert the "folding" done by the password
    extension algorithm to eventually figure out which
    position in the seed the n-th letter will be.
    """
    if n < len(seed):
        return seed[n]

    delta = n - len(seed)

    flips = 0
    i = 1
    dist = 0
    while dist <= delta:
        dist += i
        i += 1
        flips += 1

    new_n = (flips - 1) - (delta - dist) - 1
    return rev(seed, new_n)


# Solve parts 1 and 2.
PART_2_DELTA = 100000000000000

print("Part 1:", ''.join(rev(SEED, n) for n in range(START - 1, START + LENGTH - 1)))
print("Part 2:", ''.join(rev(SEED, n) for n in range(START - 1 + PART_2_DELTA, START + LENGTH - 1 + PART_2_DELTA)))
