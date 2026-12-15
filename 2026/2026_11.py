from typing import Generator, Iterable, Tuple


def load_input_file(file_name: str) -> Generator[str, None, None]:
    with open(file_name) as file:
        yield from (line.rstrip() for line in file)


def parse(task_input: Iterable[str]) -> Tuple[int, ...]:


    def parse_value(token: str) -> str | int:
        return 'acc' if token == 'acc' else int(token)


    prefix_len = len('acc = ')
    for line in task_input:
        calculation_part = line[prefix_len:]
        split_by_if = calculation_part.split(' if acc ')

        if len(split_by_if) > 1:
            before_if, after_if = split_by_if
            
            before_if_tokens = before_if.split(' ')
            after_if_tokens = after_if.split(' ')

            yield (
                parse_value(before_if_tokens[0]),
                before_if_tokens[1],
                parse_value(before_if_tokens[2]),
                after_if_tokens[0],
                int(after_if_tokens[1]),
            )
        else:
            before_if = split_by_if[0]
            tokens = before_if.split(' ')

            yield (
                parse_value(tokens[0]),
                tokens[1],
                parse_value(tokens[2]),
            )


def solution_for_first_part(task_input: Iterable[str]) -> int:
    accumulator = 2026

    for line in parse(task_input):
        if len(line) > 3:
            second = accumulator if line[4] == 'acc' else line[4]

            if line[3] == '>':
                if accumulator <= second:
                    continue
            elif line[3] == '<':
                if accumulator >= second:
                    continue
            else:
                raise Exception('unknown operator')

        first = accumulator if line[0] == 'acc' else line[0]
        second = accumulator if line[2] == 'acc' else line[2]

        if line[1] == '+':
            accumulator = first + second
        elif line[1] == '-':
            accumulator = first - second
        else:
            raise Exception('unknown operator')

    return accumulator


example_input = '''acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
'''.splitlines()


assert solution_for_first_part(example_input) == 3545

# The input is taken from: https://adventofcode.com/2026/day/11/input
task_input = list(load_input_file('input.11.txt'))
print("Solution for the first part:", solution_for_first_part(task_input))


def solution_for_second_part(task_input: Iterable[str]) -> int:
    divisions = [(2026, 2026)]

    for line in reversed(list(parse(task_input))):
        new_divisions = []

        for left, right in divisions:
            if line[1] == '-':
                pre_left, pre_right = line[0] - right, line[0] - left
            elif line[1] == '+':
                pre_left, pre_right = left - line[2], right - line[2]
            else:
                raise Exception('Unknown')

            if len(line) > 3:
                if line[3] == '>':
                    new_divisions.append((max(pre_left, line[4] + 1), pre_right))
                    new_divisions.append((left, min(right, line[4])))
                elif line[3] == '<':
                    new_divisions.append((pre_left, min(pre_right, line[4] - 1)))
                    new_divisions.append((max(left, line[4]), right))
                else:
                    raise Exception('Unknown type')
            else:
                new_divisions.append((pre_left, pre_right))

        new_divisions.sort()

        divisions = []
        for left, right in new_divisions:
            if right < left:
                continue

            if divisions and left <= divisions[-1][1] + 1:
                divisions[-1] = (divisions[-1][0], max(right, divisions[-1][1]))
            else:
                divisions.append((left, right))

    return sum(r - l + 1 for l, r in divisions)


assert solution_for_second_part(example_input) == 40
print("Solution for the second part:", solution_for_second_part(task_input))
