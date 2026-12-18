import statistics

numbers = [10, 20, 20, 30, 40, 50, 60]

# Calculate the arithmetic mean
print(statistics.mean(numbers))

# Calculate the median
print(statistics.median(numbers))

# Calculate the mode (most frequently occurring value)
print(statistics.mode(numbers))

# Calculate the population variance
print(statistics.pvariance(numbers))

# Calculate the sample variance
print(statistics.variance(numbers))

# Calculate the population standard deviation
print(statistics.pstdev(numbers))

# Calculate the sample standard deviation
print(statistics.stdev(numbers))

# Calculate the median of grouped data
print(statistics.median_grouped([1, 2, 3, 4, 5, 6, 7]))

# Calculate the harmonic mean
print(statistics.harmonic_mean([2, 4, 8]))

# Calculate the geometric mean
print(statistics.geometric_mean([2, 8, 32]))

# Calculate the mean of multiple data sets
print(statistics.mean([1, 2, 3, 4, 5]))

# Calculate the median of multiple data sets
print(statistics.median([1, 2, 3, 4, 5, 6]))

# Find the low and high values of the data
print(statistics.quantiles(numbers, n=4))
