#Decorator is a function that take as function as input and creates a new function insdeide its bodu(wrappper ). then it returns that new function.

def decorator(func):
    def wrapper():
        print("Before executing the function")
        func()
        print('After executing the function')
    return wrapper
# @decorator

@decorator
def say_hello():
    print('Hellow!')
    
say_hello()
# f=decorator(say_hello)
# f()
