def merge_ranges(ranges):
    new_ranges = []

    for i, (s, e) in enumerate(sorted(ranges)):
        if i > 0 and s <= new_ranges[-1][1] + 1:
            new_ranges[-1] = (new_ranges[-1][0], max(e, new_ranges[-1][1]))
        else:
            new_ranges.append((s, e))

    return new_ranges

with open('input.txt') as f:
    instrs = [x.strip() for x in f.readlines()]

ranges = [(2026, 2026)]

for instr in instrs[::-1]:
    new_ranges = []

    add_instr = '+' in instr

    if add_instr:
        val = int(instr.split(' ')[4])
    else:
        val = int(instr.split(' ')[2])

    for s, e in ranges:

        if add_instr:
            ns, ne = s - val, e - val
        else:
            ns, ne = val - e, val - s

        if not 'if' in instr:
            new_ranges.append((ns, ne))
            continue

        cmp_val = int(instr[::-1].split(' ', 1)[0][::-1])

        if ' < ' in instr:
            r1, r2 = ns, min(ne, cmp_val - 1)
            if r1 <= r2:
                new_ranges.append((r1, r2))

            r1, r2 = max(s, cmp_val), e
            if r1 <= r2:
                new_ranges.append((r1, r2))
        else:
            r1, r2 = max(ns, cmp_val + 1), ne
            if r1 <= r2:
                new_ranges.append((r1, r2))
            
            r1, r2 = s, min(e, cmp_val)
            if r1 <= r2:
                new_ranges.append((r1, r2))

    ranges = merge_ranges(new_ranges)

count = 0
for s, e in ranges:
    count += (e - s) + 1

print(count)
