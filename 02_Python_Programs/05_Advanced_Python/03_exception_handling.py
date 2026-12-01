try:
    numerator = float(input("Enter numerator: "))
    denominator = float(input("Enter denominator: "))
    result = numerator / denominator
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("A number cannot be divided by zero.")
else:
    print("Result:", result)
finally:
    print("Calculation attempt finished.")

# Exercise: safely convert user input to an integer and handle invalid input.
