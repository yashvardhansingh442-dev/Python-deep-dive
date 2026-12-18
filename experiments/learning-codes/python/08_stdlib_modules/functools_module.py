import functools

# reduce(): Apply a function cumulatively to all elements
numbers = [1, 2, 3, 4, 5]
result = functools.reduce(lambda x, y: x + y, numbers)
print(result)


# lru_cache(): Store previous function results to avoid recalculation
@functools.lru_cache(maxsize=None)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(10))

# Display cache information
print(fibonacci.cache_info())

# Clear the cache
fibonacci.cache_clear()


# cache(): Cache function results without a size limit
@functools.cache
def square(n):
    return n * n

print(square(5))
print(square(5))


# partial(): Create a new function with some arguments already filled
def multiply(a, b):
    return a * b

double = functools.partial(multiply, 2)
print(double(5))


# wraps(): Preserve the original function's metadata in a decorator
def my_decorator(func):
    @functools.wraps(func)
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorator
def greet():
    print("Hello!")

greet()

# Check the original function name
print(greet.__name__)


# total_ordering(): Generate comparison methods automatically
@functools.total_ordering
class Student:
    def __init__(self, marks):
        self.marks = marks

    def __eq__(self, other):
        return self.marks == other.marks

    def __lt__(self, other):
        return self.marks < other.marks

student1 = Student(80)
student2 = Student(90)

print(student1 < student2)
print(student1 >= student2)


# cmp_to_key(): Convert an old-style comparison function into a sorting key
def compare(a, b):
    return a - b

numbers = [5, 2, 8, 1, 4]
numbers.sort(key=functools.cmp_to_key(compare))
print(numbers)
