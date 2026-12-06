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


def solution_for_first_part(task_input: Iterable[str]) -> int:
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
