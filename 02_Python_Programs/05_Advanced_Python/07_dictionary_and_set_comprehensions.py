numbers = [1, 2, 3, 4, 5]

number_squares = {number: number ** 2 for number in numbers}
unique_remainders = {number % 3 for number in numbers}

print("Dictionary:", number_squares)
print("Set:", unique_remainders)

# Exercise: build a dictionary mapping each word to its length.
