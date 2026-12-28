# ============================================================
# Question 28 | Medium
# Topic: Functions and loops
# ============================================================
#
# Question:
# Write a function is_prime(n) that returns True if n is a prime number, otherwise False. Accept an integer and print Prime or Not prime.
#
# Input:
# 17
#
# Output:
# Prime
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================
import math


def is_prime(n):
    if n == 1:
        return False
    if n == 2:
        return True
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


class Main:
    def run(self):
        prime = int(input("Enter a number: "))
        out = is_prime(prime)
        if out:
            print("Prime number")
        else:
            print("Not prime")

if __name__ == "__main__":
    Main().run()
