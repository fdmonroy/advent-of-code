"""Day 5: https://adventofcode.com/2026/day/5."""

import re
from collections import defaultdict, deque
from enum import StrEnum, auto

import aocd


class Operation(StrEnum):
    ADD = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    REPLACE = auto()
    OCTAL = auto()
    BACKSPACE = auto()


class OperationType(StrEnum):
    SINGLE_DIGIT = auto()
    DOUBLE_DIGIT = auto()
    BOOLEAN = auto()


OPERATION_PATTERNS = {
    Operation.ADD: r"\[(\d+)\]",
    Operation.MULTIPLY: r"\[\*(\d+)\]",
    Operation.DIVIDE: r"\[/(\d+)\]",
    Operation.REPLACE: r"\[(\d+)->(\d+)\]",
    Operation.OCTAL: r"\[oct\]",
    Operation.BACKSPACE: r"\[bksp\]",
}


OPERATION_TYPE_BUCKETS = {
    OperationType.SINGLE_DIGIT: {Operation.ADD, Operation.MULTIPLY, Operation.DIVIDE},
    OperationType.DOUBLE_DIGIT: {Operation.REPLACE},
    OperationType.BOOLEAN: {Operation.OCTAL, Operation.BACKSPACE},
}


def setup(text: str) -> dict:
    buttons = text.split()
    operations = defaultdict(set)
    for button in buttons:
        for operation, pattern in OPERATION_PATTERNS.items():
            if match := re.match(pattern, button):
                # print(match)
                if operation in OPERATION_TYPE_BUCKETS[OperationType.SINGLE_DIGIT]:
                    operations[pattern].add(int(match.group(1)))
                    # print(f"{operation}: {match.group(1)}")
                elif operation in OPERATION_TYPE_BUCKETS[OperationType.DOUBLE_DIGIT]:
                    operations[pattern].add((int(match.group(1)), int(match.group(2))))
                    # print(f"{operation}: ({match.group(1)}, {match.group(2)})")
                elif operation in OPERATION_TYPE_BUCKETS[OperationType.BOOLEAN]:
                    operations[operation] = True
                    # print(f"{operation}: True")
                else:
                    raise ValueError(f"Invalid input {button}.")
                break
    return operations


def part_a(text: str) -> str:
    operations = setup(text)
    stack = deque([None])
    while stack:
        for operation, _value in operations:
            if operation in OPERATION_TYPE_BUCKETS[OperationType.SINGLE_DIGIT]:
                pass
                # for
        stack.pop()

    stack.append()
    return text
    # raise NotImplementedError


def part_b(text: str) -> str:
    raise NotImplementedError


if __name__ == "__main__":
    data = aocd.get_data(day=5, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    # aocd.submit(ans_a, part="a", day=5, year=2026)
    # ans_b = part_b(data)
    # print(ans_b)
    # aocd.submit(ans_b, part="b", day=5, year=2026)
