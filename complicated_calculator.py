import math
from collections import Counter
from dataclasses import dataclass
from typing import Any, ClassVar

"""
The Minimum Binding Power Is 0.
No Operators Can Have The Same Binding Power.
"""


@dataclass
class Atom:
    value: str

    def calculate_tree(self):
        return float(self.value)


@dataclass
class Operator:
    value: str
    left_bp: float | int
    right_bp: float | int


class Bracket:
    depths_collection: ClassVar = Counter()
    highest = 0

    def __init__(self, value: str, depth: int) -> None:
        self.value = value
        self.depth = depth
        self.left_bp = 2
        self.right_bp = 2
        if self.depth != -1:
            Bracket.depths_collection[self.depth] += 1
        Bracket.update_highest()
        
    @classmethod
    def update_highest(cls):
        cls.highest = max(cls.depths_collection, default=0)

    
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
                self.right_bp = 1
            elif self.right is None:
                self.right_bp = self.operator.right_bp
                self.left_bp = 1


class EquationEngine:
    BOUNDARY_OPERATOR = "`" # Cannot be '.' character
    if BOUNDARY_OPERATOR == ".":
        raise ValueError("BOUNDARY_OPERATOR cannot be '.' character")
    
    operator_table: ClassVar = {
        "+": {
            "left_bp": 10,
            "right_bp": 11
        },
        "-": {
            "left_bp": 10,
            "right_bp": 11
        },
        "*": {
            "left_bp": 20,
            "right_bp": 21
        },
        "/": {
            "left_bp": 20,
            "right_bp": 21
        },
        # The left_bp of exponent operator > right_bp because it's right-associative as opposed to others
        "^": {
            "left_bp": 31,
            "right_bp": 30
        },
        "**": {
            "left_bp": 31,
            "right_bp": 30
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
            raise TypeError("Incomplete Parentheses")
        
        if formatted:
            formatted = cls.BOUNDARY_OPERATOR + formatted + cls.BOUNDARY_OPERATOR
        else:
            raise ValueError("Empty Equation")
        
        return formatted
    
    @staticmethod
    def calculate(num_one: float, num_two: float, operator_: str) -> int | float:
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
            case "^" | "**":
                return math.pow(num_one, num_two)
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

    @classmethod
    def clean_empty_brackets(cls, string: str) -> str:
        closers = {v: k for k, v in cls.bracket_pairs.items()}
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
        - Handles implicit multiplication, e.g., 2(1+2), (1+2)2
        - Handles incorrect syntax (e.g., two Atom object(number) right next to each other in the token list produced by Lexer)
        """
        tokens = []
        d = 1
        bracket_switch = False # Whether an encounter with a closer bracket is expected or not
        consecutive_closer_count = 0 # The number of closer brackets side by side

        for i in equation:
            if i.isdigit() or i == ".":
                if tokens and isinstance(tokens[-1], Bracket) and tokens[-1].value == ")": # For implicit multiplication
                    tokens.append(Operator("*", cls.operator_table["*"]["left_bp"], cls.operator_table["*"]["right_bp"]))
                tokens.append(Atom(i))
                consecutive_closer_count = 0
            elif i in cls.operator_table:
                tokens.append(Operator(i, cls.operator_table[i]["left_bp"], cls.operator_table[i]["right_bp"]))
                consecutive_closer_count = 0
            elif i in cls.bracket_pairs:
                if tokens and isinstance(tokens[-1], Atom): # For implicit multiplication
                    tokens.append(Operator("*", cls.operator_table["*"]["left_bp"], cls.operator_table["*"]["right_bp"]))

                if bracket_switch:
                    d += 1
                tokens.append(Bracket(i, d))
                bracket_switch = True
                consecutive_closer_count = 0
            elif i in cls.bracket_pairs.values():
                tokens.append(Bracket(i, -1))
                bracket_switch = False
                consecutive_closer_count += 1
                if d == consecutive_closer_count:
                    d = 1
            else:
                raise ValueError("Unknown character")

        # VALIDATION + ATOM FUSION(for multi-digit numbers)
        result = []
        i = 0
        while i < len(tokens):
            if isinstance(tokens[i], Operator):
                if ((i > 0 and i != len(tokens) - 1) and
                     ((isinstance(result[-1], Bracket) and result[-1].value not in cls.bracket_pairs.values())
                     or not isinstance(result[-1], (Atom, Bracket)) or 
                     (isinstance(tokens[i + 1], Bracket) and tokens[i + 1].value not in cls.bracket_pairs)
                     or not isinstance(tokens[i + 1], (Atom, Bracket)))):
                    raise TypeError("Incorrect syntax")
                result.append(tokens[i])
            elif isinstance(tokens[i], Atom):
                if ((i > 0 and i != len(tokens) - 1) and 
                     ((isinstance(tokens[i - 1], Bracket) and tokens[i - 1].value not in cls.bracket_pairs)
                     or not isinstance(tokens[i - 1], (Operator, Bracket, Atom)) or 
                     (isinstance(tokens[i + 1], Bracket) and tokens[i + 1].value not in cls.bracket_pairs.values())
                     or not isinstance(tokens[i + 1], (Operator, Bracket, Atom)))):
                    raise TypeError("Incorrect syntax")
                elif isinstance(result[-1], Atom):
                    result.append(Atom(result.pop().value + tokens[i].value))
                else:
                    result.append(tokens[i])
            elif isinstance(tokens[i], Bracket):
                result.append(tokens[i])
            i += 1
        return result

    @classmethod
    def parser(cls, token_list: list) -> list:
        """
        - Processes the tokens produced by Lexer into a tree data structure
        - Calculates and return the value of the tree structure
        """
        result = []
        i = 0

        if len(token_list) == 3 and isinstance(token_list[1], Atom):
            result = token_list
            return result
        
        while i < len(token_list):
            if isinstance(token_list[i], (Operator, HalfOperation)):
                result.append(token_list[i])
            elif isinstance(token_list[i], (Atom, Operation)):
                    if result[-1].right_bp > token_list[i + 1].left_bp:
                        if isinstance(result[-1], Operator):
                            temp = result.pop()
                            result.append(HalfOperation(temp, right=token_list[i]))
                        elif isinstance(result[-1], HalfOperation):
                            temp = result.pop()
                            result.append(Operation(temp.operator, temp.left, token_list[i]))
                        else:
                            raise TypeError("Something seems to be bugged")
                    elif token_list[i + 1].left_bp > result[-1].right_bp:
                        if isinstance(token_list[i + 1], Operator):
                            result.append(HalfOperation(token_list[i + 1], left=token_list[i]))
                            i += 1
                        elif isinstance(token_list[i + 1], HalfOperation):
                            result.append(Operation(token_list[i + 1].operator, token_list[i], token_list[i + 1].right))
                            i += 1
                        else:
                            raise TypeError("Something seems to be bugged")
                    else:
                        raise ValueError("Equivalent Binding Powers")
            elif isinstance(token_list[i], Bracket):
                if token_list[i].depth == Bracket.highest:
                    content = []
                    j = 1
                    while not isinstance(token_list[i + j], Bracket):
                        content.append(token_list[i + j])
                        j += 1

                    temp = Operator(cls.BOUNDARY_OPERATOR, cls.operator_table[cls.BOUNDARY_OPERATOR]["left_bp"], cls.operator_table[cls.BOUNDARY_OPERATOR]["right_bp"])
                    content.insert(0, temp)
                    content.append(temp)

                    while not (len(content) == 3 and isinstance(content[1], (Operation, Atom))):
                        content = cls.parser(content)
                    result.append(content[1])

                    if Bracket.depths_collection[token_list[i].depth] <= 1:
                        Bracket.depths_collection.pop(token_list[i].depth, None)
                    else:
                        Bracket.depths_collection[token_list[i].depth] -= 1
                    Bracket.update_highest()

                    i += j
                else:
                    result.append(token_list[i])
            i += 1
        return result
    @classmethod
    def evaluate(cls, equation: str) -> int | float:
        token_list = cls.lexer(cls.format_equation(equation))

        while not (len(token_list) == 3 and isinstance(token_list[1], (Operation, Atom))):
            token_list = cls.parser(token_list)

        result = token_list[1].calculate_tree()
        return result