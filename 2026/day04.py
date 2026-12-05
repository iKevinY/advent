import fileinput
import re

def solve_barcode(barcode):
    for n in range(1, len(barcode) + 1):
        good = True
        for i in range(n):
            match = barcode[i]
            j = i + n
            while j < len(barcode):
                if match == '?' and barcode[j] != '?':
                    match = barcode[j]
                elif match != barcode[j] and barcode[j] != '?':
                    good = False
                    break

                j += n

            if not good:
                break

        if good:
            return n


    return len(barcode)

full_barcode = ''
part_1 = 0

for line in fileinput.input():
    barcode = line.strip()
    part_1 += solve_barcode(barcode)
    full_barcode += barcode

print("Part 1:", part_1)
print("Part 2:", solve_barcode(full_barcode))
