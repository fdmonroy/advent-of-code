"""Day 2: https://adventofcode.com/2026/day/2."""

from collections import Counter

from aocd import get_data

WAYPOINTS = ["r", "o", "y", "g", "b", "v"]
WAYPOINT_POS = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def setup(text: str) -> str:
    # Validate input
    if len(text) < 1:
        raise ValueError("Invalid input.")

    # Add start in r
    return "r" + text


def traverse(wp1: str, wp2: str) -> int:
    return (
        WAYPOINT_POS[wp1] - WAYPOINT_POS[wp2] + 6
        if WAYPOINT_POS[wp1] >= WAYPOINT_POS[wp2]
        else 0
    )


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
    greedy = sorted(counter.keys(), key=lambda x: WAYPOINT_POS[x], reverse=True)

    # Traverse
    distance = 0
    greedy_idx = 0
    for i in range(len(WAYPOINTS)):
        curr = WAYPOINTS[i]
        if curr not in counter:
            continue

        # Get next waypoint greedily
        _next = greedy[greedy_idx]
        greedy_idx += 1

        # Calculate distance
        distance += (counter.get(curr) - 1) * 6
        distance += traverse(curr, _next)

    return distance


if __name__ == "__main__":
    data = get_data(day=2, year=2026)
    print(part_a(data))
    print(part_b(data))
