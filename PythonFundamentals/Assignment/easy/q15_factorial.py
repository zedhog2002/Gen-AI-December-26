# ============================================================
# Question 15 | Easy
# Topic: Loops
# ============================================================
#
# Question:
# Accept a non-negative integer n and print n factorial. Factorial of 0 is 1.
#
# Input:
# 5
#
# Output:
# 120
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)



class Main:
    def run(self):
        n = int(input())
        print(factorial(n))



if __name__ == "__main__":
    Main().run()
