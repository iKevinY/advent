# WARNING: THIS USES eval() TO SOLVE PART 1 BECAUSE I DID THAT WHEN GOING FAST.
# PLEASE CONFIRM YOU ARE NOT PIPING ANYTHING DANGEROUS IN BEFORE RUNNING.
import sys
import fileinput


def merge_intervals(intervals):
    """
    Merge intervals such that adjacent intervals are also merged.
      [1, 5], [2, 8] => [1, 8]
      [1, 2], [3, 3] => [1, 3]
    """
    intervals = sorted(intervals)
    merged = [list(intervals[0])]
    for lo, hi in intervals[1:]:
        last_hi = merged[-1][1]

        if lo <= last_hi + 1:
            merged[-1][1] = max(last_hi, hi)
        else:
            merged.append([lo, hi])

    return merged


def part_1(instructions):
    acc = 2026
    for line in instructions:
        _, eq = line.split(' = ')
        if "if" in line:
            eq, cond = eq.split(' if ')
            eq.replace('acc', str(acc))
            cond.replace('acc', str(acc))
            if eval(cond) is True:
                acc = eval(eq)
        else:
            eq.replace('acc', str(acc))
            acc = eval(eq)

    return acc


def part_2(instructions):
    """
    The intuition here is to work backwards through the instruction
    list to figure out which values, when the equations are reversed,
    would result in the initial input that we want.

    On average, for a conditional we could double the set of values,
    so this quickly becomes intractable if we just store a raw list
    of values. Therefore, we must be more clever and operate on
    intervals of valid values, merging them when possible.
    """
    inputs = [(2026, 2026)]

    for i, line in enumerate(reversed(instructions)):
        new_inputs = []

        # Silly instruction parsing.
        _, eq = line.split(' = ')
        if "if" in line:
            eq, cond = eq.split(' if ')
        else:
            cond = None

        a, op, b = eq.split()
        if a == 'acc':
            b = int(b)
        else:
            a = int(a)

        cond_sign = None
        cond_val = None
        if cond:
            _, cond_sign, cond_val = cond.split()
            cond_val = int(cond_val)

        for lo, hi in inputs:
            # This is the theoretical new interval that would directly map
            # to the (lo, hi) interval (ignoring conditions).
            if op == '+':
                theory = (lo - b, hi - b)
            else:
                theory = (a - hi, a - lo)

            # If no conditions, we just shift the interval completely. Simple.
            if not cond:
                new_inputs.append(theory)

            # Otherwise we need to do some thinking.
            else:
                lot, hit = theory

                if cond_sign == '<':
                    # If the lo value of the incoming interval is greater
                    # than the value in the `<` condition, the entire
                    # interval ignores the condition, so we know we know
                    # the entire intervals passes through this particular
                    # instruction completely "untouched".
                    if lo >= cond_val:
                        new_inputs.append((lo, hi))

                    # Likewise, if the hi value falls below the condition,
                    # then the interval is completely dropped (we can't
                    # "carry it over directly" because we are falling into
                    # the threotical mapping instead).
                    elif hi < cond_val:
                        pass

                    # Otherwise, slice the interval and take the relevant part.
                    else:
                        new_inputs.append((cond_val, hi))


                    # Similar logic above; if the hi value of the theoretical
                    # new interval is below the value in the condition, it's
                    # a perfect match to add in this completely new interval.
                    if hit < cond_val:
                        new_inputs.append(theory)

                    # On the other side, the whole new input interval could
                    # never be mapped.
                    elif cond_val <= lot:
                        pass

                    # Otherwise, slice it.
                    else:
                        new_inputs.append((lot, cond_val - 1))


                # Mirror this logical for the ">" condition.
                else:
                    if hi <= cond_val:
                        new_inputs.append((lo, hi))
                    elif lo > cond_val:
                        pass
                    else:
                        new_inputs.append((lo, cond_val))

                    if lot > cond_val:
                        new_inputs.append(theory)
                    elif cond_val >= hit:
                        pass
                    else:
                        new_inputs.append((cond_val + 1, hit))

        inputs = merge_intervals(new_inputs)

    return sum((hi - lo) + 1 for lo, hi in inputs)


# Parse problem input.
INSTRUCTIONS = [line.strip() for line in fileinput.input()]

# Solve problems.
print("Part 1:", part_1(INSTRUCTIONS))
print("Part 2:", part_2(INSTRUCTIONS))
