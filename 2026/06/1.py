from collections import defaultdict

with open('input.txt') as f:
    lights = [x.strip().split('-') for x in f.readlines()]

connection_dict = defaultdict(set)

for s_light, e_lights in lights:
    s_light = int(s_light)
    e_lights = [int(x) for x in e_lights.split(',')]

    for e_light in e_lights:
        connection_dict[s_light].add(e_light)
        connection_dict[e_light].add(s_light)

curr_vals = [k for k, v in connection_dict.items() if len(v) == 2]
visited = set(curr_vals)

while len(visited) < len(connection_dict)-1:
    next_vals = set()
    for v in curr_vals:
        conn_vals = connection_dict[v]
        for c in conn_vals:
            if not c in visited:
                next_vals.add(c)

    visited = visited | next_vals
    curr_vals = next_vals

print(list(set(connection_dict.keys())-visited)[0])
