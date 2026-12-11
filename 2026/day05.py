"""Day 5: https://adventofcode.com/2026/day/5."""

import re
from collections import deque
from enum import StrEnum, auto
from typing import Self

import aocd


class Operator(StrEnum):
    ADD = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    REPLACE = auto()
    OCTAL = auto()
    BACKSPACE = auto()


OPERATOR_PATTERNS = {
    Operator.ADD: r"\[(\d+)\]",
    Operator.MULTIPLY: r"\[\*(\d+)\]",
    Operator.DIVIDE: r"\[/(\d+)\]",
    Operator.REPLACE: r"\[(\d+)->(\d+)\]",
    Operator.OCTAL: r"\[oct\]",
    Operator.BACKSPACE: r"\[bksp\]",
}


MAX_BUTTON_PRESSES = 3
MAX_DISPLAY_DIGITS = 4
MAX_DISPLAY_VALUE = 10**MAX_DISPLAY_DIGITS - 1


class Operation:
    operator: Operator
    operands: list[int]

    def __init__(self, operator: Operator, operands: list[int]) -> None:
        self.operator = operator
        self.operands = operands

    def apply(self, value: int) -> int:
        match self.operator:
            case Operator.ADD:
                input_str = "" if value == 0 else str(value)
                return int(input_str + str(self.operands[0]))
            case Operator.MULTIPLY:
                return value * self.operands[0]
            case Operator.DIVIDE:
                return value // self.operands[0]
            case Operator.REPLACE:
                return int(
                    str(value).replace(str(self.operands[0]), str(self.operands[1]))
                )
            case Operator.OCTAL:
                return int(format(value, "o"))
            case Operator.BACKSPACE:
                return value // 10
            case _:
                raise ValueError("Unknown operator")

    @classmethod
    def from_button(cls, button: str) -> Self:
        for operator, pattern in OPERATOR_PATTERNS.items():
            if match := re.match(pattern, button):
                return cls(operator, [int(group) for group in match.groups()])
        raise ValueError(f"Invalid input {button}.")


def setup(text: str) -> list[Operation]:
    return [Operation.from_button(button) for button in text.split()]


def part_a(text: str) -> str:
    operations = setup(text)
    stack = deque([(0, 0)])
    results: set[int] = set()
    smallest_depth: dict[int, int] = {}

    while stack:
        depth, value = stack.pop()
        results.add(value)
        if depth >= MAX_BUTTON_PRESSES:
            continue
        # A value already reached at the same or a smaller depth
        # cannot reach anything new.
        if value in smallest_depth and smallest_depth[value] <= depth:
            continue
        smallest_depth[value] = depth
        for operation in operations:
            stack.append((depth + 1, operation.apply(value)))

    return str(sum(results))


def part_b(text: str) -> str:
    operations = setup(text)
    stack = deque([0])
    results: set[int] = set()

    while stack:
        value = stack.pop()
        if value > MAX_DISPLAY_VALUE:
            continue
        # With no press limit, reaching a value once covers
        # every future visit of it.
        if value in results:
            continue
        results.add(value)
        for operation in operations:
            stack.append(operation.apply(value))

    return str(sum(results))


if __name__ == "__main__":
    data = aocd.get_data(day=5, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    aocd.submit(ans_a, part="a", day=5, year=2026)
    ans_b = part_b(data)
    print(ans_b)
    aocd.submit(ans_b, part="b", day=5, year=2026)
