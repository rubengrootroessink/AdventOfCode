from itertools import product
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
for i in range(0, 3):
    for prod in product(buttons, repeat=i+1):
        curr_val = 0
        for v in prod:
            curr_val = press(curr_val, v)
        poss_vals.add(curr_val)

print(sum(poss_vals))
