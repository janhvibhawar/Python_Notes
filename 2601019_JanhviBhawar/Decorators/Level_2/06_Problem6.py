def addition_decorator(func):
    def wrapper(a,b):
        print("Addition is being performed")
        result = func(a,b)  # calls original function and stores its result 
        return result  # returns result
    return wrapper

@addition_decorator
def add(a, b):
    return a + b

answer = add(50,50)  # argument is passed
print("Result:", answer)

# Output
# Addition is being performed
# Result: 100