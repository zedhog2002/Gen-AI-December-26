# ============================================================
# Question 23 | Easy
# Topic: Tuples and unpacking
# ============================================================
#
# Question:
# Create a tuple point = (10, 20). Unpack it into x and y, then print both values.
#
# Input:
# No input required.
#
# Output:
# x = 10
# y = 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def unpack_point(point):
    a = point[0]
    b = point[1]
    print("x=",a)
    print("y=",b)


class Main:
    def run(self):
        point = (10,5)
        unpack_point(point)


if __name__ == "__main__":
    Main().run()
