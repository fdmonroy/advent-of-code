"""Day 6: https://adventofcode.com/2026/day/6."""

from collections import defaultdict, deque

import aocd

GRID_NEIGHBORS_IN_CORNER = 2
GRID_CENTER_APPEARANCES = 4


def setup(text: str) -> tuple[dict[int, set[int]], set[int]]:
    adj: dict[int, set[int]] = defaultdict(set)
    corners: set[int] = set()
    entries = text.split()
    for entry in entries:
        id_str, neighbors_str = entry.split(sep="-")
        id_ = int(id_str)
        for neighbor_str in neighbors_str.split(sep=","):
            neighbor = int(neighbor_str)
            adj[id_].add(neighbor)
            adj[neighbor].add(id_)
    for id_, neighbors in adj.items():
        if len(neighbors) == GRID_NEIGHBORS_IN_CORNER:
            corners.add(id_)
    return adj, corners


def part_a(text: str) -> int:
    adj, corners = setup(text)
    n = len(adj)
    if n == 1:
        return adj.keys()[0]
    queue = deque(corners)
    freq: dict[int, int] = defaultdict(int)
    while queue:
        id_ = queue.popleft()
        if freq[id_] == GRID_CENTER_APPEARANCES:
            return id_
        for neighbor in adj[id_]:
            if freq[neighbor] < 1:
                queue.append(neighbor)
            freq[neighbor] += 1
    raise ValueError("No solution")
    return ""


def part_b(text: str) -> str:
    raise NotImplementedError


if __name__ == "__main__":
    data = aocd.get_data(day=6, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    aocd.submit(ans_a, part="a", day=6, year=2026)
    # ans_b = part_b(data)
    # print(ans_b)
    # aocd.submit(ans_b, part="b", day=6, year=2026)
