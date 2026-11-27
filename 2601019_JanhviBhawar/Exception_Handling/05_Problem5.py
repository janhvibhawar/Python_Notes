try:
    x = 10
    y = 0
    print(x / y)   # Here a ZeroDivisionError occurs because we cannot divide by zero
except ValueError:
    print("Value Error")  #This is Skipped because the exception is not a ValueError
except ZeroDivisionError:
    print("Zero Division")  # This will print because it matches the ZeroDivisionError
else:
    print("Success")  # This is Skipped because an exception occurred in the try block
finally:
    print("Finished")  # At last this will print because finally always executes


# Output:
# Zero Division
# Finished
