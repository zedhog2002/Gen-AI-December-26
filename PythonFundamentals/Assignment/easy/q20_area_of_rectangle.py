# ============================================================
# Question 20 | Easy
# Topic: Arithmetic
# ============================================================
#
# Question:
# Accept the length and width of a rectangle and print its area.
#
# Input:
# 5
# 4
#
# Output:
# Area: 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def rectangle_area(length, width):
    return length * width


class Main:
    def run(self):
        length = int(input("Enter length: "))
        width = int(input("Enter width: "))
        print("Area: ",rectangle_area(length, width))


if __name__ == "__main__":
    Main().run()
