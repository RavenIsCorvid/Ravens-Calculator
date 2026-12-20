# # from dataclasses import dataclass
# # from pprint import pprint
# # from typing import Any


# # @dataclass
# # class Node:
# #     value: int
# #     prev: Any = None
# #     next: Any = None

# # class DoublyLinkedList:
# #     def __init__(self, head) -> None:
# #         self.head = head

# # list1 = Node(1)
# # list1.next = Node(2)
# # list1.next.prev = list1
# # list1.next.next = Node(3)
# # list1.next.next.prev = list1.next

# # list1 = list1.next.next
# # current = list1
# # i = 0
# # while i < 3:
# #     print(current.value)
# #     current = current.prev

# #     i += 1

# from dataclasses import dataclass
# from typing import Any, ClassVar

# """
# The Minimum Binding Power Is 0.
# No Operators Can Have The Same Binding Power.
# """


# @dataclass
# class Atom:
#     def __init__(self, value) -> None:
#         self.value = int(value)

#     def calculate_tree(self):
#         return self.value


# @dataclass
# class Operator:
#     value: str
#     left_bp: float | int
#     right_bp: float | int


# @dataclass
# class Operation:
#     operator: Operator
#     left: Any
#     right: Any

#     def calculate_tree(self) -> int | float:
#         return EquationEngine.calculate(self.left.calculate_tree(), 
#                          self.right.calculate_tree(), 
#                          self.operator.value)


# class HalfOperation:
#     def __init__(self, operator: Operator, left=None, right=None) -> None:
#         self.left = left
#         self.right = right
#         self.operator = operator

#         if self.left is None and self.right is None:
#             raise ValueError("HalfOperation cannot have None for both left and right")
#         else:
#             if self.left == None:
#                 self.left_bp = operator.left_bp
#                 self.right_bp = 0.1
#             elif self.right == None:
#                 self.right_bp = operator.right_bp
#                 self.left_bp = 0.1


# class EquationEngine:
#     operator_table: ClassVar = {
#         "+": {
#             "left_bp": 1,
#             "right_bp": 1.1
#         },
#         "-": {
#             "left_bp": 1,
#             "right_bp": 1.1
#         },
#         "*": {
#             "left_bp": 2,
#             "right_bp": 2.1
#         },
#         "/": {
#             "left_bp": 2,
#             "right_bp": 2.1
#         },
#         "`": {  # end-of-file operator
#             "left_bp": 0,
#             "right_bp": 0
#         }
#     }
    
#     def __init__(self, raw_equation: str):
#         self.raw_equation = raw_equation

#         if raw_equation:
#             formatted = "`" + self.raw_equation.replace("`", "") + "`"
#             formatted = formatted.replace(" ", "").replace("\t", "").replace("/n", "").replace("/r", "")
#             self.equation = formatted
#         else:
#             raise ValueError("Empty Equation")
    
#     @staticmethod
#     def calculate(num_one: int, num_two: int, operator_: str) -> int | float:
#         match operator_:
#             case "+":
#                 return num_one + num_two
#             case "-":
#                 return num_one - num_two
#             case "*":
#                 return num_one * num_two
#             case "/":
#                 if num_two != 0:
#                     return num_one / num_two
#                 else:
#                     raise ValueError("Division By Zero")
#             case _:
#                 raise ValueError("Unsupported Character:(-1")

#     @staticmethod
#     def validate_brackets(string: str) -> bool: # Work In Progress
#         bracket_pairs = {'(':')', '{':'}', '[':']'}
#         bracket_stack = []

#         for ch in string:
#             if ch in bracket_pairs:
#                 bracket_stack.append(ch)
#             elif ch in bracket_pairs.values():
#                 if not bracket_stack or bracket_pairs[bracket_stack[-1]] != ch:
#                     return False
#                 else:
#                     bracket_stack.pop()
#         return len(bracket_stack) == 0

#     @staticmethod
#     def lexer(equation: str, operator_table):
#         tokens = []

#         for i in equation:
#             if i.isdigit():
#                 tokens.append(Atom(i))
#             elif i in operator_table:
#                 tokens.append(Operator(i, operator_table[i]["left_bp"], operator_table[i]["right_bp"]))
#             else:
#                 raise ValueError("Unknown character found")
#         return tokens

#     @staticmethod
#     def parser(token_list: list):
#         result = token_list.copy()
#         for i, obj in enumerate(result):
#             if isinstance(obj, Operator):
#                 continue
#             elif isinstance(obj, (Atom, Operation)):
#                 if not (isinstance(result[i - 1], (Operator, HalfOperation)) 
#                         and isinstance(result[i + 1], (Operator, HalfOperation))):
#                     raise TypeError("|Operator| |Atom| |Operator| rule broken")
#                 else:
#                     if result[i - 1].right_bp > result[i + 1].left_bp:
#                         if isinstance(result[i - 1], Operator):
#                             result[i-1 : i+1] = [HalfOperation(result[i - 1], right=obj)]
#                         elif isinstance(result[i - 1], HalfOperation):
#                             result[i-1 : i+1] = [Operation(result[i - 1].operator, result[i - 1].left, obj)]
#                         else:
#                             raise TypeError("Something seems to be bugged")
#                     elif result[i + 1].left_bp > result[i - 1].right_bp:
#                         if isinstance(result[i + 1], Operator):
#                             result[i : i+2] = [HalfOperation(result[i + 1], left=obj)]
#                         elif isinstance(result[i + 1], HalfOperation):
#                             result[i : i+2] = [Operation(result[i + 1].operator, obj, result[i + 1].right)]
#                         else:
#                             raise TypeError("Something seems to be bugged")
#                     else:
#                         raise ValueError("Equivalent Binding Powers")
#         return result
    
#     def evaluate(self):
#         token_list = self.lexer(self.equation, self.operator_table)

#         while not (len(token_list) == 3 and isinstance(token_list[1], Operation)):
#             token_list = self.parser(token_list)

#         result = token_list[1].calculate_tree()
#         return result

# equation1 = EquationEngine("9-3-2-1")
# print(equation1.evaluate())
# print("b ".replace(" ", "a"))

@staticmethod
def sanitize_brackets(expr: str) -> str | None:
    pairs = {"(": ")", "[": "]", "{": "}"}
    closers = {v: k for k, v in pairs.items()}
    stack: list[tuple[str, int]] = []  # (opener, index_in_out)
    out: list[str] = []

    for ch in expr:
        if ch in pairs:
            out.append(ch)
            stack.append((ch, len(out) - 1))
        elif ch in closers:
            if not stack or stack[-1][0] != closers[ch]:
                return None
            opener, open_idx = stack.pop()
            # If nothing was appended after the opener, it was an empty pair like ()
            if open_idx == len(out) - 1:
                out.pop()
            else:
                out.append(ch)
        else:
            out.append(ch)

    if stack:
        return None

    return "".join(out)

print(sanitize_brackets("1+(2+(()))"))