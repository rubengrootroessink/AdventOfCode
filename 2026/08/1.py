import re

with open('input.txt') as f:
    input_data = f.read()
    seed = re.search(r'^Seed: ([a-z]+)\n', input_data).groups()[0]
    pass_start = int(re.search(r'\nPassword start: (\d+)\n', input_data).groups()[0])
    pass_len = int(re.search(r'\nPassword length: (\d+)', input_data).groups()[0])

password = seed
n = 1
while len(password) < pass_start + pass_len:
    password += password[n-1:2*n-1][::-1]
    n += 1

print(password[pass_start-1:pass_start+pass_len-1])
