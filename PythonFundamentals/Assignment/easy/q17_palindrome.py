# ============================================================
# Question 17 | Easy
# Topic: Strings and conditions
# ============================================================
#
# Question:
# Accept a word and print Palindrome if it reads the same forwards and backwards. Otherwise print Not a palindrome. Comparison is case-sensitive.
#
# Input:
# madam
#
# Output:
# Palindrome
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def is_palindrome(word):
    for i in range (len(word)):
        if word[i] != word[-1-i]:
            return False
    return True


class Main:
    def run(self):
        word = input("Enter a word: ")
        print(is_palindrome(word))

if __name__ == "__main__":
    Main().run()
