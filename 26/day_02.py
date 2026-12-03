from collections import Counter

distances = {
    'r': {
        'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5
    },
    'o': {
        'r': 5, 'o': 6, 'y': 1, 'g': 2, 'b': 3, 'v': 4
    },
    'y': {
        'r': 4, 'o': 5, 'y': 6, 'g': 1, 'b': 2, 'v': 3
    },
    'g': {
        'r': 3, 'o': 4, 'y': 5, 'g': 6, 'b': 1, 'v': 2
    },
    'b': {
        'r': 2, 'o': 3, 'y': 4, 'g': 5, 'b': 6, 'v': 1
    },
    'v': {
        'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6 
    }
}

current = 'r'
part_1_distance = 0
pool = Counter()

with open('./day_02.txt', 'r') as path:
    for letter in path.read():
        part_1_distance += distances[current][letter]
        current = letter
        pool[letter] += 1

current = 'r'
part_2_distance = 0
for key in ['r', 'v', 'b', 'g', 'y', 'o']:
    if pool[key]:
        part_2_distance += distances[current][key]
        part_2_distance += (pool[key] - 1) * 6
        current = key

print(f'Part 1: {part_1_distance}\nPart 2: {part_2_distance}')