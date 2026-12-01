"""Day 1: https://adventofcode.com/2026/day/1."""

import math
from aocd import get_data
from collections import Counter

data = get_data(day=1, year=2026)


def part_a(text: str) -> str:
    # Parse the input
    ids = [int(id) for id in text.split()]

    # Retrieve frequencies
    counter = Counter(ids)
    most_common = [val for val, freq in counter.most_common(3)]

    # Multiply the numbers and return
    ans = str(math.prod(most_common))

    return ans


def part_b(text: str) -> str:
    return
    # raise NotImplementedError


if __name__ == "__main__":
    print(part_a(data))
    print(part_b(data))
