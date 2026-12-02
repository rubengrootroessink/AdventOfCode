from collections import Counter

with open('input.txt') as f:
    instrs = f.read().strip()

order = ['r', 'o', 'y', 'g', 'b', 'v']

new_instrs = ''
size_dict = Counter(instrs)
size_dict['r'] += 1

distance = 0
prev = 'r'
search_order = ['r'] + order[1:][::-1]
for char in search_order:
    if size_dict[char] > 0:
        distance += (order.index(char) - order.index(prev)) % 6 + 6 * (size_dict[char] - 1)
        prev = char

print(distance)
