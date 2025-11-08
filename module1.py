
def factorial(n: int) -> int:
    """Calculate factorial of a number using a for loop."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result