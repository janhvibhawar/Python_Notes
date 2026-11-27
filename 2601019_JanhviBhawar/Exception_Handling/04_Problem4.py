try:
    print(10 / 2)  # This will print 5.0 as / returns float value
except ZeroDivisionError:
    print("Error")  # as no exception occur this will not execute
finally:
    print("Done")  # at last done will be printed because finally block executes whether exception occurs or not


# Output
# 5.0
# Done