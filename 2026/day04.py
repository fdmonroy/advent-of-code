"""Day 4: https://adventofcode.com/2026/day/4."""

import math
from enum import StrEnum

import aocd


class Colors(StrEnum):
    RED = "r"
    ORANGE = "o"
    YELLOW = "y"
    GREEN = "g"
    BLUE = "b"
    VIOLET = "v"
    WILDCARD = "?"
    DEFAULT = "r"


def setup(text: str) -> str:
    return text.split()


def get_factors(n: int) -> list[int]:
    factors: set[int] = set()
    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            factors.add(i)
            factors.add(n // i)
    return sorted(factors)


def part_a(text: str) -> str:
    barcodes = setup(text)
    total_length = 0
    total_fixed = 0

    for broken_barcode in barcodes:
        colors: dict[int, str] = {}
        length = 1

        for j in range(len(broken_barcode)):
            if broken_barcode[j] == Colors.WILDCARD:
                continue
            factors = get_factors(j + 1)
            print(f"N: {j + 1}, Factors: {factors}")
            for factor in factors:
                print(f"{factor - 1} in {colors}")
                print(f"and ({broken_barcode[j]} == {broken_barcode[factor - 1]}")
                print(f"or {broken_barcode[factor - 1]} == {Colors.WILDCARD})")
                print("and True")
                if (
                    factor - 1 in colors
                    and (
                        broken_barcode[j] == broken_barcode[factor - 1]
                        or broken_barcode[factor - 1] == Colors.WILDCARD
                    )
                    and True  # (something)
                ):
                    print(f"{j}: {broken_barcode[j]}")
                    colors[j] = broken_barcode[j]
                    break
                if factor - 1 not in colors:
                    print(f"{factor - 1}: {broken_barcode[j]}")
                    colors[factor - 1] = broken_barcode[j]
                    length = max(length, factor)
                    break

        total_length += length

        instructions = ""
        for i in range(length):
            instructions += colors[i] if i in colors else broken_barcode[i]

        count = math.ceil(len(broken_barcode) / length)
        fixed_barcode = (instructions * count)[: len(broken_barcode)]

        correct = True
        for i in range(len(broken_barcode)):
            if broken_barcode[i] not in {fixed_barcode[i], Colors.WILDCARD}:
                correct = False
                break

        if correct:
            total_fixed += 1
            # continue

        print(f"Broken: {broken_barcode}, Instructions: {instructions}")
        print(f"Fixed: {fixed_barcode}")
        print(f"Length: {length}")

    print(f"Total broken: {len(barcodes)}. Total fixed: {total_fixed}")
    return total_length


def part_b(text: str) -> str:
    return text


if __name__ == "__main__":
    data = aocd.get_data(day=4, year=2026)
    print(part_a("v?yy?"))
    # ans_a = part_a(data)
    # print(ans_a)
    # aocd.submit(ans_a, part="a", day=4, year=2026)
    # ans_b = part_b(data)
    # print(ans_b)
    # aocd.submit(ans_b, part="b", day=4, year=2026)

#                   c
#          a                 b
#    a           b     a           b
#   @a
# a
#         ?
#      b     @b
