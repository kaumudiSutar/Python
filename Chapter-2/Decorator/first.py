def my_decorator(func):#program start exicuting from this point
    def wrapper():
        func()#Calls function greet
        print("before function call")
        print("After function call")
    return wrapper

@my_decorator#used to link above function to greet
def greet():#calls after func call
    print("welcome to python")
greet()