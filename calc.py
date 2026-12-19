# def calculate(a, b, op):
#     if op == "+":
#         return a + b
#     if op == "-":
#         return a - b
#     if op == "*":
#         return a * b
#     if op == "/":
#         if b == 0:
#             raise ZeroDivisionError("Zero ne bhag yet nahi.")
#         return a / b
#     raise ValueError("Invalid operator.")

# try:
#     x = float(input("First number: "))
#     op = input("Operator (+,-,*,/): ").strip()
#     y = float(input("Second number: "))
#     print("Result:", calculate(x, y, op))
# except Exception as e:
#     print("Error:", e)