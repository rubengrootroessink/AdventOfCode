from collections import Counter

with open('input.txt') as f:
    instrs = f.read().strip()

order = ['r', 'o', 'y', 'g', 'b', 'v']

new_instrs = ''
size_dict = Counter(instrs)
for i in range(6, 0, -1):
    new_instrs += order[i % 6] * size_dict[order[i % 6]]

instrs = new_instrs

distance = 0
for instr in instrs:
    next_val = order.index(instr) - (distance % 6)
    distance += next_val if next_val >= 1 else next_val + 6

print(distance)
