from collections import deque
import heapq

def get_max_dist(dist_dict, locs):
    return max(dist_dict.get(loc, 0) for loc in locs)

with open('input.txt') as f:
    sections = [x.strip() for x in f.read().split('\n\n')]

total = 1
for section in sections:

    lines = section.split('\n')

    grid = {}
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char != '#':
                grid[x+y*1j] = char

    robots = {k for k, v in grid.items() if v == '@'}
    end_state = {k for k, v in grid.items() if v == 'S'}

    dist_dict = {k: 0 for k in end_state}

    queue = deque(end_state)
    while queue:
        loc = queue.popleft()
        for n in [-1j, 1j, 1, -1]:
            new_loc = loc + n
            if grid.get(new_loc, None) and not new_loc in dist_dict:
                dist_dict[new_loc] = dist_dict[loc] + 1
                queue.append(new_loc)

    start_locs = frozenset(robots)
    visited = {start_locs: 0}
    heap = [(get_max_dist(dist_dict, start_locs), 0, start_locs)]

    while heap:
        max_dist, curr_dist, locs = heapq.heappop(heap)

        if max_dist == curr_dist:
            total *= curr_dist
            break
        if curr_dist > visited[locs]:
            continue
        for n in [-1j, 1j, 1, -1]:
            next_locs = frozenset(loc + n if grid.get(loc + n, None) else loc for loc in locs)
            if visited.get(next_locs, curr_dist + 2) > curr_dist + 1:

                visited[next_locs] = curr_dist + 1
                heapq.heappush(heap, (curr_dist + 1 + get_max_dist(dist_dict, next_locs), curr_dist + 1, next_locs))

print(total)
