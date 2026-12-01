# Iterating over a list
values = [10, 20, 30]
iterator = iter(values)

print(next(iterator))
print(next(iterator))
print(next(iterator))

# A generator yields values one at a time.
def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1

for value in count_up_to(4):
    print(value)

# Exercise: write a generator that yields even numbers up to a limit.
