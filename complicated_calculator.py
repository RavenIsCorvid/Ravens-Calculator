from dataclasses import dataclass
from typing import Any, ClassVar

"""
The Minimum Binding Power Is 0.
No Operators Can Have The Same Binding Power.
"""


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


@dataclass
class Bracket:
    value: str


@dataclass
class Operation:
    operator: Operator
    left: Any
    right: Any

    def calculate_tree(self) -> int | float:
        return EquationEngine.calculate(self.left.calculate_tree(), 
                         self.right.calculate_tree(), 
                         self.operator.value)


@dataclass
class HalfOperation:
    operator: Operator
    left: Any = None
    right: Any = None

    def __post_init__(self):
        if self.left is None and self.right is None:
            raise ValueError("HalfOperation cannot have None for both left and right")
        else:
            if self.left is None:
                self.left_bp = self.operator.left_bp
                self.right_bp = 0.1
            elif self.right is None:
                self.right_bp = self.operator.right_bp
                self.left_bp = 0.1


class EquationEngine:
    BOUNDARY_OPERATOR = "`"
    operator_table: ClassVar = {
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
        BOUNDARY_OPERATOR: {  # end-of-file operator
            "left_bp": 0,
            "right_bp": 0
        }
    }

    bracket_pairs: ClassVar = {
        "(": ")",
        "{": "}",
        "[": "]"
    }  

    @classmethod
    def format_equation(cls, raw_equation) -> str:
        """
        - Cleans and formats the input string to feed into Lexer (e.g., cleaning spaces and '\\n', adding boundary operator)
        - Validates parentheses, i.e., checking if parentheses are complete
        - Handles empty equations, i.e., no usable characters left after cleaning
        - Handles empty parentheses, i.e, '()'
        """
        formatted = raw_equation\
            .replace(" ", "")\
            .replace("\t", "")\
            .replace("\n", "")\
            .replace("\r", "")\
            .replace(cls.BOUNDARY_OPERATOR, "")

        if cls.validate_brackets(formatted):
            formatted = cls.clean_empty_brackets(formatted)
        else:
            raise ValueError("Incomplete Parentheses")
        
        if formatted:
            formatted = cls.BOUNDARY_OPERATOR + formatted + cls.BOUNDARY_OPERATOR
        else:
            raise ValueError("Empty Equation")
        
        return formatted
    
    @staticmethod
    def calculate(num_one: int, num_two: int, operator_: str) -> int | float:
        match operator_:
            case "+":
                return num_one + num_two
            case "-":
                return num_one - num_two
            case "*":
                return num_one * num_two
            case "/":
                if num_two != 0:
                    return num_one / num_two
                else:
                    raise ValueError("Division By Zero")
            case _:
                raise ValueError("Unsupported Operator")

    @classmethod
    def validate_brackets(cls, string: str) -> bool: # @Mhkdebug's contribution
        bracket_stack = []

        for ch in string:
            if ch in cls.bracket_pairs:
                bracket_stack.append(ch)
            elif ch in cls.bracket_pairs.values():
                if not bracket_stack or cls.bracket_pairs[bracket_stack[-1]] != ch:
                    return False
                else:
                    bracket_stack.pop()
        return len(bracket_stack) == 0

    @staticmethod
    def clean_empty_brackets(string: str) -> str:
        closers = {")": "(", "}": "{", "]": "["}
        output = []

        for char in string:
            if char in closers.values():
                output.append(char)
            elif char in closers and (output and output[-1] == closers[char]):
                output.pop()

            else:
                output.append(char)
        
        return "".join(output)

    @classmethod
    def lexer(cls, equation: str) -> list:
        """
        - Processes the formatted string into a token list to feed into Parser
        - Handles unknown characters, i.e, characters that are not numbers or not in 'operator_table'
        """
        tokens = []

        for i in equation:
            if i.isdigit():
                tokens.append(Atom(i))
            elif i in cls.operator_table:
                tokens.append(Operator(i, cls.operator_table[i]["left_bp"], cls.operator_table[i]["right_bp"]))
            elif i in cls.bracket_pairs or i in cls.bracket_pairs.values():
                tokens.append(Bracket(i))
            else:
                raise ValueError("Unknown character")

        return tokens

    @staticmethod
    def parser(token_list: list) -> list:
        """
        - Processes the tokens produced by Lexer into a tree data structure
        - Calculates and return the value of the tree structure
        - Handles incorrect format (e.g., two Atom object(number) right next to each other in the token list produced by Lexer)
        """
        result = token_list.copy()
        i = 0
        
        while i < len(result):
            if isinstance(result[i], Operator):
                i += 1
                continue
            elif isinstance(result[i], (Atom, Operation)):
                if not (isinstance(result[i - 1], (Operator, HalfOperation)) 
                        and isinstance(result[i + 1], (Operator, HalfOperation))):
                    raise TypeError("|Operator| |Atom| |Operator| rule broken")
                else:
                    if result[i - 1].right_bp > result[i + 1].left_bp:
                        if isinstance(result[i - 1], Operator):
                            result[i-1 : i+1] = [HalfOperation(result[i - 1], right=result[i])]
                        elif isinstance(result[i - 1], HalfOperation):
                            result[i-1 : i+1] = [Operation(result[i - 1].operator, result[i - 1].left, result[i])]
                        else:
                            raise TypeError("Something seems to be bugged")
                        
                        i -= 1  # To account for index shift
                    elif result[i + 1].left_bp > result[i - 1].right_bp:
                        if isinstance(result[i + 1], Operator):
                            result[i : i+2] = [HalfOperation(result[i + 1], left=result[i])]
                        elif isinstance(result[i + 1], HalfOperation):
                            result[i : i+2] = [Operation(result[i + 1].operator, result[i], result[i + 1].right)]
                        else:
                            raise TypeError("Something seems to be bugged")
                    else:
                        raise ValueError("Equivalent Binding Powers")
            i += 1
        return result

    @classmethod
    def evaluate(cls, equation: str) -> int | float:
        token_list = cls.lexer(cls.format_equation(equation))

        while not (len(token_list) == 3 and isinstance(token_list[1], Operation)):
            token_list = cls.parser(token_list)

        result = token_list[1].calculate_tree()
        return result