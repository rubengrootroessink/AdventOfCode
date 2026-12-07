import re

loc_pattern = r'^([A-Z]+) is at (\d+),(\d+)$'
offset_pattern = r'^([A-Z]+) is ([\-\+]?\d+),([\-\+]?\d+) from ([A-Z]+)$'
between_pattern = r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)'

with open('input.txt') as f:
    instrs = [x.strip() for x in f.readlines()]

line_dict = {}
for i, instr in enumerate(instrs):
    curr_val = instr.split(' ', 1)[0]
    line_dict[curr_val] = i

queue = ['SHOVEL']
index = 0
while index < len(queue):
    next_value = line_dict[queue[index]]
    instr = instrs[next_value]

    if 'between' in instr:
        loc, left, right = re.match(between_pattern, instr).groups()
        queue.append(left)
        queue.append(right)
        index += 1
    elif 'from' in instr:
        loc, x_offset, y_offset, cmp_val = re.match(offset_pattern, instr).groups()
        queue.append(cmp_val)
        index += 1
    else:
        index += 1

loc_dict = {}
for instr_val in queue[::-1]:
    next_instr_val = line_dict[instr_val]
    instr = instrs[next_instr_val]

    if re.match(loc_pattern, instr):
        loc, x, y = re.match(loc_pattern, instr).groups()
        loc_dict[loc] = (int(x), int(y))
    elif re.match(offset_pattern, instr):
        loc, x_offset, y_offset, cmp_val = re.match(offset_pattern, instr).groups()
        cmp_val = loc_dict[cmp_val]
        x_offset = int(x_offset)
        y_offset = int(y_offset)
        loc_dict[loc] = (cmp_val[0] + x_offset, cmp_val[1] + y_offset)
    elif re.match(between_pattern, instr):
        loc, left, right = re.match(between_pattern, instr).groups()
        left = loc_dict[left]
        right = loc_dict[right]
        loc_dict[loc] = ((left[0] + right[0]) // 2, (left[1] + right[1]) // 2)

print(str(loc_dict['SHOVEL'])[1:-1].replace(' ', ''))
