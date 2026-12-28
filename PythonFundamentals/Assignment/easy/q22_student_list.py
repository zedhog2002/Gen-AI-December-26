# ============================================================
# Question 22 | Easy
# Topic: Lists
# ============================================================
#
# Question:
# Accept five student names, store them in a list, and print the list.
#
# Input:
# Rahul
# Samay
# Amit
# Karan
# Tanmay
#
# Output:
# ['Rahul', 'Samay', 'Amit', 'Karan', 'Tanmay']
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def build_student_list(names):
    return list(names)


class Main:
    def run(self):
        names = []
        for _ in range(5):
            name = input().strip()
            names.append(name)

        student_list = build_student_list(names)
        print(student_list)


if __name__ == "__main__":
    Main().run()
