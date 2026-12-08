from itertools import count

def get_character(seed, index):
    n = len(seed)
    if index < n:
        return seed[index]
    
    i = 1
    while (upper_bound := int(n + ((i * (i + 1)) / 2))) <= index:
        i += 1
    
    return get_character(seed, i + (upper_bound - index) - 2)

with open('./day_08.txt', 'r') as data:
    seed = data.readline().split(': ')[1].strip()
    start = int(data.readline().split(': ')[1])
    length = int(data.readline().split(': ')[1])

pass_one = ''.join([get_character(seed, c) for c in range(start - 1, start - 1 + length)])
start += 100_000_000_000_000
pass_two = ''.join([get_character(seed, c) for c in range(start - 1, start - 1 + length)])

print(f'Part 1: {pass_one}\nPart 2: {pass_two}')