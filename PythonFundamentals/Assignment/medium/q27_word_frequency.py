# ============================================================
# Question 27 | Medium
# Topic: Dictionaries
# ============================================================
#
# Question:
# Accept a sentence, split it into words, and print the frequency of each word. Print words in the order they first appear. Use lowercase words.
#
# Input:
# python is easy and python is powerful
#
# Output:
# python: 2
# is: 2
# easy: 1
# and: 1
# powerful: 1
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def word_frequency(sentence):
    freq = {}
    for i in sentence.split():
        freq[i] = freq.get(i, 0)+1
    return freq


class Main:
    def run(self):
        sentence = input("Enter a sentence: ")
        freq = word_frequency(sentence)
        print(freq)


if __name__ == "__main__":
    Main().run()
