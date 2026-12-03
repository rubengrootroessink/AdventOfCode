with open('input.txt') as f:
    lines = [x.strip() for x in f.readlines()]

grid = set()
for y, line in enumerate(lines):
    for x, char in enumerate(line):
        if char == '#':
            grid.add((x, y))

grid_size = len(grid) # Assume that the grid is a square

squares = set()
for (x, y) in grid:
    for (x2, y2) in grid:
        if x2 >= x and y2 >= y:
            x_dist = x2 - x
            y_dist = y2 - y
            if not (x_dist == 0 and y_dist == 0):
                x3 = (x+x2)/2 - (y2-y)/2
                x4 = (x+x2)/2 + (y2-y)/2
                y3 = (y+y2)/2 + (x2-x)/2
                y4 = (y+y2)/2 - (x2-x)/2

                if all([value.is_integer() and int(value) in range(0, grid_size) for value in [x3, x4, y3, y4]]):
                    x3 = int(x3)
                    y3 = int(y3)
                    x4 = int(x4)
                    y4 = int(y4)

                    if (x3, y3) in grid and (x4, y4) in grid:
                        squares.add(tuple(sorted([(x,y),(x2,y2),(x3,y3),(x4,y4)])))

print(len(squares))
