from AoC.utils import solve
from bisect import bisect_left
from collections import Counter

PATTERN = "roygbv"


POSITIONS = {}
for i, point in enumerate(PATTERN):
    POSITIONS.setdefault(point, [i])


def solution(puzzle_input: list[str]) -> int:
    puzzle_input = puzzle_input[0]
    steps = -1
    position = 0
    for waypoint in puzzle_input:
        idx = POSITIONS[waypoint]
        j = bisect_left(idx, position)
        target = idx[j] if j < len(idx) else idx[0] + len(PATTERN)
        steps += target - position + 1
        position = (target + 1) % len(PATTERN)
    return steps


def solution_2(puzzle_input: list[str]) -> int:
    puzzle_input = puzzle_input[0]
    rank = {char: i for i, char in enumerate(PATTERN)}
    order = {char: (-i) % len(PATTERN) for char, i in rank.items()}
    counts = Counter(puzzle_input)
    sorted_input = "".join(char * counts[char] for char in sorted(counts, key=lambda x: order[x]))
    return solution(["r" + sorted_input])


solve(2, 1, solution, lambda x: x, ["obbvb"], 16)
solve(2, 2, solution_2, lambda x: x, ["rybryb"], 32)
