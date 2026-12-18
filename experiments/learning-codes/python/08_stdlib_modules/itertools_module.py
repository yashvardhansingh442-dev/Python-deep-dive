import itertools

# count(): Generate consecutive numbers starting from a given value
for i in itertools.count(1):
    print(i)
    if i == 5:
        break


# cycle(): Repeat elements of an iterable infinitely
counter = 0
for item in itertools.cycle(["A", "B", "C"]):
    print(item)
    counter += 1
    if counter == 6:
        break


# repeat(): Repeat an element a specified number of times
print(list(itertools.repeat("Hello", 3)))


# accumulate(): Calculate cumulative sums
numbers = [1, 2, 3, 4, 5]
print(list(itertools.accumulate(numbers)))


# chain(): Combine multiple iterables
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print(list(itertools.chain(list1, list2)))


# product(): Generate Cartesian products
print(list(itertools.product([1, 2], ["A", "B"])))


# permutations(): Generate all possible arrangements
print(list(itertools.permutations([1, 2, 3])))

# Generate permutations of length 2
print(list(itertools.permutations([1, 2, 3], 2)))


# combinations(): Generate combinations without repetition
print(list(itertools.combinations([1, 2, 3, 4], 2)))


# combinations_with_replacement(): Allow repeated elements
print(list(itertools.combinations_with_replacement([1, 2, 3], 2)))


# compress(): Select elements based on Boolean values
numbers = [10, 20, 30, 40]
selectors = [True, False, True, False]
print(list(itertools.compress(numbers, selectors)))


# filterfalse(): Select elements that fail a condition
numbers = [1, 2, 3, 4, 5, 6]
print(list(itertools.filterfalse(lambda x: x % 2 == 0, numbers)))


# takewhile(): Take elements while a condition is true
numbers = [1, 2, 3, 4, 1, 2]
print(list(itertools.takewhile(lambda x: x < 4, numbers)))


# dropwhile(): Skip elements while a condition is true
numbers = [1, 2, 3, 4, 1, 2]
print(list(itertools.dropwhile(lambda x: x < 4, numbers)))


# zip_longest(): Combine iterables of different lengths
list1 = [1, 2, 3]
list2 = ["A", "B"]
print(list(itertools.zip_longest(list1, list2, fillvalue="None")))


# groupby(): Group consecutive elements with the same key
numbers = [1, 1, 2, 2, 3, 3]
for key, group in itertools.groupby(numbers):
    print(key, list(group))


# pairwise(): Generate consecutive pairs
numbers = [1, 2, 3, 4, 5]
print(list(itertools.pairwise(numbers)))
