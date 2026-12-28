# ============================================================
# Question 24 | Easy
# Topic: Dictionaries
# ============================================================
#
# Question:
# Create a dictionary for a student with keys name and marks. Print both values. Then update marks to 91 and print the updated marks.
#
# Input:
# No input required.
# Use:
#   name = "Rahul"
#   marks = 88
#
# Output:
# Name: Rahul
# Marks: 88
# Updated marks: 91
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def create_student(name, marks):
    # Return a student dictionary.
    student = {"name": name, "marks": marks}
    print(student)
    return student


def update_marks(student, marks):
    student["marks"] = marks
    return student


class Main:
    def run(self):
        name = "Rahul"
        marks = 88
        student = create_student(name, marks)
        update_marks(student, 91)
        print(student)

if __name__ == "__main__":
    Main().run()
