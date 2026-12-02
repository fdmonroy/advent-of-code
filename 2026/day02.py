"""Day 2: https://adventofcode.com/2026/day/2."""

from aocd import get_data

WAYPOINT_POS = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def part_a(text: str) -> str:

    # Validate input
    if len(text) < 1:
        raise ValueError("Invalid input.")

    # Add start in r
    waypoints = "r" + text

    # Calculate distance
    distance = 0
    for i in range(1, len(waypoints)):
        curr, _next = waypoints[i - 1], waypoints[i]
        distance += WAYPOINT_POS[_next] - WAYPOINT_POS[curr]
        distance += 6 if WAYPOINT_POS[curr] >= WAYPOINT_POS[_next] else 0

    return distance


def part_b(text: str) -> str:
    return ""
    # raise NotImplementedError


if __name__ == "__main__":
    data = get_data(day=2, year=2026)
    print(part_a(data))
    print(part_b(data))
