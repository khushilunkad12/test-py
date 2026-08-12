from calculator import divide, square

print(square(5))

try:
    # Handle potential division by zero errors gracefully
    print(divide(10, 0))
except ValueError as e:
    print(f"Error: {e}")
