from typing import Generator, Iterable, Tuple


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def parse(task_input: Iterable[str]) -> Generator[Tuple[int, int, str], None, None]:
    for row, line in enumerate(task_input):
        for column, character in enumerate(line):
            yield row, column, character


def solution_for_first_part(task_input: Iterable[str]) -> int:
    grid = { (r,c):v for r, c, v in parse(task_input) }
    rows = max(row for row, column in grid.keys())
    columns = max(column for row, column in grid.keys())
    all_tiles = set('F7LJ|-')

    for i in range(rows):
        grid[i, -1] = '#'
        grid[i, columns + 1] = '#'

    for i in range(columns):
        grid[-1, i] = '#'
        grid[rows + 1, i] = '#'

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

                imposible = set()

                if grid[row - 1, column] in '#L-J':
                    imposible.add('L')
                    imposible.add('|')
                    imposible.add('J')

                if grid[row + 1, column] in '#7-F':
                    imposible.add('7')
                    imposible.add('|')
                    imposible.add('F')

                if grid[row, column - 1] in '#|7J':
                    imposible.add('-')
                    imposible.add('7')
                    imposible.add('J')

                if grid[row, column + 1] in '#|LF':
                    imposible.add('-')
                    imposible.add('F')
                    imposible.add('L')

                posible = all_tiles - imposible
                if len(posible) == 1:
                    grid[row, column] = posible.pop()
                    added += 1
                
                elif grid[row, column - 1] in '-LF' and grid[row, column + 1] in '-J7':
                    grid[row, column] = '-'
                    added += 1
                
                elif grid[row - 1, column] in '|F7' and grid[row + 1, column] in '|LJ':
                    grid[row, column] = '|'
                    added += 1

                elif grid[row - 1, column] in '|F7' and grid[row, column - 1] in '-LF':
                    grid[row, column] = 'J'
                    added += 1

                elif grid[row - 1, column] in '|F7' and grid[row, column + 1] in '-J7':
                    grid[row, column] = 'L'
                    added += 1

                elif grid[row, column + 1] in '-J7' and grid[row + 1, column] in '|LJ':
                    grid[row, column] = 'F'
                    added += 1

                elif grid[row, column -1] in '-LF' and grid[row + 1, column] in '|LJ':
                    grid[row, column] = '7'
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

solution_for_first_part(example_input_1) == 290521
solution_for_first_part(example_input_2) == 1853455

# The input is taken from: https://adventofcode.com/2026/day/9/input
task_input = list(load_input_file('input.09.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))
