from typing import Generator, Iterable, Tuple
import re
import itertools
import os
import collections


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def check_pattern(pattern: str, barcode: str) -> bool:
    colours = list(pattern)
    size_pattern = len(pattern)

    for index, letter in enumerate(barcode):
        colour = colours[index % size_pattern]

        if colour == '?':
            colours[index % size_pattern] = letter
            continue

        if letter == '?':
            continue

        if colour == letter:
            continue

        return False

    return True


def find_the_shortest_pattern(barcode: str) -> int:
    for size in range(1, len(barcode) + 1):
        pattern = barcode[:size]

        if check_pattern(pattern, barcode):
            return size

    raise Exception('I cannot find pattern!')


def solution_for_first_part(task_input: Iterable[str]) -> int:
    lines = list(task_input)

    return sum(
        find_the_shortest_pattern(line)
        for line in lines
    )


example_input = '''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???'''.splitlines()

assert solution_for_first_part(example_input) == 16

# The input is taken from: https://adventofcode.com/2026/day/4/input
task_input = list(load_input_file('input.04.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))


def solution_for_second_part(task_input: Iterable[str]) -> int:
    line = ''.join(task_input)

    return find_the_shortest_pattern(line)


example_input = '''rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r'''.splitlines()

assert solution_for_second_part(example_input)
print("Solution for the second part:", solution_for_second_part(task_input))
