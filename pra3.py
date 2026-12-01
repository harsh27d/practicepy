def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("after")
    return wrapper

@my_decorator
def display():
    print("Hello")
display()