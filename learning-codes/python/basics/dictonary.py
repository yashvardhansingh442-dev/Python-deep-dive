
# Dictionary = A collection of key-value pairs.
# Dictionaries are ordered, mutable, and do not allow duplicate keys.

# Creating a dictionary
capitals = {
    "USA": "Washington DC",
    "India": "New Delhi",
    "China": "Beijing",
    "Russia": "Moscow"
}


# Accessing dictionary values using get()
# get() returns the value associated with the specified key.
print(capitals.get("USA"))
print(capitals.get("India"))
print(capitals.get("China"))
print(capitals.get("Russia"))


# Checking if a key exists in the dictionary
if capitals.get("Russia"):
    print("The capital exists")
else:
    print("The capital does not exist")


# Adding or updating dictionary elements
# update() adds new key-value pairs or updates existing ones.
capitals.update({"Germany": "Berlin"})
print(capitals)


# Removing dictionary elements
# pop() removes the specified key and returns its value.
capitals.pop("China")
print(capitals)

# popitem() removes the last inserted key-value pair.
capitals.popitem()
print(capitals)

# clear() removes all key-value pairs from the dictionary.
# capitals.clear()
# print(capitals)


# Getting all dictionary keys
# keys() returns a view containing all the keys.
keys = capitals.keys()

for key in keys:
    print(key)


# Getting all dictionary values
# values() returns a view containing all the values.
values = capitals.values()

for value in values:
    print(value)


# Getting all key-value pairs
# items() returns a view containing key-value pairs as tuples.
items = capitals.items()
print(items)
