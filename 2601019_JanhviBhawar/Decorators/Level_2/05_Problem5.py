def greeting_decorator(func):
    def wrapper(name):  #accepts the argument 
        print("Greeting Started")
        func(name)  # passes argument to original function and original function is called here
    return wrapper

@greeting_decorator
def greeting(name):
    print("Hello", name)

greeting("Janhvi")  # argument is passed 

#Output
# Greeting Started
# Hello Janhvi