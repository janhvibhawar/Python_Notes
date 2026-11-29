def decorator(func):
    def wrapper():
        print("First") 
        func()  # calls original function
        print("Last")
    return wrapper  # returns wrapper function

@decorator
def display():
    print("Middle")

display()

#output
# First
# Middle
# Last
