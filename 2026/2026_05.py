from typing import Generator, Iterable, Tuple
import re
import itertools
import collections


def load_input_file(file_name: str) -> str:
    with open(file_name) as file:
        return file.read().rstrip()


def parse(task_input: str) -> Generator[str, None, None]:
    tokens = task_input.split(' ')

    for line in tokens:
        yield line[1:-1]


def press_button(current: int, button: str) -> int:
    if button[0] == '*':
        return current * int(button[1:])

    elif button[0] == '/':
        return current // int(button[1:])

    elif '->' in button:
        a, b = button.split('->')
        return int(str(current).replace(a, b))

    elif button == 'oct':
        return int(str(oct(current))[2:])

    elif button == 'bksp':
        if current < 10:
            return 0

        return int(str(current)[:-1])

    if current == 0:
        return int(button)

    return int(str(current) + button)


def solution_for_first_part(task_input: Iterable[str]) -> int:
    buttons = list(parse(task_input))

    results = set()
    for button_a in buttons:
        current_a = press_button(0, button_a)

        for button_b in buttons:
            current_b = press_button(current_a, button_b)

            for button_c in buttons:
                current_c = press_button(current_b, button_c)
                results.add(current_c)

    return sum(results)


example_input = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''

assert solution_for_first_part(example_input) == 4268

# The input is taken from: https://adventofcode.com/2026/day/5/input
task_input = load_input_file('input.05.txt')
print("Solution for the first part:", solution_for_first_part(task_input))
