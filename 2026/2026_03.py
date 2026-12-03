from typing import Generator, Iterable
import itertools


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def parse(task_input: Iterable[str]):
    for row, line in enumerate(task_input):
        for column, character in enumerate(line):
            if character == '#':
                yield row, column


def solution_for_first_part(task_input: Iterable[str]) -> int:
    points = set(parse(task_input))

    result = 0
    for (ar, ac), (br, bc) in itertools.permutations(points, 2):
        if ar != br:
            continue

        side_size = ac - bc
        if side_size <= 0:
            continue

        if (ar + side_size, ac) in points and (br + side_size, bc) in points:
            result += 1

    return result


example_input_1 = '''#.#.#
.....
#.#.#
.....
#.#.#'''.splitlines()

example_input_2 = '''#####
#####
#####
#####
#####'''.splitlines()

assert solution_for_first_part(example_input_1) == 5
assert solution_for_first_part(example_input_2) == 30

# The input is taken from: https://adventofcode.com/2026/day/3/input
task_input = list(load_input_file('input.03.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))


def solution_for_second_part(task_input: Iterable[str]) -> int:
    points = set(parse(task_input))

    squerts = set()

    for (ar, ac), (br, bc) in itertools.combinations(points, 2):
        dr = br - ar
        dc = bc - ac

        if (ar + dc, ac - dr) not in points:
            continue

        if (br + dc, bc - dr) not in points:
            continue

        sorted_rectangle = tuple(sorted(((ar, ac), (br, bc), (ar + dc, ac - dr), (br + dc, bc - dr))))
        if sorted_rectangle in squerts:
            continue

        squerts.add(sorted_rectangle)
        
    return len(squerts)


example_input_3 = '''..#....
....#..
.#....#
...#...
#....#.
..#....
....#..'''.splitlines()

example_input_4 = '''#.###
.##.#
##.##
.#.#.
.##.#'''.splitlines()

example_input_5 = '''#######
#######
#######
#######
#######
#######
#######'''.splitlines()

assert solution_for_second_part(example_input_3) == 6
assert solution_for_second_part(example_input_4) == 5
assert solution_for_second_part(example_input_5) == 196

print("Solution for the second part:", solution_for_second_part(task_input))
