from typing import Generator, Iterable
from itertools import count, islice
from collections import deque
from functools import cache 


def load_input_file(file_name: str) -> str:
    with open(file_name) as file:
        return file.read().rstrip()


def parse(task_input: str) -> Generator[str, None, None]:
    for line in task_input.splitlines():
        yield line.split(': ')[1]


def return_password(task_input: Iterable[str], index_prefix: int = 0) -> str:
    tokens = list(parse(task_input))
    seed = tokens[0]
    seed_len = len(tokens[0])
    password_start = int(tokens[1])
    password_length = int(tokens[2])

    @cache
    def get_letter(index: int):
        length = seed_len

        if index <= length:
            return index

        step = 1
        while length + step < index:
            length += step
            step += 1

        offset = index - length - 1
        earlier_index = (step << 1) - 1 - offset

        return get_letter(earlier_index)


    return ''.join(
        seed[get_letter(index + index_prefix) - 1]
        for index in range(password_start, password_start + password_length)
    )


def solution_for_first_part(task_input: str) -> int:
    return return_password(task_input, 0)


example_input = '''Seed: abcde
Password start: 60
Password length: 8'''

assert solution_for_first_part(example_input) == 'dceacbed'

# The input is taken from: https://adventofcode.com/2026/day/8/input
task_input = load_input_file('input.08.txt')
print("Solution for the first part:", solution_for_first_part(task_input))


def solution_for_second_part(task_input: str) -> int:
    return return_password(task_input, 100_000_000_000_000)


assert solution_for_second_part(example_input) == 'edebcaac'
print("Solution for the second part:", solution_for_second_part(task_input))
