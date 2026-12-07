from typing import Generator, Iterable, Tuple
from functools import cache


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def parse(task_input: Iterable[str]) -> Generator[Tuple[str, str], None, None]:
    for line in task_input:
        name, rest = line.split(' is ')
        yield name, rest


def parse_coordinate(value: str) -> Tuple[int, int]:
    return tuple(map(int, value.split(',')))



def solution_for_first_part(task_input: Iterable[str]) -> int:
    graph = { name: rest for name, rest in parse(task_input) }


    @cache
    def get_location(where: str) -> Tuple[int, int]:
        instruction = graph[where]

        if instruction is Tuple:
            return instruction

        if instruction.startswith('at '):
            return parse_coordinate(instruction[3:])

        if ' from ' in instruction:
            raw_delta, raw_a = instruction.split(' from ')
            a = get_location(raw_a)
            delta = parse_coordinate(raw_delta)

            return a[0] + delta[0], a[1] + delta[1]

        if instruction.startswith('between '):
            instruction = instruction[len('between '):]
            a, b = map(get_location, instruction.split(' and '))

            return (
                a[0] + (b[0] - a[0]) // 2,
                a[1] + (b[1] - a[1]) // 2
            )

        raise Exception('Unknown state')


    result = get_location('SHOVEL')
    return f'{result[0]},{result[1]}'


example_input = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
'''.splitlines()

assert solution_for_first_part(example_input) == '10185,13797'

# The input is taken from: https://adventofcode.com/2026/day/7/input
task_input = list(load_input_file('input.07.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))
