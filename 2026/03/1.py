with open('input.txt') as f:
    lines = [x.strip() for x in f.readlines()]

grid = {}
for y, line in enumerate(lines):
    grid[y] = [x for x, char in enumerate(line) if char == '#']

grid_size = len(grid)
nr_squares = 0
for y in grid.keys():
    for i, x in enumerate(grid[y]):
        for x2 in grid[y][i+1:]:
            dist = x2 - x
            if y+dist >= grid_size:
                continue

            new_line = grid[y+dist]
            if x in new_line and x2 in new_line:
                nr_squares += 1

print(nr_squares)
