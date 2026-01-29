#WAP of Task 1 Calculate Factorial Using a Function

def factorial(n):
    """Calculates the factorial of a non-negative integer using recursion."""
     # Base case: if n is 0 or 1, return 1
    if n <= 1:
        return 1
     # Recursive case: n * factorial of (n-1)
    else:
        return n * factorial(n - 1)

# Example usage:
num = 5
if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    result = factorial(num)
    print(f"The factorial of {num} is {result}")