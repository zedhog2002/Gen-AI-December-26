# ============================================================
# Question 10 | Easy
# Topic: Operators and conditions
# ============================================================
#
# Question:
# Accept two numbers and an operator (+, -, *, /). Print the result of the operation.
#
# Input:
# 10
# 4
# *
#
# Output:
# 40
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def calculate(a, b, operator):
    # Return the result of a operator b.
    if operator == "+":
        print( a + b )
    elif operator == "-":
        print( a - b )
    elif operator == "*":
        print( a * b )
    elif operator == "/":
        print( a / b )


class Main:
    def run(self):
        a = int(input("Give me a number: "))
        b = int(input("Give me another number: "))
        operator = input("Give me a operator: ")
        return calculate(a, b, operator)


if __name__ == "__main__":
    Main().run()
