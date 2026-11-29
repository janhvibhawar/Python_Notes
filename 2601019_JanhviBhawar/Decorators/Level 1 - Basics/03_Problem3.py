def simple_decorator(func):  # receives original function show_message
    def wrapper():  # this is new function which will add extra steps
        print("Before original function")
        func()  # calls the original function
        print("After original function")
    return wrapper  # this returns wrapper function


def show_message():
    print("Python is fun lanuage")

my_Decorator = simple_decorator(show_message) # 
my_Decorator()  # this calls the returnes wrapper so the extra steps and original funtcion runs

# output
# Before original function
# Python is fun lanuage
# After original function