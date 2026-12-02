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


def solution_for_first_part(task_input: Iterable[str]) -> int:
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


solution_for_first_part('obbvb') == 16
solution_for_first_part('roygbv') == 11
solution_for_first_part('vbgyor') == 30
solution_for_first_part('vvvvvv') == 35

# The input is taken from: https://adventofcode.com/2026/day/2/input
task_input = list(load_input_file('input.02.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))
