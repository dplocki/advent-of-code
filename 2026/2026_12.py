from typing import Generator, Iterable, Tuple
from math import floor
from functools import cache
from collections import deque
from heapq import heappush, heappop


NORTH, EAST, SOUTH, WEST = range(4)
NEIGHBORS = (-1, 0), (0, 1), (1, 0), (0, -1),


def load_input_file(file_name: str) -> str:
    with open(file_name) as file:
        return file.read().rstrip()


def parse(task_input: str):
    for room_part in task_input.split('\n\n\n'):
        raw_label, layout, room = room_part.split('\n\n')

        label = raw_label.split(' ')[1][1:2]
            
        recursive_grid = {}
        for r, row in enumerate(layout.splitlines()) :
            for c, val in enumerate(row):
                recursive_grid[r, c] = val

        mundane_grid = set()
        for r, row in enumerate(room.splitlines()):
            for c, val in enumerate(row):
                if val == '#':
                    mundane_grid.add((r, c))

        yield label, recursive_grid, mundane_grid


def solution_for_first_part(task_input: Iterable[str]) -> int:
    recursive_grids = {}
    mundane_grids = {}

    for label, layout_grid, room_grid in parse(task_input):
        recursive_grids[label] = layout_grid
        mundane_grids[label] = room_grid

    size = floor(len(recursive_grids['T']) ** 0.5)
    cache = {}


    def direction_to_point(direction: int) -> Tuple[int, int]:
        if direction == NORTH:
            return 0, size // 2
        elif direction == EAST:
            return size // 2, size - 1
        elif direction == SOUTH:
            return size - 1, size // 2
        elif direction == WEST:
            return size // 2, 0
        else:
            raise Exception('Unknown')


    def find_mundane_shortest_path(room_label: str, start_dir: int, end_dir: int) -> int | None:
        grid = mundane_grids[room_label]
        cost_so_far = {}

        start = direction_to_point(start_dir)
        end = direction_to_point(end_dir)

        cost_so_far = { start: 0 }
        to_check = deque()
        to_check.append(start)

        while to_check:
            point = to_check.pop()
            if point == end:
                return cost_so_far[point]

            for deltas in NEIGHBORS:
                new_point = point[0] + deltas[0], point[1] + deltas[1]
                if new_point in grid:
                    continue

                if new_point[0] >= size or new_point[0] < 0 or new_point[1] >= size or new_point[1] < 0:
                    continue

                new_cost = cost_so_far[point] + 1

                if new_point not in cost_so_far or new_cost < cost_so_far[new_point]:
                    cost_so_far[new_point] = new_cost
                    to_check.appendleft(new_point)

        return None


    def find_shortest_path(level: int, room_label: str, start_dir: int, end_dir: int) -> int | None:
        grid = recursive_grids[room_label]
        start = direction_to_point(start_dir)
        end = direction_to_point(end_dir)

        cost_so_far = {(start, start_dir): 0}
        queue = [(0, False, start, start_dir)]

        while queue:
            current_cost, finished, point, entry_direction = heappop(queue)

            if finished:
                return current_cost

            if current_cost > cost_so_far[point, entry_direction]:
                continue

            if point == end:
                cost = count_steps(level - 1, grid[point], entry_direction, end_dir)
                if cost is not None:
                    heappush(queue, (current_cost + cost, True, point, entry_direction))

            for new_direction, (dr, dc) in enumerate(NEIGHBORS):
                if new_direction == entry_direction:
                    continue

                new_point = point[0] + dr, point[1] + dc
                if not (0 <= new_point[0] < size and 0 <= new_point[1] < size):
                    continue

                cost = count_steps(level - 1, grid[point], entry_direction, new_direction)
                if cost is None:
                    continue

                new_cost = current_cost + cost
                key = new_point, (new_direction + 2) % 4
                if key not in cost_so_far or new_cost < cost_so_far[key]:
                    cost_so_far[key] = new_cost
                    heappush(queue, (new_cost, False, *key))

        return None


    def count_steps(level: int, room_label: str, start_dir: int, end_dir: int) -> int | None:
        key = level, room_label, start_dir, end_dir
        if key in cache:
            return cache[key]

        if level == 0:
            result = find_mundane_shortest_path(room_label, start_dir, end_dir)
            if result is not None:
                result += 1
        else:
            result = find_shortest_path(level, room_label, start_dir, end_dir)

        cache[key] = result
        cache[level, room_label, end_dir, start_dir] = result
        return result


    return count_steps(9, 'T', WEST, EAST) - 1


example_input = '''Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##'''


assert solution_for_first_part(example_input) == 19472200

# The input is taken from: https://adventofcode.com/2026/day/12/input
task_input = load_input_file('input.12.txt')
print("Solution for the first part:", solution_for_first_part(task_input))
