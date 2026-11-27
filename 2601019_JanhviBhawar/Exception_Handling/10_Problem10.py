try:
    a = int("10")
    b = int("hello")  # this will raised valueerror and rest code of try block will stop executing
    c = 10 / 0
except ZeroDivisionError:
    print("Zero")  # skiiped as no zero division error is raised first
except ValueError:
    print("Value")  # will print this as valueerror is raised
else:
    print("Else")  # will be skipped as error is raised
finally:
    print("Finally")  # finally block will execute always
print("End")  # at last end will be printed


#Output 
# Value
# finally
# End