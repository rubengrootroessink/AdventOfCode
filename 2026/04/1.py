from itertools import product
import re
visited = {}

def recurse(full_code, seq):
    full_code = full_code.replace('?', '.')
    new_seq = seq
    while len(full_code) > len(new_seq):
        new_seq += seq
    return re.match(full_code, new_seq[:len(full_code)])

def resolve(full_code):
    if full_code in visited.keys():
        return visited[full_code]

    for i in range(1, len(full_code)+1):
        short_seq = full_code[:i]
        indexes = [j for j, c in enumerate(short_seq) if c == '?']
        options = list(product(list('roygbv'), repeat=len(indexes)))

        for option in options:
            stuffed_seq = short_seq
            for j, index in enumerate(indexes):
                stuffed_seq = stuffed_seq[:index] + option[j] + stuffed_seq[index+1:]

                if recurse(full_code, stuffed_seq):
                    visited[full_code] = i
                    return i
        
        if indexes == []:
            if recurse(full_code, short_seq):
                visited[full_code] = i
                return i
            else:
                continue

with open('input.txt') as f:
    barcodes = [x.strip() for x in f.readlines()]

cost = 0
for barcode in barcodes:
    cost += resolve(barcode)

print(cost)
