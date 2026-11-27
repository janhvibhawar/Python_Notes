try:
    x = int("50")  #as we can convert string to int here is no exception in try block
    print(x)    # x will print which is 50
except ValueError:
    print("Error")   # this will not work as no exception
else:
    print("Success")      # as no exception error , so else block will execute
finally:
    print("End")    # and at last end will be printed as finally block execute code always

#Output 
# 50
# Success
# End