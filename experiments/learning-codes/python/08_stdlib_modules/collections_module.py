import collections

# Counter: Count the frequency of each element
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
print(collections.Counter(numbers))

# most_common(): Return the most frequently occurring elements
print(collections.Counter(numbers).most_common(2))


# defaultdict: Create dictionary keys with default values
data = collections.defaultdict(int)
data["apple"] += 1
data["banana"] += 1
data["apple"] += 1
print(data)


# OrderedDict: Maintain insertion order
ordered = collections.OrderedDict()
ordered["a"] = 1
ordered["b"] = 2
ordered["c"] = 3
print(ordered)


# deque: Create a double-ended queue
queue = collections.deque([1, 2, 3, 4])

# Add an element to the right
queue.append(5)
print(queue)

# Add an element to the left
queue.appendleft(0)
print(queue)

# Remove an element from the right
queue.pop()
print(queue)

# Remove an element from the left
queue.popleft()
print(queue)


# namedtuple: Create a tuple with named fields
Student = collections.namedtuple("Student", ["name", "age", "grade"])

student = Student("John", 20, "A")
print(student.name)
print(student.age)
print(student.grade)


# ChainMap: Combine multiple dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

combined = collections.ChainMap(dict1, dict2)
print(combined["a"])
print(combined["c"])
print(combined)


# UserList: Create a custom list-like class
class MyList(collections.UserList):
    pass

my_list = MyList([1, 2, 3])
my_list.append(4)
print(my_list)


# UserDict: Create a custom dictionary-like class
class MyDict(collections.UserDict):
    pass

my_dict = MyDict({"a": 1, "b": 2})
my_dict["c"] = 3
print(my_dict)


# UserString: Create a custom string-like class
class MyString(collections.UserString):
    pass

my_string = MyString("Hello")
print(my_string.upper())
