# 6. Write a program
# Accept a number from the user.
# Convert it to an integer.
# Divide 100 by the number.
# Handle invalid input using ValueError.
# Handle division by zero using ZeroDivisionError.
# Print Calculation completed using finally.

try:
    x = int(input("Enter a number:"))     # asks for input 
    print(100 / x)
except ValueError:
    print("Invalid input")    # runs if user enter text or decimal as input
except ZeroDivisionError:
    print("Number cannot be divide by 0")     # runs if user enter 0 
finally:
    print("Calculation Completed") # will always executes whether exception occurs or not

