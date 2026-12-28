# ============================================================
# Question 16 | Easy
# Topic: Strings
# ============================================================
#
# Question:
# Accept a string and print it reversed.
#
# Input:
# Python
#
# Output:
# nohtyP
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def reverse_string(text):
    return text[::-1]


class Main:
    def run(self):
        s = input("Enter a string: ")
        print(reverse_string(s))

if __name__ == "__main__":
    Main().run()
