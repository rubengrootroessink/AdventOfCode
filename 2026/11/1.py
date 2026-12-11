with open('input.txt') as f:
    instrs = [x.strip() for x in f.readlines()]

acc = 2026

for instr in instrs:
    splitted = instr.split(' = ')[1].split(' if ')

    if_statement = True
    if len(splitted) == 2:
        if ' < ' in splitted[1]:
            cmp_val = int(splitted[1].split(' < ')[1])
            if acc >= cmp_val:
                if_statement = False
        elif ' > ' in splitted[1]:
            cmp_val = int(splitted[1].split(' > ')[1])
            if acc <= cmp_val:
                if_statement = False

    if if_statement:
        if ' - ' in splitted[0]:
            acc = int(splitted[0].split(' - ')[0]) - acc
        elif ' + ' in splitted[0]:
            acc += int(splitted[0].split(' + ')[1])

print(acc)

