# To add/fix:
# Doesn't work with spaces
# Works only left to right
# Doesn't work with brackets
# Exponents
# Doesn't work with equations like -5
# No decimal numbers support
# No support for non-leading decimals e.g .5, .25

import sys


class EquationEngine:
    
    operatorList = ["+", "-", "*", "/"]
    end_operator = "."
    
    def __init__(self, equation_string: str):
        self.equation_string = equation_string
        
        formatted = self.equation_string.strip().replace(".", "") + "."
        self.equation = formatted
    
    @staticmethod
    def calculate(num_one: int, num_two: int, operator_: str):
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
                sys.exit("Unsupported Character:(-1")
    
    def result(self):
        num1 = ""
        num2 = ""
        result = 0
        operator = ""
        operator_encounters = 0
        for char in self.equation:
            if char.isdigit():
                if operator_encounters == 0:
                    num1 += char
                if operator_encounters == 1 or operator_encounters >= 2:
                    num2 += char
            elif char in self.operatorList or char == self.end_operator:
                operator_encounters += 1
                
                if operator_encounters == 2:
                    result = self.calculate(int(num1), int(num2), operator)
                elif operator_encounters > 2:
                    result = self.calculate(int(result), int(num2), operator)
                
                if char != self.end_operator:
                    operator = char
                    num2 = ""
            else:
                sys.exit("Unsupported Character:(-0")
        return result

equation1 = EquationEngine(input("equation: "))
print(equation1.result())