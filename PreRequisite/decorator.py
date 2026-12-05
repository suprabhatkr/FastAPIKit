def absolute(func):
    def func_wrapper(*numbers):
        reversed_sorted_numbers = reversed(sorted(numbers))
        return func(*reversed_sorted_numbers)
    return func_wrapper

def logger(func):
    def func_wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with positional arguments: {args} and keywords arguments: {kwargs}")
        return func(*args, **kwargs)
    return func_wrapper

@absolute
@logger
def add(a, b):
    return a + b

@absolute
@logger
def sub(a, b):
    return a - b

@logger
def div(a, b):
    return a / b

if __name__ == "__main__":
    print(add(1, 2))
    print(sub(1, 2))
    print(div(a = 1, b = 2))
