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


def safe_press_button(current: int, button: str) -> int:
    result = press_button(current, button)

    if result >= 10000:
        return current
    
    return result


def solution_for_second_part(task_input: Iterable[str]) -> int:
    buttons = list(parse(task_input))
    results = set()
    to_check = [0]

    while to_check:
        current = to_check.pop()
        if current in results:
            continue

        results.add(current)
        for button in buttons:
            to_check.append(safe_press_button(current, button))

    return sum(results)


assert solution_for_second_part(example_input) == 35332647
print("Solution for the secon part:", solution_for_second_part(task_input))
