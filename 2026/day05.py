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

MAX_BUTTON_PRESSES = 3

class Operation:
    operator: Operator
    operator_type: OperatorType
    operands: list[int | bool]
    input_: int | None
    result: int | None

    def __init__(
        self,
        operator: Operator = Operator.NONE,
        operands: list[int | bool] | None = None,
        _input: int | None = None,
        result: int | None = None,
    ) -> None:
        self.operator = operator
        self.operator_type =  OPERATOR_TYPES[operator]
        self.operands = list() if operands is None else operands
        self.input_ = _input
        self.result = result


    def execute(self) -> None:
        # Validate
        match self.operator_type:
            case OperatorType.SINGLE_DIGIT:
                if len(self.operands) != 1:
                    raise ValueError(
                        f"1 operand required for {self.operation} operation"
                    )
            case OperatorType.DOUBLE_DIGIT:
                if len(self.operands) != 2:
                    raise ValueError(
                        f"2 operands required for {self.operation} operation"
                    )
            case OperatorType.BOOLEAN:
                if len(self.operands) != 1:
                    raise ValueError(
                        f"1 operand required for {self.operation} operation"
                    )
            case OperatorType.NONE:
                pass
        # Execute
        match self.operator:
            case Operator.ADD:
                _input_str = "" if self.input_ == 0 else str(self.input_)
                self.result = int(_input_str + str(self.operands[0]))
            case Operator.MULTIPLY:
                self.result = self.input_ * self.operands[0]
            case Operator.DIVIDE:
                self.result = self.input_ // self.operands[0]
            case Operator.REPLACE:
                self.result = int(
                    str(self.input_).replace(
                        str(self.operands[0]),
                        str(self.operands[1])
                    )
                )
            case Operator.OCTAL:
                self.result = format(self.input_, "o")
            case Operator.BACKSPACE:
                self.result = int(str(self.input_)[:-1])
            case Operator.NONE:
                pass
            case _:
                raise ValueError("Unknown operator")


    @classmethod
    def from_button(cls, button: str) -> Self:
        operation = cls()
        for operator, pattern in OPERATOR_PATTERNS.items():
            if match := re.match(pattern, button):
                operation.operator = operator
                operation.operator_type = OPERATOR_TYPES[operator]
                if OPERATOR_TYPES[operator] == OperatorType.SINGLE_DIGIT:
                    operation.operands.append(int(match.group(1)))
                elif OPERATOR_TYPES[operator] == OperatorType.DOUBLE_DIGIT:
                    operation.operands.append(int(match.group(1)))
                    operation.operands.append(int(match.group(2)))
                elif OPERATOR_TYPES[operator] == OperatorType.BOOLEAN:
                    operation.operands.append(True)
                else:
                    raise ValueError(f"Invalid input {button}.")
                break
        return operation


    @classmethod
    def copy(cls, operation: Self) -> Self:
        return cls(
            operation.operator,
            list(operation.operands),
            operation.input_,
            operation.result,
        )


def setup(text: str) -> list[Operation]:
    return [Operation.from_button(button) for button in text.split()]


def part_a(text: str) -> str:
    operations = setup(text)
    stack = deque([(0, Operation())])
    results = set()
    while stack:
        # Act and backtrack this operation
        depth, curr_op = stack.pop()
        curr_op.execute()
        results.add(curr_op.result)
        # Traverse further in decision tree
        if depth + 1 > MAX_BUTTON_PRESSES:
            continue
        for operation in operations:
            next_op = Operation.copy(operation)
            next_op.input_ = curr_op.result
            stack.append((depth + 1, next_op))
    return sum(results)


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
