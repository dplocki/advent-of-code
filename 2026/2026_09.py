from typing import Generator, Iterable, Tuple, Union, Dict


NEIGHBORS = {(0, -1), (1, 0), (-1, 0), (0, 1)}
PIPES_COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
PIPES = {
    '|': { (-1, 0): (1, 0), (1, 0): (-1, 0) },
    '-': { (0, -1): (0, 1), (0, 1): (0, -1) },
    'F': { (1, 0): (0, 1), (0, 1): (1, 0) },
    '7': { (1, 0): (0, -1), (0, -1): (1, 0) },
    'L': { (-1, 0): (0, 1), (0, 1): (-1, 0) },
    'J': { (-1, 0): (0, -1), (0, -1): (-1, 0)},
}


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def parse(task_input: Iterable[str]) -> Generator[Tuple[int, int, str], None, None]:
    for row, line in enumerate(task_input):
        for column, character in enumerate(line):
            yield row, column, character


def get_coordinates_weight(row: int, column: int) -> int:
    return row + 1000 * column + 1


def find_matching_pipe(grid, row: int, column: int) -> Union[None, str]:
    must_connect = set()
    must_not_connect = set()

    for dr, dc in NEIGHBORS:
        tile = grid.get((row + dr, column + dc))
        if tile == '.':
            continue

        if tile in PIPES and (-dr, -dc) in PIPES[tile]:
            must_connect.add((dr, dc))
        else:
            must_not_connect.add((dr, dc))

    return [
        pipe
        for pipe, ends in PIPES.items()
        if must_connect <= set(ends) and not (set(ends) & must_not_connect)
    ]
    

def build_grid(task_input: Iterable[str]) -> Tuple[Dict[Tuple[int, int], str], int, int]:
    grid = { (r,c):v for r, c, v in parse(task_input) }
    rows = max(row for row, column in grid.keys())
    columns = max(column for row, column in grid.keys())

    grid[0,0] = 'F'
    grid[rows, 0] = 'L'
    grid[0, columns] = '7'
    grid[rows, columns] = 'J'


    def find_single_matching_pipe(row, column):
        candidates = find_matching_pipe(grid, row, column)
        return candidates[0] if len(candidates) == 1 else None


    added = True
    while added:
        added = False

        for row in range(rows + 1):
            for column in range(columns + 1): 
                if grid[row, column] != '.':
                    continue

                pipe = find_single_matching_pipe(row, column)
                if pipe is None:
                    continue

                grid[row, column] = pipe
                added = True

    return grid


def solution_for_first_part(task_input: Iterable[str]) -> int:
    grid = build_grid(task_input)

    costs_table = PIPES_COST | { '#': 0, '.': 0, }

    return sum(costs_table[value] * (row + 1000 * column + 1) for (row, column), value in grid.items())


example_input_1 = '''...#..
......
F...F.
L..7..
......
...#..'''.splitlines()

example_input_2 = '''..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........'''.splitlines()

assert solution_for_first_part(example_input_1) == 290521
assert solution_for_first_part(example_input_2) == 1853455

# The input is taken from: https://adventofcode.com/2026/day/9/input
task_input = list(load_input_file('input.09.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))


def get_missing_elements(grid, row, column):
    result = set()
    to_check = [(row, column)]

    while to_check:
        row, column = to_check.pop()
        if grid.get((row, column)) != '.':
            continue

        if (row, column) in result:
            continue

        result.add((row, column))
        for rd, cd in NEIGHBORS:
            to_check.append((row + rd, column + cd))
            
    return result


def backtrack(grid, missing_elements):
    if len(missing_elements) == 0:
        return True

    row, column = missing_elements.pop()

    for pipe in find_matching_pipe(grid, row, column):
        grid[row, column] = pipe

        result = backtrack(grid, missing_elements)
        if result:
            return True

        grid[row, column] = '.'
        
    missing_elements.add((row, column))

    return False

def visualization(point_dictionary):
    rows = [row for row, column in point_dictionary.keys()]
    columns = [column for row, column in point_dictionary.keys()]
    max_rows = max(rows)
    max_columns = max(columns)
    min_rows = min(rows)
    min_columns = min(columns)

    for row in range(min_rows, max_rows + 1):
        for column in range(min_columns, max_columns + 1):
            print(point_dictionary[row, column], end='')

        print()


def solution_for_second_part(task_input: Iterable[str]) -> int:
    grid = build_grid(task_input)
    cells = sorted(p for p, t in grid.items() if t == '.')
    total = sum(1 for t in grid.values() if t != '#')

    def walk() -> int:
        prev, (r, c) = (0, 0), (0, 1)
        value, steps = 0, 1
        while (r, c) != (0, 0):
            tile = grid[r, c]
            step = PIPES.get(tile, {}).get((prev[0] - r, prev[1] - c))
            if step is None or steps > total:
                return None

            value += PIPES_COST[tile] * get_coordinates_weight(r, c)
            steps += 1
            prev, (r, c) = (r, c), (r + step[0], c + step[1])

        if PIPES.get(grid[0, 0], {}).get(prev) != (0, 1) or steps != total:
            return None

        return value + PIPES_COST[grid[0, 0]] * get_coordinates_weight(0, 0)


    def closes_small_loop(row: int, column: int) -> bool:
        dr, dc = next(iter(PIPES[grid[row, column]]))
        prev, (cr, cc), length = (column), (row + dr, column + dc), 1
        while (cr, cc) != (row, column):
            tile = grid.get((cr, cc))
            if tile not in PIPES:
                return False

            step = PIPES[tile].get((prev[0] - cr, prev[1] - cc))
            if step is None:
                return False

            prev, (cr, cc) = (cr, cc), (cr + step[0], cc + step[1])
            length += 1

        return length < total


    def backtrack(cell_index: int) -> int:
        if cell_index == len(cells):
            return walk()

        r, c = cells[cell_index]
        for pipe in find_matching_pipe(grid, r, c):
            grid[r, c] = pipe
            if closes_small_loop(r, c):
                continue

            result = backtrack(cell_index + 1)
            if result is not None:
                return result

        grid[r, c] = '.'
        return None


    return backtrack(0)


assert solution_for_second_part(example_input_1) == 662985
assert solution_for_second_part(example_input_2) == 2663193


import sys


sys.setrecursionlimit(1_000_000)
print("Solution for the second part:", solution_for_second_part(task_input))
