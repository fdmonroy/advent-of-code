"""Day 5: https://adventofcode.com/2026/day/5."""

import re
from collections import defaultdict, deque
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


OPERAND_COUNTS = {
    OperatorType.SINGLE_DIGIT: 1,
    OperatorType.DOUBLE_DIGIT: 2,
    OperatorType.BOOLEAN: 1,
    OperatorType.NONE: 0,
}

MAX_BUTTON_PRESSES = 3
MAX_DISPLAY_DIGITS = 4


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
        input_: int | None = None,
        result: int | None = None,
    ) -> None:
        self.operator = operator
        self.operator_type = OPERATOR_TYPES[operator]
        self.operands = [] if operands is None else operands
        self.input_ = input_
        self.result = result

    def execute(self) -> None:
        self._validate()
        # Execute
        match self.operator:
            case Operator.ADD:
                input_str = "" if self.input_ == 0 else str(self.input_)
                self.result = int(input_str + str(self.operands[0]))
            case Operator.MULTIPLY:
                self.result = self.input_ * self.operands[0]
            case Operator.DIVIDE:
                self.result = self.input_ // self.operands[0]
            case Operator.REPLACE:
                self.result = int(
                    str(self.input_).replace(
                        str(self.operands[0]), str(self.operands[1])
                    )
                )
            case Operator.OCTAL:
                self.result = int(format(self.input_, "o"))
            case Operator.BACKSPACE:
                self.result = self.input_ // 10
            case Operator.NONE:
                self.result = self.input_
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

    def _validate(self) -> None:
        # Validate
        if self.input_ is None:
            raise ValueError("Missing input")
        expected = OPERAND_COUNTS.get(self.operator_type)
        if len(self.operands) != expected:
            raise ValueError(
                f"{expected} operands required for {self.operator} operation"
            )


def setup(text: str) -> list[Operation]:
    return [Operation.from_button(button) for button in text.split()]


def part_a(text: str) -> str:
    operations = setup(text)
    stack = deque([(0, Operation(input_=0))])
    results_by_depth: defaultdict[int, set[int]] = defaultdict(set)

    while stack:
        # Act and backtrack this operation
        depth, curr_op = stack.pop()
        curr_op.execute()
        # Prune to avoid recalculation
        prune = False
        if depth + 1 > MAX_BUTTON_PRESSES:
            prune = True
        for d in results_by_depth:
            if d <= depth and curr_op.result in results_by_depth[d]:
                prune = True
        # Add result
        results_by_depth[depth].add(curr_op.result)
        # Traverse further in decision tree
        if not prune:
            for operation in operations:
                next_op = Operation.copy(operation)
                next_op.input_ = curr_op.result
                stack.append((depth + 1, next_op))

    all_results = set()
    for results in results_by_depth.values():
        all_results.update(results)

    return str(sum(all_results))


def part_b(text: str) -> str:
    operations = setup(text)
    stack = deque([(0, Operation(input_=0))])
    results: set[int] = set()

    while stack:
        # Act and backtrack this operation
        depth, curr_op = stack.pop()
        curr_op.execute()
        # print(f"Operation {curr_op.operator} with result {curr_op.result}", end=" ")
        # Prune to discard operation with result over 4 digits
        if len(str(curr_op.result)) > MAX_DISPLAY_DIGITS:
            # print("NOT saved")
            continue
        # Prune to avoid recalculation
        prune = False
        if curr_op.result in results:
            prune = True
        # Add result
        results.add(curr_op.result)
        # print("DID save")
        # Traverse further in decision tree
        if not prune:
            for operation in operations:
                next_op = Operation.copy(operation)
                next_op.input_ = curr_op.result
                stack.append((depth + 1, next_op))

    return str(sum(results))


if __name__ == "__main__":
    data = aocd.get_data(day=5, year=2026)
    ans_a = part_a(data)
    print(ans_a)
    # aocd.submit(ans_a, part="a", day=5, year=2026)
    ans_b = part_b(data)
    print(ans_b)
    # aocd.submit(ans_b, part="b", day=5, year=2026)
