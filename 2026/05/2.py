from itertools import product
import heapq
import math
import re

def button_func(button):
    if re.match(r'^\[\d+\]$', button):
        return lambda x: int(str(x) + button[1:-1])
    elif re.match(r'^\[\*\d+\]$', button):
        return lambda x: x * int(button[2:-1])
    elif re.match(r'^\[\/\d+\]$', button):
        return lambda x: math.floor(x / int(button[2:-1]))
    elif re.match(r'^\[\d+\->\d+\]$', button):
        lhs, rhs = button.split('->')
        lhs = lhs[1:]
        rhs = rhs[:-1]
        return lambda x: int(str(x).replace(lhs, rhs))
    elif button == '[oct]':
        return lambda x: int(oct(x)[2:])
    elif button == '[bksp]':
        return lambda x: int(str(x)[:-1]) if len(str(x)) > 1 else 0
    else:
        assert False

def press(input_val, button_func):
    return button_func(input_val)

with open('input.txt') as f:
    buttons = f.read().strip().split(' ')

buttons = [button_func(x) for x in buttons]

poss_vals = set()

queue = [0]
while queue:
    input_val = heapq.heappop(queue)

    new_vals = [press(input_val, button) for button in buttons]
    new_vals = [input_val for input_val in new_vals if len(str(input_val)) <= 4]

    for val in new_vals:
        if not val in poss_vals:
            queue.append(val)
            poss_vals.add(val)
    
print(sum(poss_vals))
