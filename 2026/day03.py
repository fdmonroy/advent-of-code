"""Day 3: https://adventofcode.com/2026/day/3."""

from collections import defaultdict

import aocd


def setup(text: str) -> list[list[bool]]:
    return [[char == "#" for char in row] for row in text.split()]


def count_axis_aligned_squares(grid: list[list[bool]]) -> int:
    m, n = len(grid), len(grid[0])

    second_vertex: defaultdict[int, set[int]] = defaultdict(set)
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


def count_tilted_squares(grid: list[list[bool]]) -> int:
    trees = [
        (i, j) for i, row in enumerate(grid) for j, is_tree in enumerate(row) if is_tree
    ]
    tree_set = set(trees)

    squares = 0
    for idx, (i0, j0) in enumerate(trees):
        for i1, j1 in trees[idx + 1 :]:
            dx, dy = i1 - i0, j1 - j0
            # Unique top-most vertex + down-right neighbor avoids double-counting.
            if (
                dx > 0
                and dy > 0
                and (i0 + dy, j0 - dx) in tree_set
                and (i1 + dy, j1 - dx) in tree_set
            ):
                squares += 1

    return squares


def part_a(text: str) -> str:
    grid = setup(text)
    return str(count_axis_aligned_squares(grid))


def part_b(text: str) -> str:
    grid = setup(text)
    return str(count_axis_aligned_squares(grid) + count_tilted_squares(grid))


if __name__ == "__main__":
    data = aocd.get_data(day=3, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    # aocd.submit(ans_a, part="a", day=3, year=2026)
    ans_b = part_b(data)
    print(ans_b)
    # aocd.submit(ans_b, part="b", day=3, year=2026)
