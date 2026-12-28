# ============================================================
# Question 19 | Easy
# Topic: Variables
# ============================================================
#
# Question:
# Accept two integers into variables a and b, swap their values, and print the swapped values.
#
# Input:
# 3
# 8
#
# Output:
# a = 8
# b = 3
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def swap_numbers(a, b):
    temp = a
    a = b
    b = temp
    return a, b


class Main:
    def run(self):
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print(swap_numbers(a, b))


if __name__ == "__main__":
    Main().run()
