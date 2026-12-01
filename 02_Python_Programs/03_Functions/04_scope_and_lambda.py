message = "This is a global variable"

def show_message():
    local_message = "This is local to the function"
    print(message)
    print(local_message)

show_message()

# lambda creates a small anonymous function.
square = lambda number: number * number
print("Square:", square(6))

# Exercise: use lambda to convert a temperature from Celsius to Fahrenheit.
