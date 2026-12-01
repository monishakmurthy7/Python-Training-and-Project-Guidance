# break exits the nearest loop.
for number in range(1, 8):
    if number == 5:
        break
    print(number)

print("Skip multiples of 3:")
for number in range(1, 11):
    if number % 3 == 0:
        continue
    print(number)

print("A small multiplication grid:")
for row in range(1, 4):
    for column in range(1, 4):
        print(row * column, end=" ")
    print()

# Exercise: print a right-angled triangle using nested loops.
