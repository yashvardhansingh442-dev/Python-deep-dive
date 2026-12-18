import operator

# Arithmetic operators

# Addition
print(operator.add(10, 5))

# Subtraction
print(operator.sub(10, 5))

# Multiplication
print(operator.mul(10, 5))

# True division
print(operator.truediv(10, 5))

# Floor division
print(operator.floordiv(10, 3))

# Modulus
print(operator.mod(10, 3))

# Power
print(operator.pow(2, 3))

# Negation
print(operator.neg(10))

# Absolute value
print(operator.abs(-10))


# Comparison operators

# Equal to
print(operator.eq(10, 10))

# Not equal to
print(operator.ne(10, 5))

# Greater than
print(operator.gt(10, 5))

# Greater than or equal to
print(operator.ge(10, 10))

# Less than
print(operator.lt(5, 10))

# Less than or equal to
print(operator.le(5, 10))


# Logical operators

# Logical AND
print(operator.and_(True, False))

# Logical OR
print(operator.or_(True, False))

# Logical NOT
print(operator.not_(True))


# Bitwise operators

# Bitwise AND
print(operator.and_(5, 3))

# Bitwise OR
print(operator.or_(5, 3))

# Bitwise XOR
print(operator.xor(5, 3))

# Left shift
print(operator.lshift(5, 1))

# Right shift
print(operator.rshift(5, 1))


# Sequence operations

numbers = [10, 20, 30, 40, 50]

# Get an element using its index
print(operator.getitem(numbers, 2))

# Get multiple elements using slicing
print(operator.getitem(numbers, slice(1, 4)))

# Set an element at a particular index
operator.setitem(numbers, 0, 100)
print(numbers)

# Delete an element at a particular index
operator.delitem(numbers, 0)
print(numbers)


# Item getter

students = [
    {"name": "John", "marks": 85},
    {"name": "Alice", "marks": 95},
    {"name": "Bob", "marks": 75}
]

# Get the marks of each student
get_marks = operator.itemgetter("marks")

# Sort students by marks
students.sort(key=get_marks)
print(students)


# Attribute getter

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student = Student("John", 90)

# Get an object's attribute
get_name = operator.attrgetter("name")
print(get_name(student))


# Method caller

numbers = [1, 2, 3]

# Call a method on an object
operator.methodcaller("append", 4)(numbers)
print(numbers)
