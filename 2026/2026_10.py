from typing import Generator, Iterable, Tuple, Set
from collections import deque
from functools import reduce
from operator import mul


NEIGHBORS = (0, -1), (1, 0), (-1, 0), (0, 1)


def load_input_file(file_name: str) -> str:
    with open(file_name) as file:
        return file.read().rstrip()


def parse(task_input: Iterable[str]) -> Generator[Tuple[int, int, int, int], None, None]:
    for schema_number, raw_schema in enumerate(task_input.split('\n\n')):
        for row, line in enumerate(raw_schema.splitlines()):
            for column, character in enumerate(line):
                yield schema_number, row, column, character


def get_neighbors(grid: Set[Tuple[int, int]], row_index: int, column_index: int) -> Generator[Tuple[int, int], None, None]:
    for dr, dc in NEIGHBORS:
        neighborn = dr + row_index, dc + column_index
        if neighborn not in grid:
            yield dr + row_index, dc + column_index


def find_path(grid: Set[Tuple[int, int]], start, end):
    to_check = deque([start])
    cost_so_far = dict()
    cost_so_far[start] = 0

    while to_check:
        row_index, column_index = to_check.pop()

        if (row_index, column_index) == end:
            return cost_so_far[row_index, column_index]

        for new_point in get_neighbors(grid, row_index, column_index):
            new_cost = cost_so_far[row_index, column_index] + 1

            if new_point not in cost_so_far or new_cost < cost_so_far[new_point]:
                cost_so_far[new_point] = new_cost
                to_check.appendleft(new_point)

    raise Exception('incorrect algorithm')


def solution_for_first_part(task_input: Iterable[str]) -> int:
    grids = [set()]
    grids_starts = [[]]
    grids_ends = [[]]

    last_schema_number = 0
    for schema_number, row, column, character in parse(task_input):
        if schema_number > last_schema_number:
            grids.append(set())
            grids_starts.append([])
            grids_ends.append([])
            last_schema_number += 1

        if character == 'S':
            grids_ends[-1].append((row, column))
        elif character == '@':
            grids_starts[-1].append((row, column))
        elif character == '#':
            grids[-1].add((row, column))

    return reduce(mul, (
        sum(find_path(grid, start, end) for start, end in zip(starts, ends))
        for grid, starts, ends in zip(grids, grids_starts, grids_ends)
    ))


example_input = '''###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################'''

assert solution_for_first_part(example_input) == 48384

# The input is taken from: https://adventofcode.com/2026/day/10/input
task_input = load_input_file('input.10.txt')
print("Solution for the first part:", solution_for_first_part(task_input))
