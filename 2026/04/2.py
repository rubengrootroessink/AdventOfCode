def cmp(seq1, seq2):
    for k in range(len(seq2)):
        if seq1[k] != seq2[k] and seq1[k] != '?' and seq2[k] != '?':
            return False, seq1

    new_seq = ''.join([seq1[k] if seq1[k] != '?' else seq2[k] for k in range(len(seq2))])
    return True, new_seq

def resolve(full_code):
    for i in range(0, len(full_code)):
        short_seq = full_code[:i+1]

        found = True
        for j in range(0, len(full_code), len(short_seq)):
            cmp_seq = full_code[j:j+len(short_seq)]
            res, short_seq = cmp(short_seq, cmp_seq)
            if not res:
                found = False
                break

        if found:
            return i+1

with open('input.txt') as f:
    barcodes = [x.strip() for x in f.readlines()]

print(resolve(''.join(barcodes)))
