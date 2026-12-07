"""Day 4: https://adventofcode.com/2026/day/4."""

import aocd

WILDCARD = "?"


def setup(text: str) -> list[str]:
    return text.split()


def is_valid_period(barcode: str, period: int) -> bool:
    for offset in range(period):
        colors = {ch for ch in barcode[offset::period] if ch != WILDCARD}
        if len(colors) > 1:
            return False
    return True


def min_instructions(barcode: str) -> int:
    for period in range(1, len(barcode) + 1):
        if is_valid_period(barcode, period):
            return period
    return 0


def part_a(text: str) -> str:
    barcodes = setup(text)
    return str(sum(min_instructions(barcode) for barcode in barcodes))


def part_b(text: str) -> str:
    barcodes = setup(text)
    barcode = "".join(barcodes)
    return str(min_instructions(barcode))


if __name__ == "__main__":
    data = aocd.get_data(day=4, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    # aocd.submit(ans_a, part="a", day=4, year=2026)
    ans_b = part_b(data)
    print(ans_b)
    # aocd.submit(ans_b, part="b", day=4, year=2026)
