import fileinput
import heapq
import copy
from collections import deque

from utils import mul, Point, DIRS_4


def find_goal(board, start):
    """For a given board and start point, return the goal position (BFS)."""
    horizon = deque([(start, 0)])
    seen = set()

    while horizon:
        p, dist = horizon.popleft()
        if board[p] == 'S':
            return p

        if p in seen:
            continue

        seen.add(p)

        for np in p.neighbours():
            if board.get(np) == '.' or board.get(np) == 'S':
                horizon.append((np, dist + 1))


def a_star(board, starts):
    """
    Given a list of boards and starting points, return the length of the shortest
    set of instructions to have all robots in `start` reach their goals.
    """
    def heuristic(robots, goals):
        # The sum of all robots' distances to the goal is *not* an admissible heuristic.
        return max(r.dist_manhattan(g) for r, g in zip(robots, goals))

    horizon = [(0, 0, tuple(starts))]

    seen = set()
    goals = []

    for s in starts:
        goals.append(find_goal(board, s))

    goals = tuple(goals)

    cost_so_far = {}
    cost_so_far[tuple(starts)] = 0
    came_from = {}

    while horizon:
        priority, dist, robots = heapq.heappop(horizon)

        if robots == goals:
            return dist

        if robots in seen:
            continue

        seen.add(robots)

        for d in DIRS_4:
            next_state = []
            for r in robots:
                np = r + d
                if board.get(np) != '.' and board.get(np) != 'S':
                    np = r

                next_state.append(np)

            ns = tuple(next_state)

            new_cost = cost_so_far[robots] + 1
            if ns not in cost_so_far or new_cost < cost_so_far[ns]:
                cost_so_far[ns] = new_cost
                priority = new_cost + heuristic(ns, goals)
                came_from[ns] = robots
                heapq.heappush(horizon, (priority, new_cost, ns))

    return 1e6

# Parse problem input.
BOARDS = []
board = {}
y = 0
for line in fileinput.input():
    if not line.strip():
        BOARDS.append(board)
        board = {}
        y = 0
    else:
        for x, c in enumerate(line):
            board[Point(x, y)] = c
        y += 1

BOARDS.append(board)


def solve(board, part_2=False):
    board = copy.deepcopy(board)

    starts = []
    for pos in board:
        if board[pos] == '@':
            starts.append(pos)
            board[pos] = '.'

    if part_2:
        return a_star(board, starts)
    else:
        return sum(a_star(board, [s]) for s in starts)

print("Part 1:", mul(solve(board) for board in BOARDS))
print("Part 2:", mul(solve(board, part_2=True) for board in BOARDS))
