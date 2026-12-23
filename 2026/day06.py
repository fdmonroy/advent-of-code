"""Day 6: https://adventofcode.com/2026/day/6."""

from collections import defaultdict, deque
from collections.abc import Iterable
from itertools import product
from math import isqrt
from typing import NamedTuple

import aocd

Point = tuple[int, int]


class Transform(NamedTuple):
    is_swapped: bool
    dr: int
    dc: int
    ox: int
    oy: int


TARGET_LIGHT: int = 2026
KNOWN_LIGHTS: dict[int, Point] = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
GRID_NEIGHBORS_IN_CORNER: int = 2
GRID_MAX_NEIGHBORS: int = 4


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


def bfs_distances(adj: dict[int, set[int]], start: int) -> dict[int, int]:
    dist: dict[int, int] = {start: 0}
    queue: deque[int] = deque([start])
    while queue:
        id_ = queue.popleft()
        next_depth = dist[id_] + 1
        for neighbor in adj[id_]:
            if neighbor not in dist:
                dist[neighbor] = next_depth
                queue.append(neighbor)
    return dist


def local_coords(adj: dict[int, set[int]], ids: Iterable[int]) -> list[Point]:
    size = isqrt(len(adj))
    corners = tuple(get_corners(adj))
    a = corners[0]
    dist_a = bfs_distances(adj, a)
    b = corners[1] if dist_a[corners[1]] < size else corners[2]
    dist_b = bfs_distances(adj, b)
    points: list[Point] = []
    for id_ in ids:
        da, db = dist_a[id_], dist_b[id_]
        row = (da + db - (size - 1)) // 2
        col = (da - db + (size - 1)) // 2
        points.append((row, col))
    return points


def orient_point(point: Point, dr: int, dc: int, *, is_swapped: bool) -> Point:
    row, col = point
    if is_swapped:
        row, col = col, row
    return row * dr, col * dc


def get_transform(local_points: list[Point], global_points: list[Point]) -> Transform:
    if len(local_points) != len(global_points):
        raise ValueError(
            f"length of local_points ({len(local_points)}) "
            f"doesn't match length of global_points ({len(global_points)})"
        )
    if not local_points:
        raise ValueError("Should provide at least 1 point")
    gx0, gy0 = global_points[0]
    matches: list[Transform] = []
    for is_swapped, dr, dc in product((True, False), (1, -1), (1, -1)):
        u0, v0 = orient_point(local_points[0], dr, dc, is_swapped=is_swapped)
        ox, oy = gx0 - u0, gy0 - v0
        if all(
            (u + ox, v + oy) == (gx, gy)
            for (lr, lc), (gx, gy) in zip(
                local_points[1:], global_points[1:], strict=True
            )
            for u, v in (orient_point((lr, lc), dr, dc, is_swapped=is_swapped),)
        ):
            matches.append(Transform(is_swapped, dr, dc, ox, oy))
    if len(matches) != 1:
        raise ValueError(f"Expected 1 matching orientation, got {len(matches)}")
    return matches[0]


def part_a(text: str) -> int:
    adj = setup(text)
    corners = get_corners(adj)
    if len(adj) == 1:
        return next(iter(adj))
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


def part_b(text: str) -> str:
    adj = setup(text)
    all_local = local_coords(adj, [*KNOWN_LIGHTS, TARGET_LIGHT])
    local_known, target_local = all_local[:-1], all_local[-1]
    global_known = list(KNOWN_LIGHTS.values())
    transform = get_transform(local_known, global_known)
    u, v = orient_point(
        target_local, transform.dr, transform.dc, is_swapped=transform.is_swapped
    )
    return f"{u + transform.ox},{v + transform.oy}"


if __name__ == "__main__":
    data = aocd.get_data(day=6, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    aocd.submit(ans_a, part="a", day=6, year=2026)
    ans_b = part_b(data)
    print(ans_b)
    aocd.submit(ans_b, part="b", day=6, year=2026)
