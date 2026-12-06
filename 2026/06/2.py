from itertools import combinations
from collections import defaultdict
import heapq
import math
import sys

def print_board(x_min, x_max, y_min, y_max, c_dict):
    for y in range(y_min, y_max):
        val = ''
        for x in range(x_min, x_max+1):
            if (x, y) in c_dict.values():
                val += '#'
            else:
                val += '.'
        print('\t', val)
    print()

def gen_dist_dict(conn_dict):
    final_dist_dict = {}

    for key, value in conn_dict.items():
        dist_dict = {}

        queue = [(0, key)]
        while len(dist_dict) != len(conn_dict):
            dist, val = heapq.heappop(queue)
            
            if not val in dist_dict.keys():
                dist_dict[val] = dist

                for next_val in conn_dict[val]:
                    if not next_val in dist_dict.keys():
                        heapq.heappush(queue, (dist+1, next_val))

        final_dist_dict[key] = dist_dict

    return final_dist_dict

with open('input.txt') as f:
    lights = [x.strip().split('-') for x in f.readlines()]

connection_dict = defaultdict(set)

for s_light, e_lights in lights:
    s_light = int(s_light)
    e_lights = [int(x) for x in e_lights.split(',')]

    for e_light in e_lights:
        connection_dict[s_light].add(e_light)
        connection_dict[e_light].add(s_light)

dist_dict = gen_dist_dict(connection_dict)

c_dict = {}
c_dict[1] = (47,30)
c_dict[2] = (29,59)
c_dict[3] = (56,35)

corners = [k for k, v in connection_dict.items() if len(v) == 2]

square_size = int(math.sqrt(len(connection_dict)))
min_x = min(c[0] for c in c_dict.values())-square_size
max_x = max(c[0] for c in c_dict.values())+square_size
min_y = min(c[1] for c in c_dict.values())-square_size
max_y = max(c[1] for c in c_dict.values())+square_size

for y in range(min_y, max_y+1):
    for x in range(min_x, max_x+1):
        for c in corners:
            len_1 = dist_dict[c][1] == (abs(c_dict[1][0]-x)+abs(c_dict[1][1]-y))
            len_2 = dist_dict[c][2]  == (abs(c_dict[2][0]-x)+abs(c_dict[2][1]-y))
            len_3 = dist_dict[c][3] == (abs(c_dict[3][0]-x)+abs(c_dict[3][1]-y))

            if len_1 and len_2 and len_3:
                opp_c, hor_c, ver_c = None, None, None

                for n in corners:
                    if n != c:
                        if dist_dict[c][n] == 2*(square_size-1):
                            # Opposite corner found
                            opp_c = (n, (x + square_size - 1, y + square_size - 1))
                        else:
                            l1 = dist_dict[n][1] == (abs(c_dict[1][0]-(x+square_size-1))+abs(c_dict[1][1]-y))
                            l2 = dist_dict[n][2] == (abs(c_dict[2][0]-(x+square_size-1))+abs(c_dict[2][1]-y))
                            l3 = dist_dict[n][3] == (abs(c_dict[3][0]-(x+square_size-1))+abs(c_dict[3][1]-y))
                            
                            if l1 and l2 and l3:
                                # horizontal adjacent corner found
                                hor_c = (n, (x + square_size - 1, y))
                            else:
                                # vertical adjacent corner found
                                ver_c = (n, (x, y + square_size - 1))

                if opp_c != None and hor_c != None and ver_c != None:
                    if opp_c[0] in c_dict.keys() and opp_c[1] != c_dict[opp_c[0]]:
                        continue
                    if hor_c[0] in c_dict.keys() and hor_c[1] != c_dict[hor_c[0]]:
                        continue
                    if ver_c[0] in c_dict.keys() and ver_c[1] != c_dict[ver_c[0]]:
                        continue

                    c_dict[c] = (x, y)
                    c_dict[opp_c[0]] = opp_c[1]
                    c_dict[hor_c[0]] = hor_c[1]
                    c_dict[ver_c[0]] = ver_c[1]

                    sides = [k for k, v in connection_dict.items() if len(v) == 3]

                    for s in sides:
                        if dist_dict[c][s] + dist_dict[hor_c[0]][s] == square_size - 1: # Horizontal top line
                            c_dict[s] = (x+dist_dict[c][s], y)
                        elif dist_dict[c][s] + dist_dict[ver_c[0]][s] == square_size - 1: # Vertical left line
                            c_dict[s] = (x, y+dist_dict[c][s])
                        elif dist_dict[hor_c[0]][s] + dist_dict[opp_c[0]][s] == square_size - 1: # Vertical right line
                            c_dict[s] = (x+square_size-1, y+dist_dict[hor_c[0]][s])
                        elif dist_dict[ver_c[0]][s] + dist_dict[opp_c[0]][s] == square_size - 1: # Horizontal bottom line
                            c_dict[s] = (x+dist_dict[ver_c[0]][s], y+square_size-1)
                        else:
                            assert False

                    visited = set(c_dict.keys())
                    found = False
                    while not found:
                        visit_next = [k for k, v in connection_dict.items() if len(set(v) & visited) >= 2 and not k in visited]

                        for nb in visit_next:
                            poss_vals = [c_dict[t] for t in list(set(connection_dict[nb]) & visited)]

                            if len(poss_vals) == 2:
                                a, b = poss_vals
                            elif len(poss_vals) == 3 or len(poss_vals) == 4:
                                a, b = next((l, r) for l, r in combinations(poss_vals, 2) if l[0] == r[0] or l[1] == r[1])

                            if a[1] == b[1]:
                                c_dict[nb] = ((a[0] + b[0]) // 2, a[1])
                            elif a[0] == b[0]:
                                c_dict[nb] = (a[0], (a[1] + b[1]) // 2)
                            else:
                                overlap = [(a[0], b[1]), (b[0], a[1])]
                                overlap = [o for o in overlap if not o in c_dict.values()]
                                assert len(overlap) == 1
                                c_dict[nb] = overlap[0]
                            
                            #print_board(x, x+square_size-1, y, y+square_size, c_dict)
                            visited.add(nb)

                            if nb == 2026:
                                print(str(c_dict[nb]).replace(' ', '')[1:-1])
                                found = True
                                sys.exit(0)
