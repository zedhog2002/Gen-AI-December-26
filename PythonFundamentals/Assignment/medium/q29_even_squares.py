# ============================================================
# Question 29 | Medium
# Topic: List comprehension
# ============================================================
#
# Question:
# Given numbers = [1, 2, 3, 4, 5, 6], use a list comprehension to create a list of squares of the even numbers. Print the new list.
#
# Input:
# No input required.
# Use: numbers = [1, 2, 3, 4, 5, 6]
#
# Output:
# [4, 16, 36]
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def even_squares(numbers):
    list = [x**2 for x in numbers if x%2 == 0]
    return list


class Main:
    def run(self):
        numbers = [1, 2, 3, 4, 5, 6]
        res = even_squares(numbers)
        print(res)

if __name__ == "__main__":
    Main().run()
