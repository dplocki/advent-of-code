from typing import Generator, Iterable, Tuple, Set
from collections import deque
from functools import reduce
from operator import mul
from heapq import heapify, heappop, heappush


NEIGHBORS = (0, -1), (1, 0), (-1, 0), (0, 1)


def load_input_file(file_name: str) -> str:
    with open(file_name) as file:
        return file.read().rstrip()


def parse(task_input: Iterable[str]) -> Tuple[List[Tuple[int, int], List[Tuple[int, int]], List[Tuple[int, int]]]]:


    def parse_file_content(task_input: Iterable[str]) -> Generator[Tuple[int, int, int, int], None, None]:
        for schema_number, raw_schema in enumerate(task_input.split('\n\n')):
            for row, line in enumerate(raw_schema.splitlines()):
                for column, character in enumerate(line):
                    yield schema_number, row, column, character


    grids = [set()]
    grids_starts = [[]]
    grids_ends = [[]]

    last_schema_number = 0
    for schema_number, row, column, character in parse_file_content(task_input):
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

    return grids, grids_starts, grids_ends


def get_neighbors(grid: Set[Tuple[int, int]], row_index: int, column_index: int) -> Generator[Tuple[int, int], None, None]:
    for dr, dc in NEIGHBORS:
        neighborn = dr + row_index, dc + column_index
        if neighborn not in grid:
            yield dr + row_index, dc + column_index


def find_single_path(walls: Set[Tuple[int, int]], start: Tuple[int, int], end: Tuple[int, int]) -> int:
    to_check = deque([start])
    cost_so_far = dict()
    cost_so_far[start] = 0

    while to_check:
        row_index, column_index = to_check.pop()

        if (row_index, column_index) == end:
            return cost_so_far[row_index, column_index]

        for new_point in get_neighbors(walls, row_index, column_index):
            new_cost = cost_so_far[row_index, column_index] + 1

            if new_point not in cost_so_far or new_cost < cost_so_far[new_point]:
                cost_so_far[new_point] = new_cost
                to_check.appendleft(new_point)

    raise Exception('incorrect algorithm')


def solution_for_first_part(task_input: Iterable[str]) -> int:
    return reduce(mul, (
        sum(find_single_path(grid, start, end) for start, end in zip(starts, ends))
        for grid, starts, ends in zip(*parse(task_input))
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


def find_broadcast_path(walls: Set[Tuple[int, int]], starts: Tuple[Tuple[int, int]], ends: Tuple[Tuple[int, int]]) -> int:


    def max_distance_from_target(positions: Tuple[Tuple[int, int]]) -> int:
        return max(abs(p[0] - e[0]) + abs(p[1] - e[1]) for p, e in zip(positions, ends))


    positions = starts
    to_check = [ (max_distance_from_target(positions), positions) ] 
    heapify(to_check)

    cost_so_far = dict()
    cost_so_far[positions] = 0

    while to_check:
        _, positions = heappop(to_check)

        if positions == ends:
            return cost_so_far[positions]

        for dr, dc in NEIGHBORS:
            new_positions = []
            for old_position in positions:
                new_position = old_position[0] + dr, old_position[1] + dc
                if new_position in walls:
                    new_position = old_position

                new_positions.append(new_position)

            new_positions = tuple(new_positions)
            if positions == new_positions:
                continue

            new_cost = cost_so_far[positions] + 1

            if new_positions not in cost_so_far or new_cost < cost_so_far[new_positions]:
                cost_so_far[new_positions] = new_cost
                heappush(to_check, (new_cost + max_distance_from_target(new_positions), new_positions))

    raise Exception('incorrect algorithm')


def solution_for_second_part(task_input: Iterable[str]) -> int:
    return reduce(mul, (
        find_broadcast_path(grid, tuple(starts), tuple(ends))
        for grid, starts, ends in zip(*parse(task_input))
    ))


assert solution_for_second_part(example_input) == 21 * 16 * 34
print("Solution for the second part:", solution_for_second_part(task_input))
