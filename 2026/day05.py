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
    NONE = auto()


class OperatorType(StrEnum):
    SINGLE_DIGIT = auto()
    DOUBLE_DIGIT = auto()
    BOOLEAN = auto()
    NONE = auto()


OPERATOR_PATTERNS = {
    Operator.ADD: r"\[(\d+)\]",
    Operator.MULTIPLY: r"\[\*(\d+)\]",
    Operator.DIVIDE: r"\[/(\d+)\]",
    Operator.REPLACE: r"\[(\d+)->(\d+)\]",
    Operator.OCTAL: r"\[oct\]",
    Operator.BACKSPACE: r"\[bksp\]",
}


OPERATOR_TYPES = {
    Operator.ADD: OperatorType.SINGLE_DIGIT,
    Operator.MULTIPLY: OperatorType.SINGLE_DIGIT,
    Operator.DIVIDE: OperatorType.SINGLE_DIGIT,
    Operator.REPLACE: OperatorType.DOUBLE_DIGIT,
    Operator.OCTAL: OperatorType.BOOLEAN,
    Operator.BACKSPACE: OperatorType.BOOLEAN,
    Operator.NONE: OperatorType.NONE,
}


class Operation:
    operands: set[int | tuple[int, int] | bool]
    operator: Operator
    _input: int | None
    result: int | None

    def __init__(
        self,
        operator: Operator = Operator.NONE,
        operands: set[int | tuple[int, int] | bool] | None = None,
        _input: int | None = None,
        result: int | None = None,
    ) -> None:
        self.operator = operator
        self.operands = set() if operands is None else operands
        self._input = _input
        self.result = result

    @classmethod
    def from_button(cls, button: str) -> Self:
        operation = cls()
        for operator, pattern in OPERATOR_PATTERNS.items():
            if match := re.match(pattern, button):
                operation.operator = operator
                if OPERATOR_TYPES[operator] == OperatorType.SINGLE_DIGIT:
                    operation.operands.add(int(match.group(1)))
                elif OPERATOR_TYPES[operator] == OperatorType.DOUBLE_DIGIT:
                    operation.operands.add((int(match.group(1)), int(match.group(2))))
                elif OPERATOR_TYPES[operator] == OperatorType.BOOLEAN:
                    operation.operands.add(True)
                else:
                    raise ValueError(f"Invalid input {button}.")
                break
        return operation

    @classmethod
    def copy(cls, operation: Self) -> Self:
        return cls(
            operation.operator,
            set(operation.operands),
            operation._input,
            operation.result,
        )


def setup(text: str) -> list[Operation]:
    return [Operation.from_button(button) for button in text.split()]


def part_a(text: str) -> str:
    operations = setup(text)
    stack = deque([Operation()])
    while stack:
        for operation in operations:
            if OPERATOR_TYPES[operation.operator] == OperatorType.SINGLE_DIGIT:
                for n in list(operation.operands):
                    pass
            elif OPERATOR_TYPES[operation.operator] == OperatorType.DOUBLE_DIGIT:
                for _curr, _next in list(operation.operands):
                    pass
            elif OPERATOR_TYPES[operation.operator] == OperatorType.BOOLEAN and (
                True in operation.operands
            ):
                pass
            else:
                raise ValueError("Something happened")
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
