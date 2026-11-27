try:
    print("A")
    x = 10 / 0   # Here exception occurs as 10 is divided by 0 
    print("B")   # so this will not execute
except ZeroDivisionError:
    print("C")
print("D")


# Output will be  
#A
#C
#D