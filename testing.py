from dataclasses import dataclass
from pprint import pprint
from typing import Any


@dataclass
class Atom:
    def __init__(self, value) -> None:
        self.value = int(value)

    def calculate_tree(self):
        return self.value


@dataclass
class Operator:
    value: str
    left_bp: float | int
    right_bp: float | int


def calculate(num_one: int, num_two: int, operator_: str) -> int | float:
        match operator_:
            case "+":
                return num_one + num_two
            case "-":
                return num_one - num_two
            case "*":
                return num_one * num_two
            case "/":
                return num_one / num_two
            case _:
                raise ValueError("Unsupported Character:(-1")


@dataclass
class Operation:
    operator: Operator
    left: Any
    right: Any

    def calculate_tree(self) -> int | float:
        return calculate(self.left.calculate_tree(), 
                         self.right.calculate_tree(), 
                         self.operator.value)


class HalfOperation:
    def __init__(self, operator: Operator, left=None, right=None) -> None:
        self.left = left
        self.right = right
        self.operator = operator

        if self.left is None and self.right is None:
            raise ValueError("HalfOperation cannot have None for both left and right")
        else:
            if self.left == None:
                self.left_bp = operator.left_bp
                self.right_bp = 0.1
            elif self.right == None:
                self.right_bp = operator.right_bp
                self.left_bp = 0.1
                

def lexer(equation: str, operator_table):
    tokens = []

    for i in equation:
        if i.isdigit():
            tokens.append(Atom(i))
        elif i in operator_table:
            tokens.append(Operator(i, operator_table[i]["left_bp"], operator_table[i]["right_bp"]))
        else:
            raise ValueError("Unknown character found")
    return tokens


def parser(token_list: list):
    result = token_list.copy()
    for i, obj in enumerate(result):
        if isinstance(obj, Operator):
            continue
        elif isinstance(obj, (Atom, Operation)):
            if not (isinstance(result[i - 1], (Operator, HalfOperation)) 
                    and isinstance(result[i + 1], (Operator, HalfOperation))):
                raise TypeError("|Operator| |Atom| |Operator| rule broken")
            else:
                if result[i - 1].right_bp > result[i + 1].left_bp:
                    if isinstance(result[i - 1], Operator):
                        result[i-1 : i+1] = [HalfOperation(result[i - 1], right=obj)]
                    elif isinstance(result[i - 1], HalfOperation):
                        result[i-1 : i+1] = [Operation(result[i - 1].operator, result[i - 1].left, obj)]
                    else:
                        raise TypeError("Something seems to be bugged")
                elif result[i + 1].left_bp > result[i - 1].right_bp:
                    if isinstance(result[i + 1], Operator):
                        result[i : i+2] = [HalfOperation(result[i + 1], left=obj)]
                    elif isinstance(result[i + 1], HalfOperation):
                        result[i : i+2] = [Operation(result[i + 1].operator, obj, result[i + 1].right)]
                    else:
                        raise TypeError("Something seems to be bugged")
                else:
                    raise ValueError("Equivalent Binding Powers")
    return result


"""
The Minimum Binding Power Is 0.
No Operators Can Have The Same Binding Power.
Lexer doesn't support multi-digit numbers yet
Lexer doesn't support unary operators such as -5, -2 yet
Parser doesn't support parentheses
Lexer doesn't support decimals
Formatter for spaces and presense check
Parentheses validation
"""

operator_table = {
    "+": {
        "left_bp": 1,
        "right_bp": 1.1
    },
    "-": {
        "left_bp": 1,
        "right_bp": 1.1
    },
    "*": {
        "left_bp": 2,
        "right_bp": 2.1
    },
    "/": {
        "left_bp": 2,
        "right_bp": 2.1
    },
    "`": {
        "left_bp": 0,
        "right_bp": 0
    }
}

while True:
    inp = input(": ")
    if inp == "exit":
        break
    eq: str = "`" + inp + "`"
    token_list = lexer(eq, operator_table)
    while not (len(token_list) == 3 and isinstance(token_list[1], Operation)):
        token_list = parser(token_list)
    pprint(token_list[1].calculate_tree())