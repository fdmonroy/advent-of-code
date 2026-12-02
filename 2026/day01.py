"""Day 1: https://adventofcode.com/2026/day/1."""

import heapq
import math
from collections import Counter

import aocd


def get_counter_from_data(text: str) -> Counter[int]:
    # Parse the input
    ids = [int(id) for id in text.split()]

    # Retrieve frequencies
    counter = Counter(ids)

    return counter


def part_a(text: str) -> str:
    # Get counter
    counter = get_counter_from_data(text)

    # Get 3 most common
    most_common = [val for val, freq in counter.most_common(3)]

    # Multiply the numbers and return
    ans = str(math.prod(most_common))

    return ans


def part_b(text: str) -> str:
    # Get counter
    counter = get_counter_from_data(text)

    # Get 3 least common
    least_common = [
        val for val, _ in heapq.nsmallest(3, counter.items(), key=lambda item: item[1])
    ]

    # Multiply the numbers and return
    ans = str(math.prod(least_common))

    return ans


if __name__ == "__main__":
    data = aocd.get_data(day=1, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    # aocd.submit(ans_a, part="a", day=1, year=2026)
    ans_b = part_b(data)
    print(ans_b)
    # aocd.submit(ans_b, part="b", day=1, year=2026)
