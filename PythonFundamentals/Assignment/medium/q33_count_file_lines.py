# ============================================================
# Question 33 | Medium
# Topic: File handling
# ============================================================
#
# Question:
# Create a file named sample.txt with exactly these three lines: Python, GenAI, Assignment. Then read the file and print the number of lines.
#
# Input:
# No input required.
#
# Output:
# Lines: 3
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def write_sample_file(path):
    # Create sample.txt with the three required lines.
    file = open(path, "w")
    file.write("Python")
    file.write("\n")
    file.write("GenAI")
    file.write("\n")
    file.write("Assignment")
    file.close()

    pass


def count_file_lines(path):
    # Return the number of lines in the file.
    file = open(path, "r")
    line_count = len(file.readlines())
    file.close()
    return line_count
    pass


class Main:
    def run(self):
        # Create sample.txt, call count_file_lines, print the result.
        write_sample_file("sample.txt")
        line_count = count_file_lines("sample.txt")
        print(line_count)
        pass


if __name__ == "__main__":
    Main().run()
