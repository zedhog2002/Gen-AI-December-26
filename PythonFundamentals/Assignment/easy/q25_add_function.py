# ============================================================
# Question 25 | Easy
# Topic: Functions
# ============================================================
#
# Question:
# Write a function add(a, b) that returns the sum of two numbers. Accept two integers, call the function, and print the result.
#
# Input:
# 10
# 20
#
# Output:
# 30
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def add(a, b):
    return a+b


class Main:
    def run(self):
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        addi = add(a, b)
        print(addi)


if __name__ == "__main__":
    Main().run()
