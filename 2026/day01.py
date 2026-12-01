"""Day 1: https://adventofcode.com/2026/day/1."""

import heapq
import math
from collections import Counter

from aocd import get_data


def part_a(text: str) -> str:
    # Parse the input
    ids = [int(id) for id in text.split()]

    # Retrieve frequencies
    counter = Counter(ids)

    # Get 3 most common
    most_common = [val for val, freq in counter.most_common(3)]

    # Multiply the numbers and return
    ans = str(math.prod(most_common))

    return ans


def part_b(text: str) -> str:
    # Parse the input
    ids = [int(id) for id in text.split()]

    # Retrieve frequencies
    frequencies = Counter(ids).items()

    # Get 3 least common
    heap = []
    for name, priority in frequencies:
        heapq.heappush(heap, (priority, name))
    least_common = [val for freq, val in heapq.nsmallest(3, heap)]

    # Multiply the numbers and return
    ans = str(math.prod(least_common))

    return ans


if __name__ == "__main__":
    data = get_data(day=1, year=2026)
    print(part_a(data))
    print(part_b(data))
