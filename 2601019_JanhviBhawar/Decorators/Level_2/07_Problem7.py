def multiplication_decorator(func):
    def wrapper(a,b):
        print("Multiplication is being performed")
        result = func(a,b)  # calls original function and stores its result 
        return result  # returns result
    return wrapper

@multiplication_decorator
def multiply(a,b):
    return a*b

answer = multiply(5,5)  # argument is passed
print("Result:", answer)


# Output
# Multiplication is being performed
# Result: 25