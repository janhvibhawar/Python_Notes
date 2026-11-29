def decorator(func):
    def wrapper(x):
        print("Before") # this will print before original function
        func(x)  # original function is called and argument 5 is passed
    return wrapper  # this will return wrapper function

@decorator
def show(x):
    print(x * 2)  # this will print 10 as it will take argument 5

show(5)  


#Output
# Before
# 10
