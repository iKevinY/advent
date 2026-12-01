import fileinput
from collections import Counter

count = Counter()
for line in fileinput.input():
    _id = int(line.strip())
    count[_id] += 1

a, b, c, *_, x, y, z = [k for k, v in count.most_common()]

print("Part 1:", a * b * c)
print("Part 2:", x * y * z)
