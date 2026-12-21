# ============================================================
# Question 04 | Easy
# Topic: if-else
# ============================================================
#
# Question:
# Accept an integer and print whether it is even or odd.
#
# Input:
# 7
#
# Output:
# 7 is odd
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def even_or_odd(n):
    if n % 2 == 0:
        print(f"{n} is Even")
    else:
        print(f"{n} is Odd")
    # Return "even" or "odd".
    pass


class Main:
    def run(self):
        a = int(input("Enter a number: "))
        even_or_odd(a)
        # Accept an integer, call even_or_odd, print the result.


if __name__ == "__main__":
    Main().run()
