path = ['r', 'o', 'y', 'g', 'b', 'v']
moves = 0

custom_order = "rvbgyo"
rank = {char: idx for idx, char in enumerate(custom_order)}

with open('day2input', 'r') as f:
    raw_data = f.read()
# raw_data = "vrvbvg"
data = "".join(sorted(raw_data, key=lambda c: rank.get(c, len(custom_order))))

while data:
    moves += 1
    cur = data[0]
    data = data[1:]
    while path[moves % len(path)] != cur:
        moves += 1

print(moves)