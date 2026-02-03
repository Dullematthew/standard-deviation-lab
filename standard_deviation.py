import math
## Books
data = [2, 4, 4, 4, 5, 5, 7, 9]
## Calculate Mean
mean = sum(data) / len(data)
## Set variables
squared_differences = [(x - mean) ** 2 for x in data]
variance = sum(squared_differences) / len(data)
## get squared difference
standard_deviation = math.sqrt(variance)
## Print final
print("Mean:", mean)
print("Standard Deviation:", standard_deviation)
