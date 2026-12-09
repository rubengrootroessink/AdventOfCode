from collections import defaultdict

def print_board(grid, size):
    for y in range(0, size):
        line = ''
        for x in range(0, size):
            line += grid[(x, y)]
        print(line)
    print()

def walk_path(grid, x, y, next_val):
    direction, char = next_val

    if direction == 0:
        dx, dy = x, y-1
    elif direction == 1:
        dx, dy = x+1, y
    elif direction == 2:
        dx, dy = x, y+1
    elif direction == 3:
        dx, dy = x-1, y
    
    char = grid[(dx, dy)]

    while char != '.':
        if direction == 0:
            if char == 'F':
                direction = 1
            elif char == '7':
                direction = 3
        elif direction == 1:
            if char == 'J':
                direction = 0
            elif char == '7':
                direction = 2
        elif direction == 2:
            if char == 'J':
                direction = 3
            elif char == 'L':
                direction = 1
        elif direction == 3:
            if char == 'L':
                direction = 0
            elif char == 'F':
                direction = 2

        if direction == 0:
            dy -= 1
        elif direction == 1:
            dx += 1
        elif direction == 2:
            dy += 1
        elif direction == 3:
            dx -= 1

        char = grid[(dx, dy)]

    return (dx, dy)

with open('input.txt') as f:
    grid_lines = [x.strip() for x in f.readlines()]

grid = defaultdict(lambda: '#')

for y, line in enumerate(grid_lines):
    for x, char in enumerate(line):
        grid[(x, y)] = char

while True:
    changed = False
    
    damaged_traces = [loc for loc, val in grid.items() if val == '.']

    for (x, y) in damaged_traces:
        neighbours = [(x, y-1), (x+1, y), (x, y+1), (x-1, y)]
        neighbours = [(i, key, grid[key]) for i, key in enumerate(neighbours) if grid[key] != '#']

        new_neighbours = []
        for i, (nx, ny), val in neighbours:
            if not (i, val) in [(0, 'J'), (0, 'L'), (0, '-'), (1, 'L'), (1, 'F'), (1, '|'), (2, '7'), (2, 'F'), (2, '-'), (3, '7'), (3, 'J'), (3, '|')]:
                new_neighbours.append((i, (nx, ny), val))

        if len(new_neighbours) == 2:
            ln, (lx, ly), lval = new_neighbours[0]
            rn, (rx, ry), rval = new_neighbours[1]

            changed = True

            if ln == 0 and rn == 2:
                grid[(x, y)] = '|'
            elif ln == 1 and rn == 3:
                grid[(x, y)] = '-'
            elif ln == 0 and rn == 1:
                grid[(x, y)] = 'L'
            elif ln == 1 and rn == 2:
                grid[(x, y)] = 'F'
            elif ln == 2 and rn == 3:
                grid[(x, y)] = '7'
            elif ln == 0 and rn == 3:
                grid[(x, y)] = 'J'
        else:
            cns = [(val[0], val[2]) for val in new_neighbours if val[2] in ['F', 'L', 'J', '7', '|', '-']]

            top = [(0, '|'), (0, 'F'), (0, '7')]
            right = [(1, '-'), (1, '7'), (1, 'J')]
            bottom = [(2, '|'), (2, 'J'), (2, 'L')]
            left = [(3, '-'), (3, 'L'), (3, 'F')]

            if any(p in cns for p in top) and any(p in cns for p in right):
                grid[(x, y)] = 'L'
                changed = True
            elif any(p in cns for p in top) and any(p in cns for p in left):
                grid[(x, y)] = 'J'
                changed = True
            elif any(p in cns for p in top) and any(p in cns for p in bottom):
                grid[(x, y)] = '|'
                changed = True
            elif any(p in cns for p in right) and any(p in cns for p in bottom):
                grid[(x, y)] = 'F'
                changed = True
            elif any(p in cns for p in right) and any(p in cns for p in left):
                grid[(x, y)] = '-'
                changed = True
            elif any(p in cns for p in bottom) and any(p in cns for p in left):
                grid[(x, y)] = '7'
                changed = True

            else:
                if len(cns) == 1:
                    dot_neighbours = [n for n in neighbours if grid[n[1]] == '.']

                    dx, dy = walk_path(grid, x, y, cns[0])

                    if (dx == x and abs(dy - y) == 1) or (dy == y and abs(dx - x) == 1):
                        dot_neighbours = [n for n in dot_neighbours if n[1] != (dx, dy)]

                    if len(dot_neighbours) == 1:
                        a = cns[0][0]
                        b = dot_neighbours[0][0]
                        if {a, b} == {0, 1}:
                            grid[(x, y)] = 'L'
                            changed = True
                        elif {a, b} == {1, 2}:
                            grid[(x, y)] = 'F'
                            changed = True
                        elif {a, b} == {2, 3}:
                            grid[(x, y)] = '7'
                            changed = True
                        elif {a, b} == {0, 3}:
                            grid[(x, y)] = 'J'
                            changed = True
                        elif {a, b} == {0, 2}:
                            grid[(x, y)] = '|'
                            changed = True
                        elif {a, b} == {1, 3}:
                            grid[(x, y)] = '-'
                            changed = True

    if not changed:
        break

#print_board(grid, len(grid_lines))

printable_values = [(k, v) for k, v in grid.items() if not v in ['#', '.']]

print_costs = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

cost = 0
for (x, y), val in printable_values:
    cost += (1 + y + x*1000)*print_costs[val]

print(cost)
