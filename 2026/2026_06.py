from typing import Generator, Iterable, Tuple
import itertools
import collections


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def parse(task_input: Iterable[str]) -> Generator[Tuple[int, ...], None, None]:
    for line in task_input:
        start_node, tokens = line.split('-') 
        yield int(start_node), *map(int, tokens.split(','))


def build_grid(task_input: Iterable[str]) -> int:
    connections = collections.defaultdict(set)
    for nodes in parse(task_input):
        for i in nodes[1:]:
            connections[nodes[0]].add(i)
            connections[i].add(nodes[0])

    grid_size = int(len(connections) ** 0.5)
    borders = set(
        node
        for node, neigborns in connections.items()
        if len(neigborns) < 4
    )

    corner = next(b for b in borders if len(connections[b]) == 2)
    grid = { (0, 0): corner }
    grid[0, 1], grid[1, 0] = connections[corner]

    used = set(grid.values())

    for r in range(2, grid_size):
        element = next(b for b in borders if b not in used and b in connections[grid[r - 1, 0]])
        grid[r, 0] = element
        used.add(element)

    for c in range(2, grid_size):
        element = next(b for b in borders if b not in used and b in connections[grid[0, c - 1]])
        grid[0, c] = element
        used.add(element)

    for r in range(1, grid_size):
        for c in range(1, grid_size):
            element = (connections[grid[r, c - 1]] & connections[grid[r - 1, c]] - used).pop()
            grid[r, c] = element
            used.add(element)

    return grid_size, grid


def solution_for_first_part(task_input: Iterable[str]) -> int:
    grid_size, grid = build_grid(task_input)
    return grid[grid_size // 2, grid_size // 2]


example_input = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''.splitlines()

assert solution_for_first_part(example_input) == 6

# The input is taken from: https://adventofcode.com/2026/day/6/input
task_input = list(load_input_file('input.06.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))


def gauss(A: List[int], B: List[int]) -> List[int]:
    n = len(B)

    M = [A[i][:] + [B[i]] for i in range(n)]

    for i in range(n):
        max_row = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[max_row] = M[max_row], M[i]
        pivot = M[i][i]

        for j in range(i, n + 1):
            M[i][j] /= pivot

        for k in range(n):
            if k == i:
                continue

            factor = M[k][i]

            for j in range(i, n + 1):
                M[k][j] -= factor * M[i][j]

    return [M[i][n] for i in range(n)]


def solution_for_second_part(task_input: Iterable[str]) -> int:
    grid_size, grid = build_grid(task_input)
    grid_cordinates_for = {
        1: None,
        2: None,
        3: None,
        2026: None
    }

    for r ,c in grid:
        if grid[r, c] in grid_cordinates_for:
            grid_cordinates_for[grid[r, c]] = r, c

    grid_map = [ grid_cordinates_for[i] for i in range(1, 4)]

    A = [
        [x, y, 1.0]
        for x, y in grid_map
    ]

    intendet_map = [
        (47, 30),
        (29, 59),
        (56, 35),
    ]

    Bx = [p[0] for p in intendet_map]
    By = [p[1] for p in intendet_map]

    a, b, c = gauss(A, Bx)
    d, e, f = gauss(A, By)

    X, Y = grid_cordinates_for[2026]
    X2 = a * X + b * Y + c
    Y2 = d * X + e * Y + f

    return f'{int(X2)},{int(Y2)}'


print("Solution for the first part:", solution_for_second_part(task_input))
