# Decorator for Student Details
def student_info(func):  # this is decorated function
    def wrapper():
        print("---Student Information---")  # the wrapper function will print student information before calling the show_info function
        func()  # here show_info function is called
    return wrapper  # returns wrapper function

@student_info # applies decorator to show_info
def show_info():  # this is a function which will print name and div
    print("Name: Janhvi Bhawar")
    print("Division: A")

show_info()  # this calls the wrapper function

# output
# ---Student Information---
# Name: Janhvi Bhawar
# Division: A