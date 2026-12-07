# Inspired by others
from fractions import Fraction
import re

loc_pattern = r'^([A-Z]+) is at (\d+),(\d+)$'
offset_pattern = r'^([A-Z]+) is ([\-\+]?\d+),([\-\+]?\d+) from ([A-Z]+)$'
between_pattern = r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)'

pivots = {}

def reduce_equation(row, x, y):
    for pivot, (other, ox, oy) in pivots.items():
        if pivot not in row:
            continue

        factor = row[pivot]

        for name, coefficient in other.items():
            row[name] = row.get(name, 0) - factor * coefficient

            if row[name] == 0:
                del row[name]

        x -= factor * ox
        y -= factor * oy

    return row, x, y

def add_equation(row, loc, x, y):
    row = {name: Fraction(coefficient) for name, coefficient in row.items() if coefficient}
    row, x, y = reduce_equation(row, Fraction(x), Fraction(y))
    pivot = next(iter(row))
    factor = row[pivot]
    row = {name: coefficient / factor for name, coefficient in row.items()}
    pivots[pivot] = (row, x / factor, y / factor)

with open('input.txt') as f:
    instrs = [x.strip() for x in f.readlines()]

instr_dict = {}
for i, instr in enumerate(instrs):
    if re.match(loc_pattern, instr):
        loc, x, y = re.match(loc_pattern, instr).groups()
        add_equation({loc: 1}, loc, x, y)
    elif re.match(offset_pattern, instr):
        loc, x, y, cmp_val = re.match(offset_pattern, instr).groups()
        add_equation({loc: 1, cmp_val: -1}, loc, x, y)
    elif re.match(between_pattern, instr):
        loc, left, right = re.match(between_pattern, instr).groups() 
        add_equation({loc: 2, left: -1, right: -1}, loc, 0, 0)

remaining, x, y = reduce_equation({'X': Fraction(1)}, Fraction(0), Fraction(0))
print(-x, -y, sep=',')
