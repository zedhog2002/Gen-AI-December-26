# ============================================================
# Question 26 | Medium
# Topic: Lists and sets
# ============================================================
#
# Question:
# Accept a line of space-separated integers. Remove duplicates while keeping the first occurrence of each value, then print the unique values as a list of integers.
#
# Input:
# 10 20 10 30 20
#
# Output:
# [10, 20, 30]
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def unique_values(numbers):
    unique_numbers = []
    for i in range(len(numbers)):
        if numbers.count(numbers[i]) > 1 and numbers[i] not in unique_numbers:
            unique_numbers.append(numbers[i])
        elif numbers[i] not in unique_numbers:
            unique_numbers.append(numbers[i])
    return unique_numbers



class Main:
    def run(self):
        numbers = list(input("enter numbers with space in between: ").split())
        unique_numbers = unique_values(numbers)
        print(unique_numbers)

if __name__ == "__main__":
    Main().run()
