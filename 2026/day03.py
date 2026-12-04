"""Day 3: https://adventofcode.com/2026/day/3."""

from collections import defaultdict

import aocd


def setup(text: str) -> list[list[bool]]:
    return [[1 if char == "#" else 0 for char in row] for row in text.split()]


def rotate_coords(x: int, y: int, size: int) -> tuple[int, int]:
    # rotated_x =
    # rotated_y =
    # return rotated_x, rotated_y
    raise NotImplementedError


def count_squares_in_grid(grid: list[list[bool]], offset: int = 0) -> int:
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
    for i in range(m):
        for j in range(n):
            if grid[i][j]:
                for k in second_vertex[i]:
                    size = j - k
                    third_vertex[(i + size, k)].add(size)
                for size in third_vertex[(i, j)]:
                    fourth_vertex[(i, j + size)] += 1
                squares += fourth_vertex[(i, j)]
                second_vertex[i].add(j)

    return squares


def part_a(text: str) -> str:
    grid = setup(text)
    squares = count_squares_in_grid(grid, offset=0)
    return str(squares)


def part_b(text: str) -> str:
    grid = setup(text)
    n = len(grid)
    squares = 0
    for offset in range(n):
        squares += count_squares_in_grid(grid, offset)
    return str(squares)


if __name__ == "__main__":
    data = aocd.get_data(day=3, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    # aocd.submit(ans_a, part="a", day=3, year=2026)
    # ans_b = part_b(data)
    # print(ans_b)
    # aocd.submit(ans_b, part="b", day=3, year=2026)
