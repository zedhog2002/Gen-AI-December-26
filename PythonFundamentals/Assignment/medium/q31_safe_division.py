# ============================================================
# Question 31 | Medium
# Topic: Exception handling
# ============================================================
#
# Question:
# Accept two numbers and print their division result. Handle invalid numeric input with ValueError and division by zero with ZeroDivisionError. Always print Program completed at the end.
#
# Input:
# 100
# 0
#
# Output:
# Cannot divide by zero
# Program completed
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def safe_divide(a, b):
    try:
        num_a = float(a)
        num_b = float(b)
        print(num_a / num_b)
    except ValueError:
        print("ValueError")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    return "Program Completed"


class Main:
    def run(self):
        a = input("Enter a number: ")
        b = input("Enter another number: ")
        res = safe_divide(a, b)
        print(res)


if __name__ == "__main__":
    Main().run()

