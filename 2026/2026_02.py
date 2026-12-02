from typing import Generator, Iterable, Tuple
import re
import itertools
import os
import collections
import subprocess


WAYPOINTS_MAP = 'roygbv'
WAYPOINTS_MAP_LENGTH = len(WAYPOINTS_MAP)


def load_input_file(file_name: str) -> str:
    with open(file_name) as file:
        return file.read().rstrip()


def solution_for_first_part(task_input: str) -> int:
    pattern = WAYPOINTS_MAP
    result = 0
    place_on_pattern = 0

    for letter in task_input:
        next_position = WAYPOINTS_MAP.index(letter)

        if next_position > place_on_pattern:
            result += next_position - place_on_pattern
        else:
            result += WAYPOINTS_MAP_LENGTH - place_on_pattern + next_position

        place_on_pattern = next_position

    return result


assert solution_for_first_part('obbvb') == 16
assert solution_for_first_part('roygbv') == 11
assert solution_for_first_part('vbgyor') == 30
assert solution_for_first_part('vvvvvv') == 35

# The input is taken from: https://adventofcode.com/2026/day/2/input
task_input = list(load_input_file('input.02.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))


def distance(place_on_pattern: int, next_letter: str) -> int:
    next_position = WAYPOINTS_MAP.index(next_letter)

    if next_position > place_on_pattern:
        return next_position - place_on_pattern
    else:
        return WAYPOINTS_MAP_LENGTH - place_on_pattern + next_position


def solution_for_second_part(task_input: str) -> int:
    result = 0
    place_on_pattern = 0
    instructions = collections.Counter(task_input)

    while len(instructions) > 0:
        possibilities = [(distance(place_on_pattern, letter), letter) for letter in instructions]
        possibilities.sort(key=lambda x: x[0], reverse=True)
        next_position, letter = possibilities[0]

        instructions[letter] -= 1
        if instructions[letter] == 0:
            del instructions[letter]

        place_on_pattern = WAYPOINTS_MAP.find(letter)
        result += next_position

    return result


assert solution_for_second_part('rybryb') == 32 
assert solution_for_second_part('vrvbvg') == 33
assert solution_for_second_part('groovyyoyo') == 55
assert solution_for_second_part('roygbvroygbvroygbv') == 103

print("Solution for the second part:", solution_for_second_part(task_input))
