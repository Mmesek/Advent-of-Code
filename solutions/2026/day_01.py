from AoC.utils import solve

from collections import Counter

example = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""".splitlines()


def solution(puzzle_input: list[str]) -> int:
    ids = Counter(puzzle_input).most_common(3)
    return ids[0][0] * ids[1][0] * ids[2][0]


def solution_2(puzzle_input: list[str]) -> int:
    ids = Counter(puzzle_input)
    ids = ids.most_common(len(ids))[-3:]
    return ids[0][0] * ids[1][0] * ids[2][0]


solve(1, 1, solution, lambda x: int(x), example, 186276)
solve(1, 2, solution_2, lambda x: int(x), example, 193050)
