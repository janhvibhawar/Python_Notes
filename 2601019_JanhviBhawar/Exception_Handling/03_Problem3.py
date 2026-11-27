try:
    x = int("abc")  # This is Valueerror as in int datatype string is entered and we cannot convert this string to int
    print("A")
except ValueError:
    print("B")   # this exception handle will invoke and print B
else:
    print("C")  # as exception is already handles else block will not execute
finally:
    print("D")  # at last D will be printed because finall block executes whether exception occurs or not
 

# Output
# B
# D