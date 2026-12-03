
with open('./day_03.txt', 'r') as data:
    grid = list(map(lambda line: list(line.strip()), data.readlines()))

n = len(grid)
m = len(grid[0])

part_1_squares = 0
part_2_squares = 0

for i in range(n - 1):
    for j in range(n - 1):
        if grid[i][j] == '#':
            for k in range(1, min(n - i, m - j)):
                if grid[i + k][j] == '#' and grid[i][j + k] == '#' and grid[i + k][j + k] == '#':
                    part_1_squares += 1
                for l in range(0, min(n - (i + k), j + 1)):
                    if grid[i + k][j - l] == '#' and grid[i + l][j + k] == '#' and grid[i + k + l][j + k - l] == '#':
                        part_2_squares += 1

print(f'Part 1: {part_1_squares}\nPart 2: {part_2_squares}')
