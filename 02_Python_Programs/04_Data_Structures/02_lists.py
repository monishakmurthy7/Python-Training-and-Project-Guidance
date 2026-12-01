numbers = [12, 5, 8, 20]
print("Original:", numbers)

numbers.append(15)
numbers.insert(1, 7)
print("After adding:", numbers)

numbers.remove(5)
last_item = numbers.pop()
print("After removing:", numbers)
print("Popped:", last_item)

numbers.sort()
print("Sorted:", numbers)
print("Largest:", max(numbers))
print("Sum:", sum(numbers))

# Exercise: accept five numbers and store them in a list; print the average.
