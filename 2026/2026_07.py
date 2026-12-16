from typing import Generator, Iterable, Tuple
from functools import cache
from fractions import Fraction


AT_TOKEN = 'at '
BETWEEN_TOKEN = 'between '
IS_TOKEN = ' is '
FROM_TOKEN = ' from '
AND_TOKEN = ' and '


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def parse(task_input: Iterable[str]) -> Generator[Tuple[str, str], None, None]:
    for line in task_input:
        name, rest = line.split(IS_TOKEN)
        yield name, rest


def parse_coordinate(value: str) -> Tuple[int, int]:
    return tuple(map(int, value.split(',')))


def solution_for_first_part(task_input: Iterable[str]) -> str:
    graph = { name: rest for name, rest in parse(task_input) }


    @cache
    def get_location(where: str) -> Tuple[int, int]:
        instruction = graph[where]

        if instruction is Tuple:
            return instruction

        if instruction.startswith(AT_TOKEN):
            return parse_coordinate(instruction[3:])

        if FROM_TOKEN in instruction:
            raw_delta, raw_a = instruction.split(FROM_TOKEN)
            a = get_location(raw_a)
            delta = parse_coordinate(raw_delta)

            return a[0] + delta[0], a[1] + delta[1]

        if instruction.startswith(BETWEEN_TOKEN):
            instruction = instruction[len(BETWEEN_TOKEN):]
            a, b = map(get_location, instruction.split(AND_TOKEN))

            return (
                a[0] + (b[0] - a[0]) // 2,
                a[1] + (b[1] - a[1]) // 2
            )

        raise Exception('Unknown state')


    result = get_location('SHOVEL')
    return f'{result[0]},{result[1]}'


example_input = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
'''.splitlines()

assert solution_for_first_part(example_input) == '10185,13797'

# The input is taken from: https://adventofcode.com/2026/day/7/input
task_input = list(load_input_file('input.07.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))


def solve_integer(equations):
    pivots = {}
    for coeffs, b in equations:
        row = {v: Fraction(k) for v, k in coeffs.items()}
        c = Fraction(b)

        for u in [u for u in row if u in pivots]:
            k = row.pop(u)
            rest, pc = pivots[u]
            for v, cv in rest.items():
                row[v] = row.get(v, 0) - k * cv
            c -= k * pc

        row = {v: k for v, k in row.items() if k}
        if not row:
            if c:
                return None
            continue

        p, k = row.popitem()
        rest = {v: cv / k for v, cv in row.items()}
        c /= k

        for q, (qrest, qc) in pivots.items():
            if kq := qrest.pop(p, 0):
                for v, cv in rest.items():
                    qrest[v] = qrest.get(v, 0) - kq * cv
                pivots[q] = (qrest, qc - kq * c)

        pivots[p] = (rest, c)

    return {p: c for p, (rest, c) in pivots.items() if not any(rest.values())}


def point_eq(coeffs, rhs):
    return [({(p, axis): c for p, c in coeffs.items()}, rhs[k]) for k, axis in enumerate("xy")]


equations = []
for name, rest in parse(task_input):
    if AT_TOKEN in rest:
        equations.extend(point_eq({name: 1}, tuple(map(int, rest[3:].split(',')))))
    elif BETWEEN_TOKEN in rest:
        a, c = rest[len(BETWEEN_TOKEN):].split(AND_TOKEN)
        equations.extend(point_eq({a: 1, c: 1, name: -2}, (0, 0)))
    elif FROM_TOKEN in rest:
        diff, b = rest.split(FROM_TOKEN)
        equations.extend(point_eq({name: 1, b: -1}, tuple(map(int, diff.split(',')))))

result = solve_integer(equations)
print(f"Solution for the second part: {result['X', 'x']},{result['X', 'y']}")
