from AoC.utils import solve


example = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82""".splitlines()


def wrap(n: int = 50, min_: int = 0, max_: int = 99):
    return ((n - min_) % (max_ - min_ + 1)) + min_


def wrap_count(n: int = 50, min_: int = 0, max_: int = 99):
    return abs((n - min_) // (max_ - min_ + 1))


def solution(puzzle_input: list[str]) -> int:
    position = 50
    zero = 0
    wrapped_zero = 0
    for line in puzzle_input:
        direction = line[0]
        distance = int(line[1:])
        if direction == "L":
            wrapped_zero += wrap_count(position - distance)
            position = wrap(position - distance)
        elif direction == "R":
            wrapped_zero += wrap_count(position + distance)
            position = wrap(position + distance)
        if position == 0:
            zero += 1

    return zero, wrapped_zero


solve(1, 1, solution, lambda x: x, example, (3, 6))
