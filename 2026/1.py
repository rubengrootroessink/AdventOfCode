with open('input.txt') as f:
    instrs = f.read().strip()

order = ['r', 'o', 'y', 'g', 'b', 'v']

distance = 0
for instr in instrs:
    next_val = order.index(instr) - (distance % 6)
    distance += next_val if next_val >= 1 else next_val + 6

print(distance)
