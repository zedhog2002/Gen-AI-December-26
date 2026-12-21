# ============================================================
# Question 09 | Easy
# Topic: Arithmetic operators
# ============================================================
#
# Question:
# Accept a temperature in Celsius and convert it to Fahrenheit using F = (C * 9 / 5) + 32.
#
# Input:
# 25
#
# Output:
# 77.0 F
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def celsius_to_fahrenheit(celsius):
    F = (celsius * 9 / 5) + 32
    print("Fahrenheit:",F,"F")
    # Return the Fahrenheit value.
    pass


class Main:
    def run(self):
        Cel = int(input("Give me a temperature in Celsius: "))
        celsius_to_fahrenheit(Cel)
        # Accept Celsius, call celsius_to_fahrenheit, print the result.
        pass


if __name__ == "__main__":
    Main().run()
