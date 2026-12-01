# Conditional execution
mark = int(input("Enter a mark (0-100): "))

if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 85:
    print("Grade: A")
elif mark >= 70:
    print("Grade: B")
elif mark >= 50:
    print("Grade: C")
else:
    print("Needs improvement")

# Exercise: input a number and report whether it is positive, negative, or zero.
