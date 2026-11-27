# Q8. Write a program
# Create a custom exception named InsufficientBalanceError:

# Set balance = 10000.
# Accept a withdrawal amount.
# Raise your custom exception if withdrawal exceeds the balance.
# Otherwise deduct the amount and print the remaining balance.
# Handle your custom exception with except.


class InsufficientBalaceError(Exception):  # custom exception 
    pass

try:
    balance = 10000
    withdrawal_amnt = int(input("Enter your withdrawal ammount:"))  # taking input from user
    if withdrawal_amnt > balance:
        raise InsufficientBalaceError("Balance is insuffient")   # raise error if balace is less than withdrawal amount
    balance = balance - withdrawal_amnt   # deduct the amount from balance
    print("Remaining balance is:", balance)  # printing remaining balance
except InsufficientBalaceError as e:
    print("Error:", e)  # print error mesg
finally: 
    print("Completed")  # this will always execute