from collections import defaultdict
import math

with open('input.txt') as f:
    nrs = [int(x) for x in f.read().split('\n')[:-1]]

nr_dict = defaultdict(int)

for nr in nrs:
    nr_dict[nr] += 1

print(math.prod([key for key, value in sorted(nr_dict.items(), key=lambda item: item[1])[-3:]]))
