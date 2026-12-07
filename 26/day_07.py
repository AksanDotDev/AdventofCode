import z3 

s = z3.Solver()

def parse_line(raw: str):
    key, info = raw.split(' is ')
    match info.split():
        case ['at', coords]:
            x_val, y_val = map(int, coords.split(','))
            handle = z3.Complex(key)
            s.add(handle == z3.ComplexVal(x_val, y_val))
        case ['between', origin_one, 'and', origin_two]:
            centre_handle = z3.Complex(key)
            origin_one_handle = z3.Complex(origin_one)
            origin_two_handle = z3.Complex(origin_two)
            s.add(centre_handle == (origin_one_handle + origin_two_handle) * z3.ComplexVal(0.5))
        case [offset, 'from', origin]:
            x_offset, y_offset = map(int, offset.split(','))
            dest_handle = z3.Complex(key)
            origin_handle = z3.Complex(origin)
            s.add(dest_handle == origin_handle + z3.ComplexVal(x_offset, y_offset))
        case _:
            raise RuntimeError()

with open('./day_07.txt', 'r') as data:
    for line in data.readlines():
        parse_line(line)

s.check()
m = s.model()

shovel = str(m[z3.Complex('SHOVEL')]).lstrip('complex.make(').rstrip(')').replace(' ', '')
x = str(m[z3.Complex('X')]).lstrip('complex.make(').rstrip(')').replace(' ', '')

print(f'Part 1: {shovel}\nPart 2: {x}')
