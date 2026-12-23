"""Day 6: https://adventofcode.com/2026/day/6."""

from collections import defaultdict, deque
from collections.abc import Iterable
from math import sqrt

import aocd

GRID_NEIGHBORS_IN_CORNER = 2
GRID_MAX_NEIGHBORS = 4


def setup(text: str) -> dict[int, set[int]]:
    adj: dict[int, set[int]] = defaultdict(set)
    entries = text.split()
    for entry in entries:
        id_str, neighbors_str = entry.split(sep="-")
        id_ = int(id_str)
        for neighbor_str in neighbors_str.split(sep=","):
            neighbor = int(neighbor_str)
            adj[id_].add(neighbor)
            adj[neighbor].add(id_)
    return adj


def get_corners(adj: dict[int, set[int]]) -> set[int]:
    corners: set[int] = set()
    for id_, neighbors in adj.items():
        if len(neighbors) == GRID_NEIGHBORS_IN_CORNER:
            corners.add(id_)
    return corners


def is_adjacent_corner(adj: dict[int, set[int]], a: int, b: int) -> bool:
    return points_distance(adj, a, b) < sqrt(len(adj))


def points_distance(adj: dict[int, set[int]], a: int, b: int) -> int:
    visited_depths: dict[int, int] = {}
    queue = deque([(a, 0), (b, 0)])
    while queue:
        id_, depth = queue.popleft()
        if id_ in visited_depths:
            return visited_depths[id_] + depth
        visited_depths[id_] = depth
        for neighbor in adj[id_]:
            if neighbor not in visited_depths:
                queue.append((neighbor, depth + 1))
    raise ValueError("A cannot reach B")


def find_points(adj: dict[int, set[int]], ids: Iterable[int]) -> list[tuple[int, int]]:
    size = int(sqrt(len(adj)))
    corners = tuple(get_corners(adj))
    a = corners[0]
    b = corners[1] if is_adjacent_corner(adj, a, corners[1]) else corners[2]
    points: list[tuple[int, int]] = []
    for id_ in ids:
        d_a, d_b = points_distance(adj, a, id_), points_distance(adj, b, id_)
        points.append((((d_a + d_b - (size - 1)) // 2), (d_a - d_b + (size - 1)) // 2))
    return points


def part_a(text: str) -> int:
    adj = setup(text)
    corners = get_corners(adj)
    n = len(adj)
    if n == 1:
        return adj.keys()[0]
    queue = deque(corners)
    freq: dict[int, int] = defaultdict(int)
    while queue:
        id_ = queue.popleft()
        if freq[id_] == GRID_MAX_NEIGHBORS:
            return id_
        for neighbor in adj[id_]:
            if freq[neighbor] < 1:
                queue.append(neighbor)
            freq[neighbor] += 1
    raise ValueError("No solution")
    return -1


def part_b(text: str) -> int:
    adj = setup(text)
    print(find_points(adj, [2]))
    return -1


if __name__ == "__main__":
    data = aocd.get_data(day=6, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    aocd.submit(ans_a, part="a", day=6, year=2026)
    ans_b = part_b(data)
    # print(ans_b)
    # aocd.submit(ans_b, part="b", day=6, year=2026)
