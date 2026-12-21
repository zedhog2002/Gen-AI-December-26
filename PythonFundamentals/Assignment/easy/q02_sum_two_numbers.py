# ============================================================
# Question 02 | Easy
# Topic: Input and arithmetic
# ============================================================
#
# Question:
# Accept two integers from the user and print their sum.
#
# Input:
# 10
# 20
#
# Output:
# Sum: 30
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def add_numbers(a, b):
    # Return the sum of a and b.
    print("Sum:", a + b)


class Main:
    def run(self):
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        add_numbers(a, b)
        # Accept two integers, call add_numbers, print the result.


if __name__ == "__main__":
    Main().run()
