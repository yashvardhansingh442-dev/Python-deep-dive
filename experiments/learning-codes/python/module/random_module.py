
import random

# Generate a random integer between 1 and 10
print(random.randint(1, 10))

# Generate a random float between 0.0 and 1.0
print(random.random())

# Generate a random float between 1 and 10
print(random.uniform(1, 10))

# Select one random element from a list
print(random.choice([10, 20, 30, 40, 50]))

# Select 3 random elements without repetition
print(random.sample([1, 2, 3, 4, 5], 3))

# Select 3 random elements with repetition
print(random.choices([1, 2, 3, 4, 5], k=3))

# Shuffle the list randomly
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(numbers)

# Select a random number from a range
print(random.choice(range(1, 101)))

# Generate a random number using Gaussian distribution
print(random.gauss(0, 1))

# Generate a random number using normal distribution
print(random.normalvariate(0, 1))

# Set a fixed seed for reproducible results
random.seed(42)
print(random.randint(1, 100))
