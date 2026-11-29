def message_decorator(func):  # this is decorator function which receives original function display  
    def wrapper():  # this is new function which addds extra steps
        print("Starting execution")
        func()   #here original function is callled
        print("Execution completed")
    return wrapper  # this returns wrapper function

@message_decorator  # this is same as isplay = message_decorator(display)  it passes function which is just below it
def display():   
    print("Welcome to Python")

display()  # this calls the returned function


#Output
# Starting execution
# Welcome to Python
# Execution completed