from itertools import cycle, chain

def solve_barcode(barcode):
    for i in range(1, len(barcode) + 1):
        candidate = ['?'] * i
        searching = True
        while searching:
            for j, p in enumerate(zip(barcode, cycle(candidate))):
                if p[0] != p[1] and p[0] != '?':
                    if p[1] == '?':
                        candidate[j % i] = p[0]
                        break
                    else:
                        searching = False
                        break
            else:
                searching = False
                return i
    return 0 # Shouldn't be reached on good inputs.

with open('./day_04.txt', 'r') as data:
    barcodes = list(map(lambda s: list(s.strip()), data.readlines()))

part_1_instructions = 0

for barcode in barcodes:
    part_1_instructions += solve_barcode(barcode)

part_2_instructions = solve_barcode(list(chain.from_iterable(barcodes)))

print(f'Part 1: {part_1_instructions}\nPart 2: {part_2_instructions}')

