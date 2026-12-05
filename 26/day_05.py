from abc import ABC, abstractmethod
from itertools import product


class Button(ABC):
    @abstractmethod
    def __call__(self, display: str) -> str:
        return display

class Append(Button):
    def __init__(self, value: str) -> None:
        self.value = value

    def __call__(self, display: str) -> str:
        if display == '0':
            display = str(self.value)
        elif len(display) < 4:
            display += str(self.value)
        return display

    def __repr__(self) -> str:
        return f'[{self.value}]'

class Multiply(Button):
    def __init__(self, value: str) -> None:
            self.value = int(value)
    
    def __call__(self, display: str) -> str:
        if len(potential := str(int(display) * self.value)) <= 4:
            display = potential
        return display

    def __repr__(self) -> str:
        return f'[*{self.value}]'

class Divide(Button):
    def __init__(self, value: str) -> None:
            self.value = int(value)
    
    def __call__(self, display: str) -> str:
        display = str(int(int(display) / self.value))
        return display

    def __repr__(self) -> str:
        return f'[/{self.value}]'

class Substitute(Button):
    def __init__(self, value_from: str, value_to: str) -> None:
            self.value_from = value_from
            self.value_to = value_to
    
    def __call__(self, display: str) -> str:
        display = display.replace(self.value_from, self.value_to)
        return display

    def __repr__(self) -> str:
        return f'[{self.value_from}->{self.value_to}]'

class Octal(Button):
    def __init__(self) -> None:
        pass

    def __call__(self, display: str) -> str:
        if len(potential := oct(int(display))[2:]) <= 4:
            display = potential
        return display

    def __repr__(self) -> str:
        return '[oct]'

class BackSpace(Button):
    def __init__(self) -> None:
        pass

    def __call__(self, display: str) -> str:
        if len(display) == 1:
            display = '0'
        else:
            display = display[:-1]
        return display

    def __repr__(self) -> str:
        return f'[bksp]'



def parse_button(token):
    match list(token):
        case '[', 'o', 'c', 't', ']':
            return Octal()
        case '[', 'b', 'k', 's', 'p', ']':
            return BackSpace()
        case ['[', '*', x, ']' ]:
            return Multiply(x)
        case ['[', '/', x, ']' ]:
            return Divide(x)
        case ['[', x, '-', '>', y, ']']:
            return Substitute(x, y)
        case ['[', x, ']']:
            return Append(x)
        case _:
            exit()

with open('./day_05.txt', 'r') as data:
    buttons = list(map(parse_button, data.read().split()))

possiblities = set()

for i in range(4):
    for combination in product(buttons, repeat=i):
        screen = '0'
        for button in combination:
            screen = button(screen)
        result = int(screen)
        possiblities.add(result)

sum_to_three = sum(possiblities)

changed = True

while changed:
    changed = False
    bases = frozenset(possiblities)
    for base in bases:
        for button in buttons:
            if (candidate := int(button(str(base)))) not in possiblities:
                changed = True
                possiblities.add(candidate)



print(f'Part 1: {sum_to_three}\nPart 2: {sum(possiblities)}')
