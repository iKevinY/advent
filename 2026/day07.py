import fileinput
import z3  # yes, it's a z3 day!


VARS = {}
s = z3.Solver()


def get_or_create(n):
    nx = n + '_x'
    ny = n + '_y'
    if nx in VARS and ny in VARS:
        return VARS[nx], VARS[ny]

    VARS[nx] = z3.Real(nx)
    VARS[ny] = z3.Real(ny)
    return VARS[nx], VARS[ny]


# Parse problem input and inject equations into z3 solver.
for line in fileinput.input():
    line = line.strip()
    ent, loc = line.split(' is ')
    if loc.startswith('at '):
        a, b = loc[2:].split(',')

        nx, ny = get_or_create(ent)
        s.add(nx == int(a))
        s.add(ny == int(b))


    elif loc.startswith('between '):
        a, b = loc[len('between '):].split(' and ')

        ax, ay = get_or_create(a)
        bx, by = get_or_create(ent)
        cx, cy = get_or_create(b)

        s.add(bx - ax == cx - bx)
        s.add(by - ay == cy - by)

    elif 'from' in loc:
        coord, _, other = loc.split()
        dx, dy = [int(x) for x in coord.split(',')]

        ax, ay = get_or_create(other)
        bx, by = get_or_create(ent)

        s.add(ax + dx == bx)
        s.add(ay + dy == by)


assert s.check() == z3.sat
m = s.model()

sx, sy = get_or_create('SHOVEL')
print("Part 1:", "{},{}".format(m.evaluate(sx), m.evaluate(sy)))

x, y = get_or_create('X')
print("Part 2:", "{},{}".format(m.evaluate(x), m.evaluate(y)))

