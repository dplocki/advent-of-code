from typing import Generator, Iterable, Tuple
import itertools
import collections
import functools
import operator


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def parse(task_input: Iterable[str]) -> Generator[int, None, None]:
    yield from map(int, task_input)


def solution_for_first_part(task_input: Iterable[str]) -> int:
    counter = collections.Counter(parse(task_input))

    return functools.reduce(
        operator.mul,
        map(operator.itemgetter(0), counter.most_common()[:3])
    )


example_input = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
'''.splitlines()

assert solution_for_first_part(example_input) == 186276

# The input is taken from: https://adventofcode.com/2026/day/1/input
task_input = list(load_input_file('input.01.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))


def solution_for_second_part(task_input: Iterable[str]) -> int:
    counter = collections.Counter(parse(task_input))

    return functools.reduce(
        operator.mul,
        map(operator.itemgetter(0), counter.most_common()[-3:])
    )


assert solution_for_second_part(example_input) == 193050
print("Solution for the second part:", solution_for_second_part(task_input))
