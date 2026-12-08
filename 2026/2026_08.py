from typing import Generator, Iterable
from itertools import count, islice
from collections import deque


def load_input_file(file_name: str) -> str:
    with open(file_name) as file:
        return file.read().rstrip()


def parse(task_input: str) -> Generator[str, None, None]:
    for line in task_input.splitlines():
        yield line.split(': ')[1]


def solution_for_first_part(task_input: str) -> int:
    tokens = list(parse(task_input))
    seed = tokens[0]
    password_start = int(tokens[1])
    password_length = int(tokens[2])


    def buildpassword(seed: str) -> str:
        current_buffer = deque(seed)

        for i in current_buffer:
            yield i

        for step_size in count(1):
            for i in range(step_size - 1, -1, -1):
                current_buffer.append(current_buffer[i])
                yield current_buffer[i]

            current_buffer.popleft()


    return ''.join(
        islice(
                buildpassword(seed),
                password_start - 1,
                password_start - 1 + password_length))


example_input = '''Seed: abcde
Password start: 60
Password length: 8'''

assert solution_for_first_part(example_input) == 'dceacbed'

# The input is taken from: https://adventofcode.com/2026/day/8/input
task_input = load_input_file('input.08.txt')
print("Solution for the first part:", solution_for_first_part(task_input))
