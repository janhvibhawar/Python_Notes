# Q9. Write a program
# Create a marks-validation program:

# Accept marks from the user.
# Raise ValueError if marks are below 0 or above 100.
# Print marks if valid.
# Handle the exception with a meaningful message.

try:
    marks = int(input("Enter marks:"))  # accept marks from user
    if marks < 0 or marks > 100:    
        raise ValueError("Marks should be between 1-100")  # exception is raise if marks entered is less than 0 or greater than 100
except ValueError as e:
    print("Error:", e)  # error mesg is printed
else:
    print("Valid Marks:", marks)  # if input value is valid no exception is raise and else block will print valid marks
finally:
    print("Marks Validation completed")  # this will print always 
