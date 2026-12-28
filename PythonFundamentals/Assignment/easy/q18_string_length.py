# ============================================================
# Question 18 | Easy
# Topic: Strings
# ============================================================
#
# Question:
# Accept a string and print its length.
#
# Input:
# GenAI
#
# Output:
# Length: 5
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def string_length(text):
    return len(text)


class Main:
    def run(self):
        string = input("Enter a string: ")
        print(string_length(string))


if __name__ == "__main__":
    Main().run()
