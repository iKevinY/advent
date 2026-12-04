import fileinput
import re

from utils import chunks


def solve_barcode(barcode):
    barcode = barcode.replace('?', '.')
    for n in range(1, len(barcode) + 1):
        substring = list(barcode[:n])

        # Optimistically try to resolve all `?`s in the substring
        # by looking ahead in the barcode and "forcing" values.
        for i, c in enumerate(substring):
            if c == '.':
                ii = i
                while ii < len(barcode):
                    if barcode[ii] != '.':
                        substring[i] = barcode[ii]
                        break

                    ii += len(substring)

        substring = ''.join(substring)

        # Treat the substring as a regex and match chunks.
        pat = ''
        for c in substring:
            pat += '[{}.]'.format(c)

        rr = re.compile(pat)
        for c in chunks(barcode, len(substring)):
            c += '.' * (len(substring) - len(c))
            if not re.match(rr, c):
                break

        else:
            return len(substring)

    return len(barcode)

full_barcode = ''
part_1 = 0

for line in fileinput.input():
    barcode = line.strip()
    part_1 += solve_barcode(barcode)
    full_barcode += barcode

print("Part 1:", part_1)
print("Part 2:", solve_barcode(full_barcode))
