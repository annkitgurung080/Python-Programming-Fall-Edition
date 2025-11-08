def fibonacci(limit: int) -> list:
    """Generate Fibonacci sequence up to a certain limit."""
    sequence = []
    a, b = 0, 1
    while a <= limit:
        sequence.append(a)
        a, b = b, a + b
    return sequence
