"""Day 3: https://adventofcode.com/2026/day/3."""

import math
from collections import defaultdict
from enum import Enum

import aocd


class Direction(Enum):
    CLOCKWISE = 1
    COUNTER_CLOCKWISE = 2


def setup(text: str) -> list[list[bool]]:
    return [[1 if char == "#" else 0 for char in row] for row in text.split()]


def percent_to_angle(percent: float) -> float:
    raise NotImplementedError


def to_indexes(point: tuple[int, int], n: int) -> tuple[int, int]:
    offset = 0.5 if n % 2 == 0 else 0
    indexes = (point[0] + n / 2 - offset, (-1 * point[1]) + n / 2 - offset)
    return indexes


def to_point(i: int, j: int, n: int) -> tuple[int, int]:
    offset = 0.5 if n % 2 == 0 else 0
    return (i - n / 2 + offset, (j - n / 2 + offset) * -1)


def rotate_point(
    point: tuple[int, int], step: int = 0, direction: Direction = Direction.CLOCKWISE
) -> tuple[int, int]:
    steps = max(abs(point[0]), abs(point[1])) * 2 - 1
    print(f"Steps: {steps}")
    angle = (step * 90) / steps
    angle *= -1 if direction == Direction.CLOCKWISE else 1
    theta = math.radians(angle)
    # print(f"Steps: {steps}, Theta: {theta}")
    cos_a = math.cos(theta)
    sin_a = math.sin(theta)
    return (
        point[0] * cos_a - point[1] * sin_a,
        point[0] * sin_a + point[1] * cos_a,
    )


def snap_point(point: tuple[int, int], n: int) -> tuple[int, int]:
    # if rotated_point[0] <= 0 and rotated_point[1] >= 0:
    #     rotated_point = (rotated_point[0], rotated_point[1] - 0.5)
    # elif rotated_point[0] > 0 and rotated_point[1] >= 0:
    #     rotated_point = (rotated_point[0] - 0.5, rotated_point[1])
    dx = (0.5 if point[0] < 0 else -0.5) if False else 0
    dy = (0.5 if point[1] < 0 else -0.5) if False else 0
    snapped_point = (round(point[0] + dx), round(point[1] + dy))
    return snapped_point


def rotate_indexes(
    i: int, j: int, n: int, step: int = 0, direction: Direction = Direction.CLOCKWISE
) -> tuple[int, int]:
    print(f"Indexes: ({i}, {j})\nStep: {step}")
    point = to_point(i, j, n)
    rotated_point = rotate_point(point, step, direction)
    # snapped_point = snap_point(rotated_point, n)
    indexes = to_indexes(rotated_point, n)
    print(f"Point: {point}")
    print(f"Rotated Point{rotated_point}")
    # print(f"Snapped Point: {snapped_point}")
    print(f"New Indexes: {indexes}")
    return indexes


def count_squares(grid: list[list[bool]], offset: int = 0) -> int:
    # Validate input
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
    print()
    print(rotate_indexes(1, 1, 5, 1))
    print()
    print(rotate_indexes(1, 1, 5, 2))
    print()
    print(rotate_indexes(1, 1, 5, 3))
    print()
    print(rotate_indexes(1, 1, 6, 0))
    print()
    print(rotate_indexes(1, 1, 6, 1))
    print()
    print(rotate_indexes(1, 1, 6, 2))
    print()
    print(rotate_indexes(1, 1, 6, 3))
    # ans_b = part_b(data)
    # print(ans_b)
    # aocd.submit(ans_b, part="b", day=3, year=2026)
