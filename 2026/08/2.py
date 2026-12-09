# Inspired by others
import math
import re

def get_char(seed, i):

    # If the index is within our seed, return our number
    if i < len(seed):
        return seed[i]

    # Remove leading seed to treat number as a triangular number
    i -= len(seed)

    # Method to get the which nth triangular number our number is
    n = (math.isqrt(8 * i + 1) - 1) // 2

    # Start index of the nth block
    block_start = n * (n + 1) // 2

    # Call get_char with reverse index in nth block
    return get_char(seed, 2 * n - (i - block_start))

with open('input.txt') as f:
    input_data = f.read()
    seed = re.search(r'^Seed: ([a-z]+)\n', input_data).groups()[0]
    pass_start = int(re.search(r'\nPassword start: (\d+)\n', input_data).groups()[0])
    pass_len = int(re.search(r'\nPassword length: (\d+)', input_data).groups()[0])

pass_start -= 1
pass_start = 100000000000000+pass_start

print(''.join(get_char(seed, i) for i in range(pass_start, pass_start+pass_len)))
