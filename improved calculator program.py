class EquationEngine:
    
    operatorList = ["+", "-", "*", "/"]
    end_operator = "."
    
    def __init__(self, raw_equation: str):
        self.raw_equation = raw_equation
        
        formatted = self.raw_equation.replace(".", "") + "."
        formatted = formatted.replace(" ", "").replace("\t", "").replace("/n", "").replace("/r", "")
        self.equation = formatted
    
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
                return num_one / num_two
            case _:
                raise ValueError("Unsupported Character:(-1")

    @staticmethod
    def validate_brackets(string: str) -> bool:
        bracket_pairs = {'(':')', '{':'}', '[':']'}
        bracket_stack = []

        for ch in string:
            if ch in bracket_pairs:
                bracket_stack.append(ch)
            elif ch in bracket_pairs.values():
                if not bracket_stack or bracket_pairs[bracket_stack[-1]] != ch:
                    return False
                else:
                    bracket_stack.pop()
        return len(bracket_stack) == 0
    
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
                if operator_encounters >= 1:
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
                raise ValueError("Unsupported Character:(-0")
        return result

equation1 = EquationEngine(input("equation: "))
print(equation1.result())