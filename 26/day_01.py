from collections import Counter
from functools import reduce
from operator import mul

with open("./day_01.txt", "r") as data:
    data = [x[0] for x in Counter(map(int,data.readlines())).most_common()]

print(f'Part one: {reduce(mul, data[:3], 1)}\nPart two: {reduce(mul, data[-3:], 1)}')