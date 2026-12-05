"""Day 3: https://adventofcode.com/2026/day/3."""

from collections import defaultdict
from enum import Enum

import aocd


class Direction(Enum):
    CLOCKWISE = 1
    COUNTER_CLOCKWISE = 2


def setup(text: str) -> list[list[bool]]:
    return [[1 if char == "#" else 0 for char in row] for row in text.split()]


def to_indexes(point: tuple[float, float], n: int) -> tuple[int, int]:
    center = (n - 1) / 2
    return (round(point[0] + center), round(-point[1] + center))


def to_point(i: int, j: int, n: int) -> tuple[float, float]:
    center = (n - 1) / 2
    return (i - center, -(j - center))


def rotate_point(
    point: tuple[float, float],
    step: int = 0,
    direction: Direction = Direction.CLOCKWISE,
) -> tuple[float, float]:
    x, y = point
    r = max(abs(x), abs(y))
    if r == 0:
        return point

    steps = 2 * r
    perimeter = 4 * steps

    if y == r and x < r:
        t = x + r
    elif x == r and y > -r:
        t = steps + (r - y)
    elif y == -r and x > -r:
        t = 2 * steps + (r - x)
    else:
        t = 3 * steps + (y + r)

    delta = step if direction == Direction.CLOCKWISE else -step
    t_new = (t + delta) % perimeter

    if t_new < steps:
        return (-r + t_new, r)
    if t_new < 2 * steps:
        return (r, r - (t_new - steps))
    if t_new < 3 * steps:
        return (r - (t_new - 2 * steps), -r)
    return (-r, -r + (t_new - 3 * steps))


def rotate_indexes(
    i: int, j: int, n: int, step: int = 0, direction: Direction = Direction.CLOCKWISE
) -> tuple[int, int]:
    point = to_point(i, j, n)
    rotated_point = rotate_point(point, step, direction)
    return to_indexes(rotated_point, n)


def count_squares(grid: list[list[bool]], offset: int = 0) -> int:
    m, n = len(grid), len(grid[0])
    if not m == n:
        raise ValueError(f"Expected grid to be squared but got dimensions ({m}, {n}).")
    if not offset < n:
        raise ValueError(f"Expected offset to be < {n} but got {offset}.")

    second_vertex: defaultdict[int, set[int]] = defaultdict(set)  # change to tuple
    third_vertex: defaultdict[tuple[int, int], set[int]] = defaultdict(set)
    fourth_vertex: defaultdict[tuple[int, int], int] = defaultdict(int)

    squares = 0
    for r in range(n):
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    for k in second_vertex[i]:
                        size = j - k
                        third_vertex[rotate_indexes(i + size, k, n, r)].add(size)
                    for size in third_vertex[rotate_indexes(i, j, n, r)]:
                        fourth_vertex[rotate_indexes(i, j + size, n, r)] += 1
                    squares += fourth_vertex[rotate_indexes(i, j, n, r)]
                    second_vertex[i].add(j)

    return squares


def part_a(text: str) -> str:
    grid = setup(text)
    squares = count_squares(grid, offset=0)
    return str(squares)


def part_b(text: str) -> str:
    grid = setup(text)
    n = len(grid)
    squares = 0
    for offset in range(n):
        squares += count_squares(grid, offset)
    return str(squares)


if __name__ == "__main__":
    data = aocd.get_data(day=3, year=2026)
    # ans_a = part_a(data)
    # print(ans_a)
    # aocd.submit(ans_a, part="a", day=3, year=2026)
    print(rotate_indexes(1, 1, 5, 0))
    print(rotate_indexes(1, 1, 5, 1))
    print(rotate_indexes(1, 1, 5, 2))
    print(rotate_indexes(1, 1, 5, 3))
    print(rotate_indexes(1, 1, 6, 0))
    print(rotate_indexes(1, 1, 6, 1))
    print(rotate_indexes(1, 1, 6, 2))
    print(rotate_indexes(1, 1, 6, 3))
    # ans_b = part_b(data)
    # print(ans_b)
    # aocd.submit(ans_b, part="b", day=3, year=2026)
