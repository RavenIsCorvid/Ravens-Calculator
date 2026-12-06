input_num1 = int(input("Please input number 1: "))
input_num2 = int(input("Please input number 2: "))
input_operator = input("Please input the operator: ")
result = 0

if input_operator == "+":
    result = input_num1 + input_num2
elif input_operator == "-":
    result = input_num1 - input_num2
elif input_operator == "*":
    result = input_num1 * input_num2
elif input_operator == "/":
    result = input_num1 / input_num2
else:
    result = "Something went wrong:("

print(f"result: {result}")
