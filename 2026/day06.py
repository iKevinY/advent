import fileinput
from collections import deque, defaultdict

from utils import rotated


# Read problem input.
GRAPH = defaultdict(set)
for line in fileinput.input():
    a, rest = line.strip().split('-')
    for b in rest.split(','):
        GRAPH[a].add(b)
        GRAPH[b].add(a)


# The corners of the graph are the nodes with degree 2.
CORNERS = []
for n in GRAPH:
    if len(GRAPH[n]) == 2:
        CORNERS.append(n)


# We will use a BFS to map the distance from all corners to
# each other node in the graph. Because the puzzle input is
# implied to be a perfect square with odd side length, the
# exact centre will be the single node that is equidistant
# from all four of our corners.
def bfs(n):
    horizon = deque([(n, 0)])
    seen = {}
    while horizon:
        p, dist = horizon.popleft()
        if p in seen:
            continue
        seen[p] = dist
        for m in GRAPH[p]:
            horizon.append((m, dist + 1))

    return seen

corner_dists = defaultdict(set)
for corner in CORNERS:
    dists = bfs(corner)
    for n, dist in dists.items():
        corner_dists[n].add(dist)

for node, dists in corner_dists.items():
    if len(dists) == 1:
        print("Path 1:", node)


# For part 2, we need to transform the "amorphous" graph into a proper
# 2D matrix. My approach was to arbitrarily pick one of the corners as
# our "top-left". Then arbitarily pick one of the other corners that
# *isn't* the one diagonal to it and assign it as the top-right. (We
# can infer this from the BFS distances from the top-left node).
a = CORNERS[0]
b = min(CORNERS[1:], key=lambda c: bfs(a)[c])

# If we do a BFS from the top-left node to the top-right node keeping
# track of the path leading to each node in the search, this will
# construct exactly the top "row" of the matrix (since it must be
# the shortest path in the graph from A to B).
MATRIX = []
SEEN_MATRIX = set()

def bfs2(n, goal):
    horizon = deque([(n, [])])
    seen = {}
    while horizon:
        p, path = horizon.popleft()
        if p in seen:
            continue

        new_path = path + [p]
        seen[p] = new_path

        if p == goal:
            return new_path

        for m in GRAPH[p]:
            if m in SEEN_MATRIX:
                continue
            horizon.append((m, new_path))


# To find the next row in the matrix, we do the same BFS, but the "new
# corners" are going to be the nodes directly below A and B. We know
# what these ones are because they are one of two neighbours of A and
# B respectively, but the ones that *do not* appear in the row we just
# assigned as the newest row of the matrix.
def next_corners(row):
    a = row[0]
    b = row[-1]

    for n in GRAPH[a]:
        if n in SEEN_MATRIX or n in row:
            continue
        aa = n

    for n in GRAPH[b]:
        if n in SEEN_MATRIX or n in row:
            continue
        bb = n

    return aa, bb

# Repeat this operation until we have tiled the entire matrix.

while True:
    row = bfs2(a, b)
    SEEN_MATRIX |= set(row)
    MATRIX.append(row)

    if len(MATRIX) == len(row):
        break

    a, b = next_corners(row)

# Then I just printed out the matrix with extra 0s so that it would
# be aligned in the terminal, made my font really small, and then
# manually figured out the coordinate system orientation based on
# where 0001, 0002, and 0003 were, and from there, counted from the
# closest triangulation point to 2026 and did the coordinate math
# by hand. Seemed like a reasonable thing to do at the time...
print("Have fun searching for part 2!")

for row in MATRIX:
    print(' '.join(f"{n:04d}" for n in [int(x) for x in row]))

