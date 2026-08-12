def divide(a, b):
    # Check for division by zero to prevent runtime errors
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def square(number):
    return number * number
