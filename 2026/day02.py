"""Day 2: https://adventofcode.com/2026/day/2."""

from collections import Counter

from aocd import get_data

WAYPOINT_POS = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def setup(text: str) -> str:
    # Validate input
    if len(text) < 1:
        raise ValueError("Invalid input.")

    # Add start in r
    return "r" + text


def traverse(wp1: str, wp2: str) -> int:
    distance = WAYPOINT_POS[wp2] - WAYPOINT_POS[wp1]
    distance += 6 if WAYPOINT_POS[wp1] >= WAYPOINT_POS[wp2] else 0
    return distance


def part_a(text: str) -> str:
    waypoints = setup(text)

    distance = 0
    for i in range(1, len(waypoints)):
        curr, _next = waypoints[i - 1], waypoints[i]
        distance += traverse(curr, _next)

    return distance


def part_b(text: str) -> str:
    waypoints = setup(text)

    # Get frequencies
    counter = Counter(waypoints)
    unique_waypoints = sorted(counter.keys(), key=lambda x: WAYPOINT_POS[x])

    # Traverse greedily
    distance = 0
    m = len(unique_waypoints)
    for i in range(m):
        curr_idx, next_idx = -i, -i - 1
        curr = unique_waypoints[curr_idx]
        distance += (counter.get(curr) - 1) * 6
        if i + 1 != m:
            _next = unique_waypoints[next_idx]
            distance += traverse(curr, _next)

    return distance


if __name__ == "__main__":
    data = get_data(day=2, year=2026)
    print(part_a(data))
    print(part_b(data))
