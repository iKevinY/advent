import fileinput
from itertools import product
from functools import reduce

def press_button(val, button, part_2=False):
    """
    Given a starting `val` and the button pressed, return
    return the value of the display after the button is
    pressed (respecting the "4-digit rule" for part 2).
    """
    if button == 'bksp':
        if val < 10:
            new_val = val
        else:
            new_val = int(str(val)[:-1])
    elif button == 'oct':
        new_val = int(str(oct(val)[2:]))
    elif '->' in button:
        a = int(button[0])
        b = int(button[-1])
        new_val = int(str(val).replace(str(a), str(b)))
    elif '*' in button:
        new_val = int(val * int(button[1:]))
    elif '/' in button:
        new_val = int(val // int(button[1:]))
    else:
        new_val = int(val * 10 + int(button))

    if part_2 and new_val >= 10000:
        return val

    return new_val


# Read problem input.
BUTTONS = []
for line in fileinput.input():
    buttons = line.strip().split(' ')
    for button in buttons:
        BUTTONS.append(button[1:-1])


# Solve part 1.
part_1 = set([0])
for presses in [1, 2, 3]:
    for buttons in product(BUTTONS, repeat=presses):
        part_1.add(reduce(press_button, buttons, 0))

print("Part 1:", sum(part_1))


# Solve part 2.
part_2 = set()
horizon = [0]
while horizon:
    val = horizon.pop()

    if val in part_2:
        continue
    part_2.add(val)

    for b in BUTTONS:
        horizon.append(press_button(val, b, part_2=True))

print("Part 2:", sum(part_2))
