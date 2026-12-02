from functools import reduce
from itertools import islice

with open("day1input", 'r') as f:
    raw_data = f.readlines()

data = map(lambda x: int(x.strip()), raw_data)

data_map = {}

for num in data:
    data_map[num] = data_map.get(num, 0) + 1

ordered = dict(sorted(data_map.items(), reverse=False, key=lambda x: x[1]))
print(ordered)

x = reduce(lambda x, y: x * y, islice(ordered, 3))

print(x)
