# Q7. Write a program
# Write a driving-license eligibility program:

# Accept the user's age.
# If age is less than 18, raise a ValueError.
# Handle the exception and print an appropriate message.
# Otherwise, display Eligible for driving license.

try:
    age = int(input("Enter your age:"))  # Accepting age from user
    if age < 18:
        raise ValueError("You must be 18 or older")  # this will raise exception of age < 18
except ValueError as e:
    print("Error:", e)  # will print error mesg if exception occur
else:
    print("Eligible for driving liscence ")  # if no error or exception occurs this will e printed7

