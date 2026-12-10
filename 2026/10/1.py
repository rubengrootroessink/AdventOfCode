import heapq
import math

def dist_to_shelter(robot, grid):
    visited = set()

    queue = [(0, robot)]

    while queue:
        dist, loc = heapq.heappop(queue)

        if loc in visited:
            continue

        visited.add(loc)

        if grid.get(loc, None) == 'S':
            return dist

        for x, y in [(0, -1), (0, 1), (1, 0), (-1, 0)]:
            next_loc = (loc[0]+x, loc[1]+y)

            if grid.get(next_loc, None):
                heapq.heappush(queue, (dist+1, next_loc))

with open('input.txt') as f:
    sections = [x.strip() for x in f.read().split('\n\n')]

total_count = []

for section in sections:

    lines = section.split('\n')

    grid = {}
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char != '#':
                grid[(x, y)] = char

    robots = [k for k, v in grid.items() if v == '@']

    count = 0
    for robot in robots:
        count += dist_to_shelter(robot, grid)

    total_count.append(count)

print(math.prod(total_count))
