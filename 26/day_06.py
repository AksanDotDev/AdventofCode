from collections import defaultdict
from math import sqrt

connections = defaultdict(lambda: [])

with open('./day_06.txt', 'r') as data:
    raw_connections = data.readlines()

for raw_connection in raw_connections:
    source, targets = raw_connection.split('-')
    for target in targets.split(','):
        connections[int(source)].append(int(target))
        connections[int(target)].append(int(source))

n = int(sqrt(len(connections)))

grid = [[(0, [])]*n for _ in range(n)]

for node in connections:
    if len(connections[node]) == 2:
        grid[0][0] = (node, connections[node])
        for neighbour in connections[node]:
            connections[neighbour].remove(node)
        del connections[node]
        break

for i in range(n - 1):
    source, options = grid[0][i]
    option_one, option_two = options
    if len(connections[option_one]) <= len(connections[option_two]):
        chosen_option = option_one
    else:
        chosen_option = option_two
    grid[0][i][1].remove(chosen_option)
    grid[0][i + 1] = (chosen_option, connections[chosen_option])
    for neighbour in connections[chosen_option]:
        connections[neighbour].remove(chosen_option)
    del connections[chosen_option]

for i in range(n - 1):
    for j in range(n):
        assert len(grid[i][j][1]) == 1
        new_node = grid[i][j][1][0]
        grid[i][j][1].remove(new_node)
        grid[i + 1][j] = (new_node, connections[new_node])
        for neighbour in connections[new_node]:
            connections[neighbour].remove(new_node)
        if j > 0:
            grid[i + 1][j - 1][1].remove(new_node)
        del connections[new_node]

coordinates = dict()

for i in range(n):
    for j in range(n):
        if grid[i][j][0] in [1, 2, 3, 2026]:
            coordinates[grid[i][j][0]] = (i, j)

source_xs = [(i, coordinates[i][0]) for i in range(1, 4)]
source_ys = [(i, coordinates[i][1]) for i in range(1, 4)]

xs_order = list(map(lambda x: x[0], sorted(source_xs, key=lambda x: x[1])))
ys_order = list(map(lambda x: x[0], sorted(source_ys, key=lambda x: x[1])))

match xs_order + ys_order:
    case [2, 1, 3, 1, 3, 2]:
        pass
    case [2, 1, 3, 2, 3, 1]:
        for key in coordinates:
            coordinates[key] = (coordinates[key][0], coordinates[key][1] * -1)
    case [3, 1, 2, 1, 3, 2]:
        for key in coordinates:
            coordinates[key] = (coordinates[key][0] * -1, coordinates[key][1])
    case [3, 1, 2, 2, 3, 1]:
        for key in coordinates:
            coordinates[key] = (coordinates[key][0] * -1, coordinates[key][1] * -1)
    case [1, 3, 2, 2, 1, 3]:
        for key in coordinates:
            coordinates[key] = (coordinates[key][1], coordinates[key][0])
    case [1, 3, 2, 3, 1, 2]:
        for key in coordinates:
            coordinates[key] = (coordinates[key][1] * -1, coordinates[key][0])
    case [2, 3, 1, 2, 1, 3]:
        for key in coordinates:
            coordinates[key] = (coordinates[key][1], coordinates[key][0] * -1)
    case [2, 3, 1, 3, 1, 2]:
        for key in coordinates:
            coordinates[key] = (coordinates[key][1] * -1, coordinates[key][0] * -1)

x_diff = 47 - coordinates[1][0]
y_diff = 30 - coordinates[1][1] 

for key in coordinates:
    coordinates[key] = (coordinates[key][0] + x_diff, coordinates[key][1] + y_diff)

print(f'Part 1: {grid[int(n/2)][int(n/2)][0]}\nPart 2: {coordinates[2026][0]},{coordinates[2026][1]}')