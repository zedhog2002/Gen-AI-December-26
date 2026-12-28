# ============================================================
# Question 12 | Easy
# Topic: Conditions
# ============================================================
#
# Question:
# Accept an integer and print whether it is Positive, Negative, or Zero.
#
# Input:
# -3
#
# Output:
# Negative
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def classify_number(n):
    # Return Positive, Negative, or Zero.
    if n >= 0:
        if n == 0:
            print("Zero")
        else:
            print("Positive Number")
    else:
        print("Negative Number")


class Main:
    def run(self):
        # Accept an integer, call classify_number, print the result.
        integer_number = int(input("Enter an integer: "))
        classify_number(integer_number)


if __name__ == "__main__":
    Main().run()
