from typing import Generator, Iterable, Tuple, Union, Dict


NEIGHBORS = {(0, -1), (1, 0), (-1, 0), (0, 1)}
PIPES = {
    '|': {(-1, 0), (1, 0)},
    '-': {(0, -1), (0, 1)},
    'F': {(1, 0), (0, 1)},
    '7': {(1, 0), (0, -1)},
    'L': {(-1, 0), (0, 1)},
    'J': {(-1, 0), (0, -1)},
}


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def parse(task_input: Iterable[str]) -> Generator[Tuple[int, int, str], None, None]:
    for row, line in enumerate(task_input):
        for column, character in enumerate(line):
            yield row, column, character


def find_matching_pipe(grid: Dict[Tuple[int, int], str], row: int, column: int) -> Union[None, str]:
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

    candidates = [
        pipe
        for pipe, ends in PIPES.items()
        if must_connect <= ends and not (ends & must_not_connect)
    ]

    return candidates[0] if len(candidates) == 1 else None


def solution_for_first_part(task_input: Iterable[str]) -> int:
    grid = { (r,c):v for r, c, v in parse(task_input) }
    rows = max(row for row, column in grid.keys())
    columns = max(column for row, column in grid.keys())

    grid[0,0] = 'F'
    grid[rows, 0] = 'L'
    grid[0, columns] = '7'
    grid[rows, columns] = 'J'

    added = 4
    while added > 0:
        added = 0

        for row in range(rows + 1):
            for column in range(columns + 1): 
                if grid[row, column] != '.':
                    continue

                pipe = find_matching_pipe(grid, row, column)
                if pipe is None:
                    continue

                grid[row, column] = pipe
                added += 1

    costs = {
        '#': 0,
        '.': 0,
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }

    return sum(
        costs[grid[row, column]] * (row + 1000 * column + 1) 
        for row in range(rows + 1)
        for column in range(columns + 1)
    )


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
