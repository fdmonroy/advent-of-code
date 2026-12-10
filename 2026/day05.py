"""Day 5: https://adventofcode.com/2026/day/5."""

import re
from collections import deque
from enum import StrEnum, auto

import aocd

OPERATOR_PATTERNS = {
    Operation.ADD: r"\[(\d+)\]",
    Operation.MULTIPLY: r"\[\*(\d+)\]",
    Operation.DIVIDE: r"\[/(\d+)\]",
    Operation.REPLACE: r"\[(\d+)->(\d+)\]",
    Operation.OCTAL: r"\[oct\]",
    Operation.BACKSPACE: r"\[bksp\]",
}


OPERATOR_TYPES = {
    Operator.ADD: OperatorType.SINGLE_DIGIT,
    Operator.MULTIPLY: OperatorType.SINGLE_DIGIT,
    Operator.DIVIDE: OperatorType.SINGLE_DIGIT,
    Operator.REPLACE: OperatorType.DOUBLE_DIGIT,
    Operator.OCTAL: OperatorType.BOOLEAN,
    Operator.BACKSPACE: OperatorType.BOOLEAN,
    Operator.NONE: OperatorType.NONE
}


class Operation:
    operands: set[int | tuple[int, int] | bool] = set()
    operator: Operator = Operator.NONE
    _input: int | None = None
    result: int | None = None

    def __init__(self, operands: list[int], operator: Operator, _input: int | None = None, result: int | None = None) -> None:
        self.operands = operands
        self.operator = operator


    def __init__(self) -> None:
        pass


    def __init__(self, button: str) -> None:
        self.from_button(self, button)


    def __init__(self, operation: Operation) -> None:
        self.operands = operation.operands
        self.operator = operation.operator
        self._input = operation._input
        self.result = operation.result


    def from_button(self, button: str) -> None:
        for operator, pattern in OPERATOR_PATTERNS.items():
            if match := re.match(pattern, button):
                self.operator = operator
                if OPERATOR_TYPES[self.operator] == OperatorType.SINGLE_DIGIT:
                    self.operands.add(int(match.group(1)))
                elif OPERATOR_TYPES[self.operator] == OperatorType.DOUBLE_DIGIT:
                    self.operands.add((int(match.group(1)), int(match.group(2))))
                elif OPERATOR_TYPES[self.operator] == OperatorType.BOOLEAN:
                    self.operands.add(True)
                else:
                    raise ValueError(f"Invalid input {button}.")
                break


class Operator(StrEnum):
    ADD = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    REPLACE = auto()
    OCTAL = auto()
    BACKSPACE = auto()
    NONE = auto()


class OperatorType(StrEnum):
    SINGLE_DIGIT = auto()
    DOUBLE_DIGIT = auto()
    BOOLEAN = auto()
    NONE = auto()


def setup(text: str) -> list[Operation]:
    buttons = text.split()
    operations = [Operation(button) for button in buttons]
    return operations


def part_a(text: str) -> str:
    operations = setup(text)
    stack = deque([Operation()])
    while stack:
        for operation, _set in operations.items():
            if operation in OPERATOR_TYPES[Operator.SINGLE_DIGIT]:
                for n in list(_set):
                    pass
            elif operation in OPERATOR_TYPES[Operator.DOUBLE_DIGIT]:
                for _curr, _next in list(_set):
                    pass
            elif operation in OPERATOR_TYPES[Operator.BOOLEAN] and True in _set:
                pass
            else:
                ValueError("Something happened")
        stack.pop()

    stack.append()
    return text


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
