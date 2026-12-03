"""Day 3: https://adventofcode.com/2026/day/3."""

from collections import defaultdict

import aocd


def setup(text: str) -> list[list[bool]]:
    return [[1 if char == "#" else 0 for char in row] for row in text.split()]


def part_a(text: str) -> str:
    grid = setup(text)
    m, n = len(grid), len(grid[0])

    second_vertex = defaultdict(set[int])  # int: set[int]
    third_vertex = defaultdict(set[int])  # tuple: set[int]
    fourth_vertex = defaultdict(int)  # tuple: int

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


def part_b(text: str) -> str:
    return text
    # raise NotImplementedError


if __name__ == "__main__":
    data = aocd.get_data(day=3, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    # aocd.submit(ans_a, part="a", day=3, year=2026)
    ans_b = part_b(data)
    # print(ans_b)
    # aocd.submit(ans_b, part="b", day=3, year=2026)
