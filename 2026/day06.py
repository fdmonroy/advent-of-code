"""Day 6: https://adventofcode.com/2026/day/6."""

from collections import defaultdict, deque
from collections.abc import Iterable
from math import sqrt

import aocd

Point = tuple[int, int]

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


def is_adjacent_corner(adj: dict[int, set[int]], a: int, b: int) -> bool:
    return lights_distance(adj, a, b) < sqrt(len(adj))


def lights_distance(adj: dict[int, set[int]], a: int, b: int) -> int:
    if a == b:
        return 0
    dist_a: dict[int, int] = {a: 0}
    dist_b: dict[int, int] = {b: 0}
    queue: deque[tuple[int, bool]] = deque([(a, True), (b, False)])
    while queue:
        id_, from_a = queue.popleft()
        own = dist_a if from_a else dist_b
        other = dist_b if from_a else dist_a
        next_depth = own[id_] + 1
        for neighbor in adj[id_]:
            if neighbor in other:
                return next_depth + other[neighbor]
            if neighbor not in own:
                own[neighbor] = next_depth
                queue.append((neighbor, from_a))
    raise ValueError("A cannot reach B")


def local_coords(adj: dict[int, set[int]], ids: Iterable[int]) -> list[Point]:
    size = int(sqrt(len(adj)))
    corners = tuple(get_corners(adj))
    a = corners[0]
    b = corners[1] if is_adjacent_corner(adj, a, corners[1]) else corners[2]
    points: list[Point] = []
    for id_ in ids:
        dist_a, dist_b = lights_distance(adj, a, id_), lights_distance(adj, b, id_)
        row = (dist_a + dist_b - (size - 1)) // 2
        col = (dist_a - dist_b + (size - 1)) // 2
        points.append((row, col))
    return points


def orient_point(point: Point, dr: int, dc: int, *, is_swapped: bool) -> Point:
    row, col = point
    if is_swapped:
        row, col = col, row
    return row * dr, col * dc


def get_transform(
    local_points: list[Point], global_points: list[Point]
) -> tuple[bool, int, int, int, int]:
    if len(local_points) != len(global_points):
        raise ValueError(
            f"length of local_points ({len(local_points)}) "
            f"doesn't match length of global_points ({len(global_points)})"
        )
    n = len(local_points)
    if n < 1:
        raise ValueError("Should provide at least 1 point")
    matches: list[tuple[bool, int, int, int, int]] = []
    options = [True, False]
    for is_swapped in options:
        for is_row_mirrored in options:
            for is_col_mirrored in options:
                x, y = global_points[0]
                dr = -1 if is_row_mirrored else 1
                dc = -1 if is_col_mirrored else 1
                trow, tcol = orient_point(
                    local_points[0], dr, dc, is_swapped=is_swapped
                )
                ox, oy = x - trow, y - tcol
                match = True
                for (lr, lc), (gx, gy) in zip(
                    local_points[1:], global_points[1:], strict=True
                ):
                    u, v = orient_point((lr, lc), dr, dc, is_swapped=is_swapped)
                    if (u + ox, v + oy) != (gx, gy):
                        match = False
                        break
                if match:
                    matches.append((is_swapped, dr, dc, ox, oy))
    if len(matches) != 1:
        raise ValueError(f"Expected 1 matching orientation, got {len(matches)}")
    return matches[0]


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


def part_b(text: str) -> str:
    adj = setup(text)
    all_local = local_coords(adj, [*KNOWN_LIGHTS, TARGET_LIGHT])
    local_known, target_local = all_local[:-1], all_local[-1]
    global_known = list(KNOWN_LIGHTS.values())
    is_swapped, dr, dc, ox, oy = get_transform(local_known, global_known)
    u, v = orient_point(target_local, dr, dc, is_swapped=is_swapped)
    return f"{u + ox},{v + oy}"


if __name__ == "__main__":
    data = aocd.get_data(day=6, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    aocd.submit(ans_a, part="a", day=6, year=2026)
    ans_b = part_b(data)
    print(ans_b)
    aocd.submit(ans_b, part="b", day=6, year=2026)
